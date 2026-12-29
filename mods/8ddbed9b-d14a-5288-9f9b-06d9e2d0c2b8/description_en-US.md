# Growing Weapon - Yamato

Original mod: YAMATO (yamatov2 0.3.0)
Original author: q
BunnyLoader port: 诺谛卡

A growth katana inspired by Devil May Cry. Craft Yamato at a Work Bench, then unlock moves and raise its damage as you progress through vanilla or Calamity bosses. One weapon covers a full action set: four-hit combos, directional charged slashes, Judgement Cut, Iai draw attacks, Angel/Demon/Mirage blades, sword arrays, portals, Devil Trigger and Judgement Cut End.

## Acquisition and Growth

- Craft Yamato at a Work Bench; the recipe, move values and unlock conditions are unchanged from the original mod.
- Without Calamity, progress through 11 vanilla trial stages; with Calamity, progress through 22 stages following Calamity bosses and Boss Rush.
- Defeating the matching bosses automatically raises base damage and unlocks or strengthens moves: vanilla route base damage 9 to 300, Calamity route 8 to 998.
- The item tooltip lists unlocked moves, trial progress and the next trial target.
- Easter egg: a character named `Vergil` starts at the final trial stage.

## Controls

- Left click: four-hit basic combo.
- Right click (no direction): hold to use Demon Wave.
- Up + right click, charge and release: Judgement Cut.
- Down + right click, charge and release: Iai draw slash.
- Left/Right + right click, charge and release: running Iai.
- Angel key: Angel Mirage Blades / hold for Angel sword array.
- Demon key: Demon Mirage Blades / hold for Demon sword array.
- Mirage Blade key: Mirage Blades / hold for sword array; press again while an array exists to fire it.
- Judgement Cut End key: tap for Judgement Cut End / hold for May Rain.
- Shadow Step key: Shadow Step.
- Angel + right click: portal (select a point on the fullscreen map).
- Demon + right click: Devil Trigger.

## Combat Resources

- Stamina caps at 100, recovers slowly outside Devil Trigger and on direct combo hits; Devil Trigger requires full stamina.
- Energy caps at 10 and builds from direct hits; some advanced moves consume energy.
- Devil Trigger lasts 30 seconds and grants max life x10, damage x2, defense x2, movement/flying speed x2 and attack speed x5.
- Judgement Cut End and May Rain have separate cooldowns; the HUD shows stamina, energy, charge, cooldowns and Devil Trigger time.
- Debug items and commands: tier up/down debuggers, `/yamato give|state|...`, `/yamatovalue <base damage>`.
- Client config: HUD visibility/position, screen shake, hide other players' effects and optionally hide phantom swords for Iai/Angel array/Demon array/May Rain. Server config: damage percent (10-1000) and debug logging.

## Port Notes

- Designed for single-player worlds.
- Mobile keeps the original five touch buttons and does not add extra buttons; right click uses the game's native right-click input, and fullscreen map teleport requires a one-second hold.
- Textures and audio are carried over from the original mod.

Credits to the original mod's referenced works: Calamity Mod, CalamityOverhaul, Calamity: Wrath of the Gods, MEAC, 森罗万象：森林之息.
