# Weapon Out Lite（C#） 2.0.3-r.1 (2026-12-25)

Original mod author: Flashkirby  
JS port reference: Animatak_  
Simplified Chinese localization: WeaponOutLiteCN patch  
BunnyLoader C# port: 诺谛卡  
Mobile localization and maintenance: 柠版泰拉启动器

WeaponOut Lite is based on the held-item display feature from WeaponOut, focusing entirely on showing the item you are holding on your character.

## Features
- Displays the currently held item on your character: on the back, at the waist, in hand, in both hands, floating and orbiting poses
- Switches to combat stances after attacking or taking damage, and returns to idle after the configured delay
- Draws arrows on bows, glow layers, and projectile textures for spears and yoyos
- Adjust poses, visibility, scaling and combat delay in the "Personal Preferences" mod config
- Keeps the original default item overrides (Empress Blade and the three Jousting Lances)
- Keeps mod call interfaces: HidePlayerHeldItem, RegisterCustomItemStyle, RegisterItemHoldPose, RegisterItemSpriteTurn and more

## Port notes
- Recompiled in C# for BunnyLoader. Rendering uses a mobile-safe approach without GraphicsDevice texture creation or pixel readback.
- Config options and default values follow the original mod version 2.0.2. Localization keeps the original en-US and the zh-Hans text from WeaponOutLiteCN.
- The original experimental melee effects and debug test items are not included.
