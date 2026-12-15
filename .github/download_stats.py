"""Soma os downloads de cada mod e grava o stats.json do catálogo.

O GitHub só informa download_count enquanto o asset existe. Cada captura
acrescenta ao total por UID apenas o aumento de cada ID de asset .bl.
O campo githubAssets guarda o maior valor observado inclusive após a remoção.
Capture e salve os contadores antes de excluir anexos antigos.

    stats.json  {"format": 1, "updatedAt": "...", "downloads": {"<uid>": 123},
                 "githubAssets": {"<uid>": {"<asset-id>": 23}}}

O app lê esse arquivo para ordenar Populares e mostrar o número nos cartões.
Roda no repositório de mods pela Action download-stats (a cada 6 h), que
o publish.py mantém em `.github/`; à mão:

    python tools/mods/download_stats.py build/mods-repo

Só stdlib: a Action não instala nada. Com GH_TOKEN (a Action passa o dela) a
API dá 1000 pedidos por hora; sem, 60 — sobra para ~6000 Releases.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

REPO = os.environ.get("GITHUB_REPOSITORY", "ningnaa/Ning-Launcher-Mods")
FORMAT = 1


def tag_id(tag: str) -> str | None:
    """`mod-gravity-dont-flip-screen-v1.0.0` -> `gravity-dont-flip-screen`."""
    if not tag.startswith("mod-") or "-v" not in tag:
        return None
    return tag[4:].rsplit("-v", 1)[0] or None


def release_tag(url: str) -> str | None:
    """A tag da Release no link de download do índice."""
    marker = "/releases/download/"
    if marker not in url:
        return None
    return url.split(marker, 1)[1].split("/", 1)[0]


def package_assets(index: dict, releases: list[dict]):
    """Prefer the exact catalog URL or tag. Shared JS/C# ids are ambiguous."""
    by_id: dict[str, set[str]] = {}
    by_tag: dict[str, set[str]] = {}
    by_url = {}
    for mod in index.get("mods", []):
        uid = mod["uid"]
        url = mod.get("download", {}).get("url", "")
        tag = release_tag(url)
        if url:
            by_url[url] = uid
        if tag:
            by_tag.setdefault(tag, set()).add(uid)
        for key in (mod.get("id"), tag_id(tag or "")):
            if key:
                by_id.setdefault(key, set()).add(uid)
    for release in releases:
        if release.get("draft"):
            continue
        tag = release.get("tag_name", "")
        candidates = by_tag.get(tag) or by_id.get(tag_id(tag) or "", set())
        for asset in release.get("assets", []):
            if not asset.get("name", "").endswith(".bl") or asset.get("state", "uploaded") != "uploaded":
                continue
            uid = by_url.get(asset.get("browser_download_url"))
            if uid is None and len(candidates) == 1:
                uid = next(iter(candidates))
            if uid is not None:
                yield uid, asset


def count(index: dict, releases: list[dict]) -> dict[str, int]:
    """Snapshot of visible assets, for comparison with the legacy format."""
    counts = {mod["uid"]: 0 for mod in index.get("mods", [])}
    for uid, asset in package_assets(index, releases):
        counts[uid] += int(asset.get("download_count", 0))
    return dict(sorted(counts.items()))


def accumulate(index: dict, releases: list[dict], previous: dict) -> tuple[dict, dict]:
    """Keep retired IDs so that a temporarily missing page cannot double count."""
    totals = dict(previous.get("downloads", {}))
    legacy = "githubAssets" not in previous
    seen = {uid: dict(items) for uid, items in previous.get("githubAssets", {}).items()}
    owners = {key: uid for uid, items in seen.items() for key in items}
    for mod in index["mods"]:
        totals.setdefault(mod["uid"], 0)
    for uid, item in package_assets(index, releases):
        key = str(item["id"])
        value = item["download_count"]
        if not key.isdecimal() or type(value) is not int or value < 0:
            raise ValueError("Invalid GitHub asset counter")
        if owners.setdefault(key, uid) != uid:
            raise ValueError(f"Conflicting UID for asset {key}")
        counters = seen.setdefault(uid, {})
        old = counters.get(key, 0)
        if not legacy:
            totals[uid] += max(0, value - old)
        counters[key] = max(old, value)
    if legacy:
        # The previous total may already include every visible download.
        for uid, counters in seen.items():
            totals[uid] = max(totals[uid], sum(counters.values()))
    return dict(sorted(totals.items())), seen


def fetch_releases() -> list[dict]:
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "BunnyLoader-stats"}
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    out: list[dict] = []
    page = 1
    while True:
        url = f"https://api.github.com/repos/{REPO}/releases?per_page=100&page={page}"
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
            batch = json.load(r)
        if not batch:
            return out
        out += batch
        page += 1


def read_stats(root: Path) -> dict:
    target = root / "stats.json"
    if not target.exists():
        return {}
    old = json.loads(target.read_text(encoding="utf-8"))
    if old.get("format") != FORMAT or not isinstance(old.get("downloads"), dict):
        raise ValueError("Invalid stats.json")
    return old


def write(root: Path, downloads: dict[str, int], assets: dict | None = None) -> bool:
    """Only advance the timestamp if a counter or its baseline changed."""
    target = root / "stats.json"
    old = read_stats(root)
    if assets is None and "githubAssets" in old:
        raise ValueError("Refusing to discard GitHub asset counters")
    if old.get("downloads") == downloads and old.get("githubAssets") == assets:
        return False
    stats = {
        **old,
        "format": FORMAT,
        "updatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "downloads": downloads,
    }
    if assets is not None:
        stats["githubAssets"] = assets
    data = (json.dumps(stats, ensure_ascii=False, indent=2) + "\n").encode()
    if len(data) > 1 << 20:
        raise ValueError("stats.json exceeds the launcher size limit")
    temp = target.with_suffix(".json.tmp")
    temp.write_bytes(data)
    temp.replace(target)
    return True


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    index = json.loads((root / "index.json").read_text(encoding="utf-8"))
    downloads, assets = accumulate(index, fetch_releases(), read_stats(root))
    changed = write(root, downloads, assets)
    print(f"{sum(downloads.values())} downloads em {len(downloads)} mods"
          + ("" if changed else " (sem mudança)"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
