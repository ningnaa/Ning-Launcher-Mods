# Changelog

## 1.1.3

- Fixed the draggable main-menu widget wrongly following taps elsewhere on screen; drag gestures now lock to one touch coordinate chain
- The widget is now drawn only once after the menu is fully drawn, removing flicker when it overlaps other UI

## 1.1.2

- The storage bag and workbench grids now support drag-to-scroll by touching and sliding anywhere in the content area, instead of only dragging the thin scrollbar on the right
- Once a swipe passes the threshold the press is treated as scrolling and no longer triggers slots or buttons; taps still work as normal

## 1.1.1

- Fixed the stutter introduced in 1.1.0: material counting no longer walks every owned item type to test recipe groups; it only checks members of the relevant group, so opening the workbench is smooth again
- Inventory signature and craftable-recipe refresh are throttled to avoid needless per-frame scans

## 1.1.0

- Fixed workbench crafting consuming only the group-substitute material while leaving the other ingredient untouched: a Gold Pickaxe (12 Gold Bars + 3 Wood) used to eat only wood and keep every gold bar; now both ingredients are deducted correctly

## 1.0.99

- Right-click lookup now only responds to the on-screen "right-click" shortcut button; finger taps on chests, NPCs or item use are no longer treated as right-clicks, so interacting while holding an item no longer opens the lookup page

## 1.0.98

- Quick lookup is available again through two entries: right-click on an item slot, or the on-screen hotkey button
- The right-click lookup only counts presses started after the inventory/chest was already open, so the click that opens a chest or talks to an NPC no longer triggers it

## 1.0.97

- Quick lookup now remembers the last item hovered while the inventory was open, so pressing the hotkey still works after your finger leaves the item slot
- Right-clicking a talkable NPC no longer also opens the pet menu when the whale overlaps that NPC; the NPC dialogue/shop wins

## 1.0.96

- Quick lookup now only responds to the hotkey (G by default, or the on-screen keybind button while the inventory is open); right-click no longer opens the lookup page and is fully left to vanilla chest opening and item use

## 1.0.95

- The "← Prev / Next →" page bar in the pet chat now uses touch-aware hit testing and a wider finger tolerance on both segments, so paging no longer fails intermittently on phones

## 1.0.94

- Right-clicking a chest no longer gets hijacked into the pet menu while the whale overlaps it; the chest opens first
- The same right-click that opens a chest no longer pops the item lookup page afterwards

## 1.0.93

- The pet chat no longer disables the smart cursor across the whole chat area; item use is only blocked while a finger is actually pressed on a clickable option, grid cell or page bar

## 1.0.92

- The crafting grid now shows 5 rows instead of 6, freeing height for the material panel and the bottom buttons so recipes with many materials no longer push the buttons off screen; the whole panel sits 12 px higher and the scrollbar and scroll range follow the new row count

## 1.0.91

- Chat lines given a lighter tone; repeated line endings trimmed to five

## 1.0.90

- Shimmer line wording completed

## 1.0.89

- Fixed a typo in the desert sandstorm line

## 1.0.88

- Beginner chat lines grew from 5 to 40: 32 biome tips (ocean 3, space 3, hell 4, corruption 2, crimson 1, snow 1, desert surface 2, desert underground 2, hallow 1, glowing mushroom 2, underground 2, jungle 3, dungeon 3, town 3) plus 8 trivia lines in the idle pool; every line is 1-45 characters, no full stops, a lighter tone; the table now holds 153 lines

## 1.0.87

- Added 30 beginner-facing chat lines: 25 tied to biomes (ocean, space, hell, corruption/crimson, snow, desert surface and underground, hallow, glowing mushroom, underground, jungle, dungeon, town) and 5 trivia lines in the idle pool; longest line 38 characters, bilingual

## 1.0.86

- Tapping blank space outside a panel now closes it (storage/crafting, crafting, build, shop, demolition), giving a way out when device differences cover the panel; hit testing follows each panel's actual drawn area and existing hit functions, so panel edges and every in-panel widget count as inside and are never misread

## 1.0.84

- Author credit changed to 玖月酱; the original authors remain credited

## 1.0.83

- Hit-region rebuild now also tracks screen size and the exact visible-slot order; rotation/resolution changes and reordering can no longer leave stale click tags or geometry
- UI text cache bypasses itself when the language API is unavailable, so a language switch can never pin old-language strings

## 1.0.82

