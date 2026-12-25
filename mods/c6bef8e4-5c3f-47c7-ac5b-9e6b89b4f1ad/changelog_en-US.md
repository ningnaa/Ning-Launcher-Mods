## ShieldSin (C#) 0.7.12-r.1 (2026-12-25)

This release syncs upstream 0.7.12 and is rebuilt for Bunny Loader 0.5.6.6 on the mobile launcher.

- Fixed the Wrath attack-speed bonus interfering with non-weapon items such as the Magic Mirror, Magic Conch, potions and food, where the animation played but the effect did not trigger. The bonus now applies only to weapons and tools; its values are unchanged.
- Fixed items sometimes being used twice while the Seven Sins effects were active by keeping use time and swing animation in sync.
- Fixed the Take All button leaving already-retrieved armor in the vault; only pieces that do not fit in the inventory stay stored.
- Take All now returns gear in stacks by matching type and prefix, and the vault gains backup and automatic recovery while preserving item prefixes.
- Improved vault and Seven Sins panel performance, completed sin-progress sync in multiplayer and cleared temporary state when changing characters or worlds.
- Rebuilt against Bunny Loader 0.5.6.6 with no gameplay or numerical changes.

For Terraria 1.4.6 (301763). Original creator: 小绿 (visuals and integration). Mobile localization and maintenance by 柠版泰拉启动器.
