## 0.15.0
- Bumped the mod version to 0.15.0 and updated the mod description and changelog
- Fixed WineFox-summoned minions, sentries, her LittleWhale and set effects such as the Stardust Guardian remaining after storing WineFox or turning into the player's summons; they are now cleared individually by WineFox's summon registries without touching the player's own summons, and can be taken over normally after re-summoning
- Added the storing cleanup behavior and touch scrolling quest lists to the mod description

## 0.14.243
- Fixed WineFox's summons becoming the owner's summons and staying after storing WineFox, and not being taken back after re-summoning: her summons are actually owned by the owner player, so storing now removes every wine-fox-summoned minion and sentry tracked in her summon registries (without touching the player's own summons) and resets the Palworld summon flags and matching summon buffs

## 0.14.242
- Fixed WineFox's summons, sentries, LittleWhale pet and armor set effects such as the Stardust Guardian remaining after storing WineFox: storing her into the talisman now immediately clears all projectiles owned by the synthetic player slot, summon registrations, LittleWhale state and matching summon buffs, then releases the synthetic player

## 0.14.241
- Performance: WineFox equipment and buff fingerprints are now calculated at most once per frame, reusing the result for repeated defense, movement and attack-speed queries
- Performance: synthetic-player trial failures now distinguish multiplayer (permanently inapplicable, cached) from single-player transient failures (retried after a cooldown) instead of retrying every frame
- Performance: full projectile ownership scans now run on a timer, while new projectiles are registered immediately before their first update so chained/delayed projectiles are not missed
- Performance: summoned-minion keepalive now checks registered sets instead of scanning every projectile slot; hurt panic, brain confusion and invulnerability timers share one dictionary lookup, with a combined keepalive buff check

## 0.14.240
- Self-check fix: the ranged approach branch still hardcoded a 3.4 movement cap instead of using WineFox's movement multiplier; it now scales with movement gear
- Self-check fix: Magiluminescence and Shadow Armor's 1.15x speed multipliers were not included in the synthetic-player trial calculation; they now count toward WineFox's actual speed
- Self-check fix: a failed synthetic-player trial could permanently cache the failure and stop recalculating defense and movement; failures now avoid writing the fingerprint and retry next tick
- Self-check fix: Brain of Confusion dodge now grants 80 frames of invulnerability (120 with Cross Necklace/Star Veil), and Crossed Heart Necklace grants 42 frames after a hit to prevent multi-hit attacks from landing repeatedly in the same dodge/hit window

## 0.14.239
- Fixed WineFox defense only counting base armor defense: shield accessory defense, Warding/Guarding/Armored/Hard defense prefixes and armor defense prefixes now apply by reading the synthetic player's full defense stats
- Fixed WineFox movement speed only recognizing the Dream Crystal: boots, Magiluminescence, Quick prefixes and other movement speed bonuses now apply using the synthetic player's movement and max run speed
- Fixed stale damage/attack-speed caches after reforging the same equipment: item prefixes are now included in the equipment fingerprint
- Added hurt-triggered accessories: Panic Necklace, Sweetheart Necklace and Crossed Heart Necklace now trigger 8 seconds of Panic speed after taking damage; Brain of Confusion now has a chance to dodge a hit and grants its 4-second crit and summon damage buff

## 0.14.238
- Water Pool, Honey Pool and Lava Pool LittleWhale tasks now show WineFox's overhead speech bubble immediately when the task is issued, then wait 5 seconds before LittleWhale starts building

## 0.14.237
- The quest create list and quest list now use fixed-height scrollable views with touch drag and mouse wheel support instead of squeezing every task onto one screen
- Added an exclamation mark to the end of the overhead lines for the Water Pool, Honey Pool and Lava Pool LittleWhale tasks

## 0.14.236
- Renamed the three quest panel entries to "Ask LittleWhale to Build Water Pool / Honey Pool / Lava Pool" and widened the name column to avoid overlap
- WineFox's triggered speech now appears as a bubble above her head instead of in the chat log
- Pool placement is one tile lower than before

## 0.14.235
- Added Water Pool, Honey Pool and Lava Pool tasks to WineFox's quest panel, fixed at 20×20 with no extra confirmation or parameter input
- Selecting a task makes WineFox say "Okay master~ I'll have LittleWhale build a 20×20 water pool / honey pool / lava pool" and commands LittleWhale's building service to build at WineFox's feet; water pool uses water, honey pool uses honey, lava pool uses lava
- WineFox's LittleWhale must be active; the task shows "LittleWhale building" while in progress and completes automatically when the build finishes

## 0.14.234
- Added LittleWhale pet linkage: placing a Mystic Whale Coin in WineFox's item storage automatically summons her own LittleWhale, and removing the coin dismisses it (the coin is not consumed)
- When the player summons LittleWhale, WineFox summons hers in sync; when the player dismisses it via the coin or buff removal, WineFox dismisses hers too, keeping the synthetic player online to maintain the pet buff and following behavior
- The LittleWhale pet buff is now controlled explicitly by the linkage module instead of relying on synced player buffs or persistent armor sets keeping the synthetic player online

## 0.14.233
- Self-check fix: Spectre Hood (1503) / Mask (2189) now keep the synthetic player active, and Spectre heal orbs (298) and Spectre Wrath (356) now temporarily switch Update context to the synthetic slot, fixing failed Main.myPlayer checks that prevented heal orbs from healing and ghosts from retargeting after a kill
- Self-check fix: set-generated projectiles such as Orichalcum petals (221), Chlorophyte crystal leaf (226/227), Titanium shards (908), Forbidden sandnado (656) and Stardust Cells (613/614) now also receive the synthetic Update context switch, fixing vanilla AI/Damage checks against Main.myPlayer == owner
- Self-check fix: hits from synthetic armor-set projectiles now settle through WineFox's on-hit accessory effects instead of falling into the synthetic player's self-heal branch
- Added all four Hallowed and Ancient Hallowed helmet variants (553/558/559/4873 and 4896-4899) to persistent updates so dodge works with any helmet variant

## 0.14.232
- Self-check fix: after the synthetic player became the projectile owner for vanilla OnHit callbacks, fox lookup/accessory checks used the synthetic slot and lost WineFox accessory on-hit effects (Blood Heart, Chaos Book, elemental debuffs, etc.); they now resolve back to the real player
- Self-check fix: the Solar shield counter projectile 608 was created and killed for its explosion while Main.myPlayer was not the synthetic slot, so Damage skipped PVE/PVP and dealt no damage; it now switches temporarily and restores afterward
- Self-check fix: hostile marks from WineFox weapon projectile hits are written back to the real player, preserving the original aggro record ownership

## 0.14.231
- Fully adapted vanilla armor set bonuses for WineFox: hits now resolve against the synthetic player's own gear, so Frostburn, Spectre healing/ghost, Nebula boosters, Beetle charging, Palladium regen, Orichalcum petals, Titanium storm, Holy Protection, Chlorophyte leaf crystal and Stardust Guardian trigger on WineFox instead of the owner
- Added defensive set adaptation: Hallowed dodge and cooldown, Solar shield consumption/explosion, Beetle defense stack reduction, Turtle/Cactus thorns and endurance damage reduction; removed when the set is taken off
- Added automatic handling for state/input sets: Shroomite stealth buildup, Vortex stealth auto-activation, Forbidden set auto-summoning its tornado on the current target, Nebula booster auto-absorption; Wood/Metal/Platinum set defense bonuses now count toward WineFox defense
- Molten/Snow sets grant their debuff immunities, Crimson set regenerates slowly, Gladiator set grants knockback immunity; sets with persistent stacks/cooldowns keep the synthetic player active while worn
- Hit context for synthetic projectiles now uses the synthetic player itself, with local item reservation restored for its drops; set-generated projectiles are no longer mistaken for weapon primary shots

## 0.14.230
- Fixed the synthetic player's own armor-set buffs being wiped every frame by player buff sync: Solar shields, Beetle defense/offense stacks, Chlorophyte crystal leaf and Nebula buffs are now preserved
- Solar, Beetle, Chlorophyte and Nebula sets now keep the synthetic player active while WineFox wears them, so set counters are not lost when out of combat
- Owner-side Beetle/Solar/Nebula set buffs are no longer synced to WineFox; set buffs still come only from WineFox's own equipment

## 0.14.229
- Fixed stale set bonuses remaining after WineFox removes or changes equipment: the Stardust Guardian now disappears immediately when the Stardust set is removed
- Equipment changes now clear the synthetic player's previous set state before recalculating with the new gear
- Set-marker buffs from the player (Stardust Guardian, Stardust Dragon, Terraprisma) are no longer synced to WineFox

## 0.14.228
- Updated the mod description with the current weapon coverage, independent summon pool, sentries, Stardust Guardian set effects and Palworld crossover summons
- Improved vanilla weapon support: melee, ranged, magic, whips, summons, bows with special ammo, rockets, charge/channel weapons and independent-AI melee weapons such as Solar Eruption; modded weapons and right-click alternate modes are not included
- Fixed some bows not changing ammo form on fire (such as Eventide and Bee's Knees) and some charge weapons not releasing when fully charged
- Fixed Foxparks flame origin/direction; Foxparks and Tanzee can now switch between summon mode and held continuous-use mode in the settings
- Improved the independent summon pool and sentries: fixed sentry damage, redeployment at fixed sentry points and Stardust Guardian set effects, with automatic redeployment when too far away
- WineFox combat stats are calculated from her own equipment while syncing the owner's player buffs; accessories and set bonuses come only from WineFox to avoid double-scaling player buffs
- Fixed whip speed buffs gained on hit not applying to WineFox and an extra 20-frame cooldown on WineFox whip attacks