- Runtime optimization: hover and hit tests now walk only elements that actually exist (70 slots + visible categories + 10 buttons) instead of 500 ids every frame; when the panel layout, scroll position and page content are unchanged, the hit regions and the UI element geometry are no longer rebuilt and the whole UI tree is no longer recalculated every frame

## 1.0.81

- Fixed the station page's deposit-all button pulling every inventory item into the station page: the station page now only accepts crafting stations, matching what the page is for

## 1.0.80

- Runtime cleanup: removed the high-frequency diagnostic logs (one per touch release, one every 5 s, one every 2 s while a panel is open) and the full slot scan + snapshot written on every open/close/deposit/withdraw/sort, so normal play no longer pays that cost; the description files no longer carry a BOM. The pack declares no dependencies and the code contains no SilkUI references, so SilkUI is not required

## 1.0.79

- Runtime polish: while the storage or crafting panel is open, chat options no longer take the same tap (closing the panel can no longer be swallowed by a chat option), and "open storage" / "open crafting" chat requests are ignored while that panel is already open or inside the close lockout

## 1.0.78

- Fixed the storage panel refusing to close and flickering: the open path re-queued itself whenever the pet chat had content, resetting the fade every frame and reopening right after each close; now open is a no-op while already open, the self-requeue is gone, and closing cancels any queued open so closed is final

## 1.0.77

- Fixed the storage panel refusing to stay closed and flickering: the touch toggle only de-duplicated same-frame calls and kept toggling every frame while a finger was held down; now throttled by a real 0.25 s window, with all toggle requests ignored during a short close lockout so the closing tap cannot leak into the HUD buttons

## 1.0.76

- 修复关闭大胃袋时面板多画一帧导致的闪烁，关闭改为与原生背包同时消失

## 1.0.75

- 修复大胃袋里存有当前未安装模组的物品时，读取人物存档报缺失物品依赖、无法进入游戏；缺失条目会保留到重新安装该模组后恢复

## 1.0.74

- 修复回家和传送在未使用死亡点时只回到世界出生点，改为优先使用床设置的重生点

## 1.0.73

- 大型战斗场地面板进一步缩小并压缩行距，确保全部选项和确定取消按钮完整显示在屏幕内

## 1.0.72

- 缩小大型战斗场地面板，按屏幕高度自适应，避免超出屏幕

## 1.0.71

- 大型战斗场地改为独立参数面板，基准点、尺寸、间距、封边、锤台阶、背景墙和环境集中设置

## 1.0.70

- 修复大胃袋拾取物品时点击穿透到底层槽位和按钮

## 1.0.69

- 工作台面板整体上移，避免底部按钮被屏幕挡住

## 1.0.68

- 工作台成品格支持长按连续制作

## 1.0.17

- 主菜单可拖动的小肥鱼加入台词：柠姐姐是好人~ ヾ(≧▽≦*)o

## 1.0.16

- 加入宠物鲸「小肥鱼」的新台词：柠姐姐是好人~ ヾ(≧▽≦*)o

## 1.0.4

- 加入聊天框主菜单收藏：右键选项或点右侧 ☆ 收藏，已收藏项带 ★ 并按收藏顺序置顶；收藏顺序写入玩家存档

## 1.0.3

- 加入背包快捷查询：鼠标指向物品按右键或 `G`，直接查看来源、用途和配方
- 加入神秘鲸币右键切换外观

## 0.9.303

- 补全建造与拆家：真实图格贴图预览、微光保护、钓鱼池脚下/头顶两种基准点、大型战斗场地 14×14 环境垛

## 0.9.257

- 加入 11 类分类商店与研究数量提示，并接入魔法存储，可读取附近存储核心和存储单元
- 加入大胃袋「快速堆叠进大胃袋」按钮

## 0.9.235

- 加入 NPC 幸福度
- 加入更好的体验/魔法存储兼容物品：自动钓机商店、开局礼包建造魔杖/金字塔定位球、魔法存储核心/制作单元/存储单元
- 新世界加入小肥鲸

## 0.9.209

- 加入物品查询：来源、用途、合成材料、合成站、生物掉落和历史搜索
- 加入找箱定位：扫描全世界箱子，选中物品后把箱子标在大地图
- 加入 14 种地形扫描
- 加入刷怪监视与保底
- 加入信息菜单：时间、附近稀有生物、生物掉落和「帮我捡东西」

## 0.9.195

- 加入随身恶魔祭坛、随身猩红祭坛合成站
- 加入二刷助手：面对已击败 Boss 的再次战斗，宠物鲸小肥鱼会助战
- 加入宠物技能解锁系统
- 加入渔获交易
