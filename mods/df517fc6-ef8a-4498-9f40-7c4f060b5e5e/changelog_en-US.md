# Weapon Out Lite（C#） 2.0.3-r.1 (2026-12-25)

Initial release of the Ning C# port, following the original mod's 2.0.2 configuration and defaults and retaining the Simplified Chinese text from the WeaponOutLiteCN patch.

- Displays the currently held item on vanilla and modded characters: on the back, at the waist, in hand, in both hands, floating and orbiting poses.
- Switches to combat stances after attacking or taking damage, and returns to idle after the configured delay.
- Draws arrows on bows, glow layers, and projectile textures for spears and yoyos.
- Pose, visibility, scaling and combat delay can be adjusted in the mod config "Personal Preferences".
- Retains the original default item overrides (Empress Blade and the three Jousting Lances) and mod call interfaces such as HidePlayerHeldItem and RegisterCustomItemStyle.

Requires Terraria 1.4.6 (301763). Rendering uses a mobile-safe approach without GraphicsDevice dynamic texture creation or pixel readback. The original experimental melee effects and debug test items are not included.

Original mod author: Flashkirby. Original mobile port reference: Animatak_. Simplified Chinese localization text: WeaponOutLiteCN patch. Ning C# port: 诺谛卡. Mobile localization and maintenance: 柠版泰拉启动器.
