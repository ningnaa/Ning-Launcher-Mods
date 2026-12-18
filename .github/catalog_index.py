"""Build/read a complete catalog and its format-1 compatibility view. No network or Git."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re

ROOT = "index-v2.json"
LEGACY = "index.json"
PART_BYTES = 256 * 1024
ROOT_BYTES = 64 * 1024
MAX_BYTES = 32 * 1024 * 1024
LEGACY_BYTES = 768 * 1024
LEGACY_NEW_BYTES = 640 * 1024  # Reserve space for updates to existing v1 entries.


def encode(data) -> bytes:
    return (json.dumps(data, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n").encode()


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def part_path(sha: str) -> str:
    if not isinstance(sha, str) or not re.fullmatch("[0-9a-f]{64}", sha):
        raise ValueError("Invalid catalog SHA-256")
    return f"catalog-parts/{sha}.part"


def localized_avatar(name: str) -> bool:
    return not name.isascii() and bool(re.fullmatch(
        r"authors/[A-Za-z0-9_ \u3400-\u9fff-]+\.(?:png|jpe?g|webp|gif)", name))


def _limit_legacy(view: dict, previous: set[str]) -> None:
    """Keep all existing compatible UIDs first. Only new entries can become v2-only."""
    groups = [key for key in ("externalMods", "mods") if key in view]
    rows = [item for key in groups for item in view[key]]
    selected = {item["uid"] for item in rows if item["uid"] in previous}
    base = len(encode({**view, **{key: [] for key in groups}, "v2OnlyCount": len(rows)}))
    # Each array element adds at most its JSON length and one comma.
    sizes = [(item["uid"], len(encode(item))) for item in rows]
    used = base + sum(n for uid, n in sizes if uid in selected)
    for uid, n in sizes:
        if uid not in selected and used + n <= LEGACY_NEW_BYTES:
            selected.add(uid)
            used += n
    if len(selected) == len(rows):
        return
    if not selected or used > LEGACY_BYTES:
        raise ValueError("不能裁掉旧版已有条目，请检查已有条目大小")
    view["v2OnlyCount"] = len(rows) - len(selected)
    for key in groups:
        view[key] = [item for item in view[key] if item["uid"] in selected]
    for key in ("featured", "popular"):
        if key in view:
            view[key] = [uid for uid in view[key] if uid in selected]


def compatibility(index: dict, sha: str, previous: set[str]) -> bytes:
    # Old launchers read descriptions and changes from the existing Markdown files.
    # Keep the inline description when there is no default file to replace it.
    view = dict(index, fullIndexSha256=sha)
    for key in ("mods", "externalMods"):
        if key not in index:
            continue
        rows = []
        for item in index[key]:
            row = item.copy()
            if "files" in row:
                # Older clients reject the whole entry for a non-ASCII author image.
                row["files"] = [name for name in row["files"] if not localized_avatar(name)]
            if isinstance(row.get("manifest"), dict):
                manifest = row["manifest"] = row["manifest"].copy()
                for field in ("changelog", "localizedChangelogs", "localizedDescriptions"):
                    manifest.pop(field, None)
                if "description.md" in item.get("files", []):
                    manifest.pop("description", None)
            rows.append(row)
        view[key] = rows
    raw = encode(view)
    if len(raw) > LEGACY_NEW_BYTES:
        # v1 can fetch direct manifests separately, but requires inline external manifests.
        remaining = len(raw)
        for row in sorted(view["mods"], key=lambda x: len(encode(x.get("manifest"))), reverse=True):
            if remaining <= LEGACY_NEW_BYTES:
                break
            if "manifest" in row and "manifest.json" in row.get("files", []):
                before = len(encode(row))
                del row["manifest"]
                remaining -= before - len(encode(row))
        raw = encode(view)
    if len(raw) > LEGACY_NEW_BYTES:
        _limit_legacy(view, previous)
        raw = encode(view)
    if len(raw) > LEGACY_BYTES:
        raise ValueError("旧版目录已超过 768 KiB，不能裁掉已有条目")
    return raw


def build(index: dict, previous: set[str] | None = None) -> dict[str, bytes]:
    if index.get("format", 1) != 1 or not isinstance(index.get("mods"), list) or "fullIndexSha256" in index:
        raise ValueError("请传入完整目录，不要把旧版兼容视图当成发布源")
    raw = encode(index)
    if len(raw) > MAX_BYTES:
        raise ValueError("Catalog exceeds the client memory limit")
    whole = digest(raw)
    files = {}
    parts = []
    for start in range(0, len(raw), PART_BYTES):
        part = raw[start:start + PART_BYTES]
        sha = digest(part)
        files[part_path(sha)] = part
        parts.append(sha)
    legacy = compatibility(index, whole, previous or set())
    descriptor = encode(dict(format=2, size=len(raw), sha256=whole, parts=parts, legacySha256=digest(legacy)))
    if len(descriptor) > ROOT_BYTES:
        raise ValueError("Oversize catalog descriptor")
    files[LEGACY] = legacy
    files[ROOT] = descriptor
    return files


def read(get, descriptor: bytes | None) -> dict:
    """get(path) must read files from one pinned revision. Never mix with a stale v1 view."""
    legacy = get(LEGACY)
    if descriptor is None:
        obj = json.loads(legacy)
        if "fullIndexSha256" in obj:
            raise ValueError("缺少 index-v2.json 和分片，不能使用兼容视图覆盖完整目录")
        return obj
    if len(descriptor) > ROOT_BYTES:
        raise ValueError("Oversize catalog descriptor")
    meta = json.loads(descriptor)
    size, parts = meta.get("size"), meta.get("parts")
    if (meta.get("format") != 2 or type(size) is not int or not 0 < size <= MAX_BYTES
            or not isinstance(parts, list)
            or len(parts) != (size + PART_BYTES - 1) // PART_BYTES):
        raise ValueError("Invalid catalog descriptor")
    if (len(legacy) > LEGACY_BYTES or digest(legacy) != meta.get("legacySha256")
            or json.loads(legacy).get("fullIndexSha256") != meta.get("sha256")):
        raise ValueError("旧版兼容目录与分片不属于同一次发布")
    data = bytearray()
    for sha in parts:
        block = get(part_path(sha))
        if len(block) != min(PART_BYTES, size - len(data)) or digest(block) != sha:
            raise ValueError(f"Catalog part failed verification: {sha}")
        data.extend(block)
    if digest(data) != meta["sha256"]:
        raise ValueError("Catalog digest mismatch")
    result = json.loads(data)
    if result.get("format", 1) != 1 or not isinstance(result.get("mods"), list):
        raise ValueError("Unsupported catalog payload")
    return result


def load(folder: Path) -> dict:
    root = folder / ROOT
    return read(lambda path: (folder / path).read_bytes(), root.read_bytes() if root.is_file() else None)


def save(folder: Path, index: dict, *, previous: Path | None = None) -> list[str]:
    # Write immutable parts first. The two entry points go in the same Git commit.
    prior = previous if previous is not None else folder / LEGACY
    if previous is not None and not previous.is_file():
        raise FileNotFoundError(previous)
    old = json.loads(prior.read_bytes()) if prior.is_file() else {}
    known = {r["uid"] for key in ("mods", "externalMods") for r in old.get(key, [])}
    files = build(index, known)
    limited = json.loads(files[LEGACY]).get("v2OnlyCount")
    if limited:
        print(f"旧版目录保留原有更新通道，另有 {limited} 个条目仅分片版可见")
    for name, body in files.items():
        path = folder / name
        if path.is_file() and path.read_bytes() == body:
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(path.suffix + ".tmp")
        tmp.write_bytes(body)
        tmp.replace(path)
    if load(folder) != index:
        raise ValueError("Catalog round trip failed")
    return list(files)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="完整 JSON 文件或目录快照文件夹")
    parser.add_argument("--output", type=Path, required=True, help="本地定稿目录")
    parser.add_argument("--previous", type=Path, help="在新目录定稿时传入上一版 index.json，以保留旧客户端的可见条目")
    args = parser.parse_args()
    data = load(args.source) if args.source.is_dir() else json.loads(args.source.read_bytes())
    for relative in save(args.output, data, previous=args.previous):
        print(relative, (args.output / relative).stat().st_size)
