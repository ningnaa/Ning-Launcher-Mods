## 服部的武士刀 1.6.6（2026-12-03）

联机居合伤害由出招方结算，避免房主和客机重复扣血。击杀顿帧由服务端处理，并同步挥砍方向、阶段和进度。

包内清单指定运行库 301720。模组作者小绿，C# 源码采用 MIT。刀光、音效与武器图标归 Motion Twin / Evil Empire，按包内条款随模组用于本地学习与自用。

# 1.6.6

- Multiplayer support:
  - Iai damage is now applied only on the client that owns the swing (`Main.myPlayer` guard in `HitDashTarget`), so host and client no longer both deal damage.
  - The kill hit stop now runs on the server only; clients no longer freeze NPCs locally, which removes the jitter.
  - Blade facing is read from the mouse on the owning client only; clients recompute the start/end angles after receiving the sync, so the swing is no longer mirrored.
  - `SendExtraAI` now syncs stage / progress / iai direction / facing: a packet on every stage change, every tick during the slash and every 2 ticks during the dash.
  - Clients skip the state machine and just pose the blade from synced data, avoiding duplicate damage and effects.
- Single-player behaviour is unchanged from 1.6.5.

# 1.6.5

- Fixed "iai deals no damage": on Bunny Loader 0.5.4.6 the typed `Player.ApplyDamageToNPC` throws `Typed NPC hit stages do not match Android runtime`, which aborts the whole AI tick and skips every dash hit. Damage now goes through `NPC.StrikeNPC(HitInfo)` (the same pipeline projectiles use), with a raw life fallback so a launcher update can't break it again.
- Stronger trail: onion-skin alpha raised from 16% to 30% (+3% per visual tier), and the recovery stage fades over 12 ticks, so the trail stays in the air after a swing and is visible on the iai too.
- Damage, timing and hitboxes are unchanged.

# 1.6.4

- Onion-skin trail: the blade no longer draws a single fake ghost at a fixed offset. It now keeps one copy per previous frame angle (alpha 16% / 8% / 3.5%, +2% scale per layer), so combos and the iai sweep leave a real motion trail.
- Kill hit stop: killing an enemy freezes up to 12 enemies within 300 px for 5 ticks, and the stored velocity is restored on the last tick so knockback and momentum survive. Can be turned off in the mod config (`KillHitStop`).
- Sheathe sound: the third hit now plays `KatanaSwing_3` when the recovery ends — that sound had been unused.
- Hitboxes, damage, timing and slash frames are unchanged.

# 1.6.3

- Slash and iai frame textures are now cached on first use instead of being requested every frame, so the first tick of a combo or iai release no longer repeats a synchronous decode.
- Cell level is cached per game tick; tooltip, damage and afterglow colour reuse one boss-progression check.
- Docs: added `license.md`; `description` and `changelog` are split into English and Simplified Chinese files, so English clients no longer show Chinese text.
- Visuals, damage, timing and hitboxes are unchanged — the feel is identical to 1.6.2.

# 1.6.2

- Third-hit forward bump reduced from 0.45 × 24 to 0.10 × 24 — a small step only; the path hitbox is unchanged and still hits enemies ahead.

# 1.6.1

- Third-hit path damage now resolves during recovery and skips targets already hit by the main strike or the level-2 echo.
- Iai dash checks walls: a solid block ahead ends the dash early, the leftover distance becomes a short slide, and queued targets behind the wall are dropped.
- Added a debug cell-level item (1 gel at a work bench; cycles I → XII, then turns debug off).

# 1.6.0

- Cell level is now driven by boss progression instead of kill XP; skipping optional bosses never lowers it.
- Stage-based damage: I–XII base damage 28 / 38 / 50 / 62 / 75 / 88 / 102 / 118 / 136 / 156 / 180 / 210.
- Perks: level 2 extra third slash, level 5 post-iai invincibility, level 7 kill healing (3), level 10 wider deflection (radius ×1.5, angle ×1.25).
- Third hit now deals 65% path damage to every enemy on the forward path, with a slightly stronger step.
- The 1.5.0 kill-XP system, XP bar and +7% per-level scaling were removed.

# 1.5.0

- Added the cell level system: kills granted mastery, the weapon name showed `[I]`–`[XII]`, and each level added 7% base damage.
- Added level perks (extra third slash, post-iai invincibility, kill healing I/II) and visual growth (pale gold, red-gold, green cell trail).
- Mastery was saved per character; normal enemies gave 5, elites 8–12, bosses 60.

# 1.4.10

- Fixed the author avatar being colour-inverted: the white background was keyed out, so the launcher's dark panel showed through. The original white background and green line art are kept, scaled to 512×512.

# 1.4.9

