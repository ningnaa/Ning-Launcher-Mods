## 魔法存储 JS 版 1.0.0-r.3（2026-11-30）

修复灾厄及其他模组物品存入储存单元后，退出重进便从列表消失的问题。数量、武器前缀和物品自身状态都会保留，包括白色水球的开关。暂时停用物品所属模组、保存世界，再重新启用后，仍可取回物品。早期旧档若只留下临时数字编号，修复版会保留原记录，找回原物品仍需当时的编号对应关系。 JS 版储存界面用于单人模式。

制作人员 · Bloa（原包移动端移植与适配）、Absoluteaquarian（材质与设计）、Titan camera（移植者）、柠版泰拉启动器（移动版汉化与维护）

许可 · MIT

# 1.0.0-ningzh.1.fix.2

- 修复存储终端打开时，底层移动、跳跃和攻击触摸仍可能被激活的问题。
- 关闭终端后恢复原生触摸操作。

# 1.0.0 (retextured)

- Renamed to Magic Storage Adaptation; new description and credits.
- Crafting now plays the vanilla crafting sound, and taking, storing, quick stacking and depositing items play the vanilla item-grab sound.
- Storage Unit light now shows its state: green when empty, yellow when partly filled, red when full.
- Replaced all textures with the Magic Storage texture set (by absoluteAquarian & Contributors, MIT).

# 72

- Crafting tab: the recipe's ingredient list scrolls. Recipes with many ingredients (Crucible of the Cosmos and similar) no longer run over the Craft buttons: drag the list up or down; a scrollbar shows when there is more. Short recipes look the same as before, and stations and missing requirements scroll along with the ingredients.

# 1.0.3

- Touching or hovering an item shows the game's item tooltip: in every grid, on the recipe result, and on each ingredient row.
- Category filters stack: tap several category icons to show items from any of them (tap again to turn one off, All clears them). They combine with search, #category tags, Craftable only and the Using filter.
- Green/red recipe tint and the yellow selection frame now follow the slot's rounded corners.
- The tap-mode toggle is an item icon (Piggy Bank = take, Work Bench = show recipes) and the "recipes that use" filter shows the item's icon instead of its name.
- Recipe details now list every ingredient with Required (for the whole batch) and Stored (in the network, plus "(+N)" in your inventory), updating right after each craft.
- Batch crafting: -100 -10 -1 / +1 +10 +100 buttons set how many crafts one tap makes; the middle button resets to x1. Craft button reads "Craft xN"; Craft max is unchanged.
- Item slots (grids, recipe ingredients, result) use the vanilla inventory slot border.
- Category filters are item icons instead of words (Chest = All, Iron Broadsword, Iron Pickaxe, Iron Chainmail, Hermes Boots, Healing Potion, Dirt Block, Wooden Arrow, Iron Bar, Magic Mirror).

# 1.0.2

- Graveyard recipes: tap gravestones or tombstones in your inventory on the Storage Heart screen to install them (7 needed, any mix). They appear in the Stations tab, tap one twice to take it back. With 7 installed, recipes that need the Graveyard can be crafted from storage. Standing in a real Graveyard still works too.

# 1.0.1

- Recipe details show how many of each item a craft uses ("10x Iron Bar") and how many you have.
- Tap a crafting station in your inventory on the Storage Heart screen to install it; the "Install held" button is gone.
- New Stations tab: lists every installed crafting station; tap one to select, tap again to take it back.
- Fixed the search text not showing with the phone keyboard.
- Replaced the near-black boxes behind slots, search field and recipe details with the vanilla blue UI; slot backgrounds are drawn before icons so they cannot cover items.
- Storage blocks can be placed on top of, under or beside each other; they no longer need a floor or table.
- Tapping a Storage Unit also shows the combined slots of all connected units (two basic units = 80 slots).
- The search bar and recipe ingredient panel are outline-only (no filled box), so nothing can sit over their text and icons.
- The game's own Quick Stack to Nearby Chests button now also stacks into storage networks within 12 tiles (items the network already holds, from the main inventory).

# 1.0.0

- First release.
