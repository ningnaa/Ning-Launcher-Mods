## Melee Weapon Effects (C#) 1.9.7-r.1 (2026-12-25)

This release syncs upstream 1.9.7 and is rebuilt for Bunny Loader 0.5.6.6 on the mobile launcher.

- Rebuilt with Bunny Loader 0.5.6.6 libraries; hit-stop screen shake and charge-attack screen shake now work through the updated screen-position dispatch.
- Charge-wave effects now use batched GPU primitives, reducing draw overhead while keeping the effect-quality options and the previous fallback path.
- Slash-cap counting, projectile blocking and swing-controller lookup now inspect live projectiles only, reducing work when many projectiles are active.
- Fixed the author avatar and removed duplicate code and outdated notes. Classic slashes, alternating combos, hit feedback, charged attacks, settings and lightweight mode remain, with gameplay and values unchanged from 1.9.6.
- Spears, boomerangs, yoyos, flails and other non-standard swing weapons remain untouched; damage handling and vanilla projectiles stay independent.

For Terraria 1.4.6 (301763). Original mod by WindMind. Mobile port by 小绿. Mobile localization and maintenance by 柠版泰拉启动器.