- Shorter iai recovery: `DashEnd` 8 → 6 ticks, `Done` 6 → 4 ticks (about 0.23 s → 0.17 s total).
- Authors changed to "小绿 / 模组作者"; avatar uses `authors/xiaolv.png`.
- Description and store summary rewritten for players, with no dev notes or copyright text.

# 1.4.8

- Fixed heavy screen shake on multi-target iai: only the first hit of each dash triggers a camera punch (2.5 / 14 / 7 / 700).
- Minimum interval between the three hits raised back from 15 to 20 ticks; `useTime` / `useAnimation` follow it.

# 1.4.7

- All slash/charge/iai/hit effects scaled to 1.4×; the third-hit hitbox was realigned to the enlarged slash.
- Iai dash range grew from 12 to 15 tiles (`DashSpeed` 9.6 → 12.0, 20 ticks).
- The dash-hit white-red flash (style 5) lasts 6 × 4 = 24 ticks with linear fade.

# 1.4.6

- Iai dash range grew from 10 to 12 tiles (`DashSpeed` 8.0 → 9.6).
- Minimum interval between hits lowered from 24 to 15 ticks, with `useTime` / `useAnimation` set to 15.

# 1.4.5

- Iai dash range grew from 9 to 10 tiles (`DashSpeed` 7.2 → 8.0).
- The dash became a true 2D cursor-direction dash; the release arc, charge frames, path queue, deflection angle and camera shake all follow that vector.
- Styles 3 and 4 of the slash effect rotate toward the dash / cursor direction.

# 1.4.4

- Removed the burst ring on iai end (`KatanaBurstEffect` and its 28 dust).
- All effects scaled by 1.12×; minimum interval between hits set to 24 ticks and attack speed capped at 1.35×.

# 1.4.3

- Removed the magenta blade afterimages during the dash and recoloured pink/purple dust to silver/gold.
- Slash effects no longer rotate with the swing: they stay in front of `MountedCenter`, flipped only by facing; the player turns to the swing direction.

# 1.4.2

- Fixed charged iai breaking after `Item.channel` was set to `false`; channel and `SetDummyItemTime(2)` restored.
- Fixed "only the first hit works": `HattoriPlayer.PostUpdate` now detects the press edge and spawns the next swing, while `Shoot` only handles the first hit.

# 1.4.1

- All damage and hitbox sizes ×1.2 (three hits 54/66/78; iai 106/211).
- Fixed the "first hit only" issue and widened the chain window to 2 s.
- Removed the magenta piercing beam per request.

# 1.4.0

- Rebuilt the look from two reference videos: normal slash effects shrink to 0.82/0.86/0.90 and sit 14 px lower, hugging the blade and waist.
- Iai release arc scaled down from 1.65 to 0.92, with magenta/silver afterimage dust and four blade afterimages.

# 1.3.1

- Fixed the biggest visual issue of 1.3.0: white alpha masks re-tinted into white rings, orange solid bananas and rainbow arcs.
- The original `res.pak` RGBA is now kept as-is (B2/B3/B orange-red, A/LoadB cream, Slash white-red), drawn once with no extra tint or pink halo.

# 1.3.0

- Rebuilt the whole timing from the decompiled `tool.weap.Katana` logic and `data.cdb` `strikeChain`: 6/5/3 frame wind-ups, 0.1 s slashes, 0.1/0.3/0.4 s recovery, 1.5 s chain window, 45/55/65 damage.
- Charge threshold 0.5 s, iai base 88 with 2× at full charge, 9-tile range.
- Iai hits follow the original queue: first target about 10 frames after the dash starts, then one every 3 frames.
- Full official six-set slash frames; third hit gained the `stomp_char3` sound with ground dust and shake.
- Not yet ported: kill slow-motion, OnionSkin trails, `count:2` double hits, exact collision volumes.

# 1.2.0

- Blade changed to a 64×64 sprite cut from the official weapon icon (white/teal blade, gold guard, dark red grip), without the icon backing.

# 1.1.0

- Slash effects switched to the official `fxBeheadedKatanaA/B/B2` frames with white-alpha and pink/white layering.
- Sounds switched to official `weapon_katana_release1/2/3`, `charge2`, `hit1` (Ogg → 44.1 kHz PCM WAV).
- Added bullet deflection: enemy projectiles on the swing/iai path bounce back for double damage.
- Iai damage fixed at 88 (176 on crit, the original shows 179).
- Official assets are for local, non-commercial study only; rights belong to Motion Twin / Evil Empire.

# 1.0.0

- First release.
- Three-hit chain 45/55/65 with a 1.9 s chain window.
- 0.5 s hold for the iai dash: pierces enemies, resolves at 179 crit on sheath.
- Original pixel blade, slash arcs, iai beam, 80×80 icon and four sound effects.
