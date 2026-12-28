## Lord of the Mysteries 0.6.3.7-r.2 (2026-12-28)

Adds eleven Beyonder pathways, potion and ritual advancement, bosses, sealed artifacts and sailing. Find the package in the 模组 folder on Quark Drive. Two advancement rituals are still unavailable.

Terraria 1.4.6 (301763).  
zhou（原模组作者）、诺谛卡（柠版移植）、柠版泰拉启动器（移动版汉化与维护）。

## Core Gameplay

- **Beyonder Pathways & Sequences**: Start at Sequence 9, brew and drink potions, complete each Sequence's ritual and advance all the way to Sequence 1. Every Sequence has its own abilities, ritual progress and advancement requirements.
- **Eleven Pathways**: Fool, Demoness, Error, Giant (Warrior), Red Priest (Hunter), Moon, Sun, Wheel of Fortune, Door, Black Emperor and Tyrant.
- **Spirituality & Sanity**: A dedicated Spirituality bar with regeneration and consumption. Beyonder abilities consume Spirituality, while certain Sealed Artifacts and high-Sequence powers can affect Sanity or inflict side effects.
- **Mythical Creature Forms**: High-Sequence Beyonders can transform into pathway-specific Mythical Creature forms with unique visuals, abilities and combat behavior.
- **Potions & Rituals**: Potion recipes, advancement rituals, material gathering and ritual checks for every pathway. Potion, ritual and Sequence states are saved with the player.

## World Content

- **Bosses & Enemies**: Ray Bieber, Giant King Aurmir, Uncontrolled Old Neil and their dedicated encounters, loot, Boss Bags and first-defeat rewards.
- **Sealed Artifacts**: Magician's Top Hat, Die of Misfortune, Polyhedron of Fate and others, each with its own mechanics, activity level and risk of losing control.
- **Realms & Dimensions**: Origin Castle (above the gray fog), Spirit World and Mirror World, with Spirit World exploration, Spirit Vision and spirit-form gameplay.
- **Town & Story NPCs**: Dunn Smith, Old Neil and others, with dialogue, favorability, story events, quests and clue items.
- **Reading & Collectibles**: Roselle's Diary, Klein's Diary, Blasphemy Slate, Blasphemy Cards, Theatre Manuscript Pages, Curtain Call Invitation and more.

## Ships & Ocean

- **Shipbuilding**: Build and customize ships with hull structures, sails/oars, cabins, furniture, onboard NPCs and shipyard interactions.
- **Sailing**: Boarding, steering, navigation, collisions, buoyancy and hydrodynamics, plus crew housing and management.
- **Sunia Sea**: The Sunia Sea region, tides/flooding, fishing, Fishmen, marine events, weather and exploration.

## UI & Mobile Support

- Includes the Spirituality bar, Sequence info, pathway panel, Sanity bar, paged Roselle's Diary, dialogue/favorability UI and the dog companion status panel.
- Adapted for Android touch controls, including panel taps, inventory/equipment interaction and mobile HUD. The dog companion now inherits the player's currently equipped armor and accessories instead of using a separate dog equipment inventory.
- Localization covers items, buffs, NPCs, boss dialogue, UI, config entries and mod description, with Chinese translations added while preserving the original English text where applicable.

## Port Notes & Known Limitations

- The original mod's `SubworldLibrary` / `StructureHelper` subworld and structure generation is adapted through a local compatibility layer on BunnyLoader's `ModSubworld`.
- Because BunnyLoader does not currently expose custom `Effect`, dynamic `Texture2D` or `SoundEffect` constructors, the following use equivalent fallbacks:
  - Origin Castle fog is drawn directly as a background;
  - Tyrant tornadoes play a pre-rendered static spritesheet;
  - Dynamic smoke and Silver Worm death particle textures use pre-generated assets or vanilla textures;
  - Ray Bieber's custom boss music falls back to vanilla music.
- Tyrant Sequence 2 "Catastrophe" ritual and Black Emperor Sequence 3 "Misfortune Mage" ritual were left as-is because the original mod did not implement them.
