## 可成长终极武器 0.3.75（2026-12-03）

首次收录。四把武器从 1 点伤害起步，可在工作台用坠落之星和对应材料合成，随 Boss 进度成长。天界柱提供职业专属加成，游戏内可打开进度面板。

适用于 Terraria 1.4.6（Build 301763）。原作者 Dragon_BOI，柠版重编译。作者授权上传，免费提供，仅限非商业使用。

# Growable Ultimate Weapons

All four endgame weapons start at 1 damage and grow back one step for every boss you defeat. Kill every boss and the 15-tier climb lands you back at roughly vanilla strength; the Celestial Pillars each give their class one extra step on top, and the Moon Lord adds a flat +50. You can craft them on day one and carry them through the whole run instead of swapping gear.

## How to get them

All four are crafted at a Work Bench from a single Fallen Star:

| Result | Class | Ingredients | Station |
|---|---|---|---|
| Zenith | Melee | Fallen Star x1 + Copper / Tin Shortsword x1 | Work Bench |
| Terraprisma | Summon | Fallen Star x1 + Copper / Tin Broadsword x1 | Work Bench |
| Last Prism | Magic | Fallen Star x1 + Sunflower x1 | Work Bench |
| S.D.M.G. | Ranged | Wooden Bow x1 + Fallen Star x1 | Work Bench |

All shimmer routes are disabled, including vanilla's own Zenith to True Copper Shortsword conversion. For a True Copper Shortsword use the Ancient Manipulator instead:

| Result | Ingredients | Station |
|---|---|---|
| True Copper Shortsword | Zenith x1 + Luminite Bar x1 | Ancient Manipulator |

Vanilla drops are untouched: the daytime Empress of Light and the Moon Lord still drop their original weapons. Existing weapons in old saves are recalculated automatically on load.

## Tiers

A tier equals one defeated boss; kill order does not matter and each boss counts once. 16 tiers total (0-15).

| Tier | Condition | Zenith | Terraprisma | Last Prism | S.D.M.G. |
|---|---|---|---|---|---|
| 0 | Start | 1 | 1 | 1 | 1 |
| 1 | King Slime | 10 | 9 | 9 | 9 |
| 2 | Eye of Cthulhu | 13 | 10 | 11 | 10 |
| 3 | Deerclops | 16 | 14 | 14 | 14 |
| 4 | Eater / Brain | 21 | 16 | 18 | 16 |
| 5 | Queen Bee | 27 | 20 | 22 | 19 |
| 6 | Skeletron | 33 | 24 | 26 | 23 |
| 7 | Wall of Flesh | 40 | 29 | 32 | 28 |
| 8 | Queen Slime | 46 | 33 | 37 | 32 |
| 9 | Destroyer | 53 | 37 | 42 | 35 |
| 10 | The Twins | 58 | 41 | 46 | 39 |
| 11 | Skeletron Prime | 65 | 45 | 50 | 43 |
| 12 | Plantera | 71 | 49 | 55 | 47 |
| 13 | Golem | 77 | 53 | 59 | 51 |
| 14 | Duke Fishron | 83 | 57 | 64 | 54 |
| 15 | Empress of Light | 90 | 61 | 69 | 58 |

## Pillar growth

Solar -> Zenith +15, Nebula -> Last Prism +9, Stardust -> Terraprisma +9, Vortex -> S.D.M.G. +9. Triggers as soon as the pillar dies, once per world; the weapon does not need to be held.

## Extras

Events +3 each (max +15), major nodes +6 each (max +18), Moon Lord +50. Stacked on top of the tier value, max **+83**.

## Stats

Crit ignores vanilla values: 0 at tier 0 (4% on the panel), scaling with tiers up to 22 for Zenith (26%) and 10 for the other three (14%). Zenith use time 30 -> 22, knockback 1 -> 10, crit 0 -> 22 on one shared curve. Last Prism mana and S.D.M.G. use time step down in four stages.

Fully maxed: Zenith **188**, Terraprisma **153**, Last Prism **161**, S.D.M.G. **150**.

## HUD

Toggle with the keybind (default O, mapped to an on-screen button on mobile). Checklists for bosses (16), pillars (4) and events (5), marked with `O` / `X`. Closed on world load, centered near the top of the screen.

## Credits

Port of the desktop mod `GrowableUltimateWeapons` by **Dragon_BOI**, with permission for a non-commercial free port and credit to the original author. Tier system, numbers and HUD reworked for the Bunny Loader build.
