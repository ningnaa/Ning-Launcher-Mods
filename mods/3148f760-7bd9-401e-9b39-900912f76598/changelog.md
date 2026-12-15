## 小肥鱼 1.0.92（2026-12-15）

工作台物品区改为五行，给材料详情和底部按钮留出空间。点面板外的空白处可以关闭面板，新增群系提示并修正台词。

主要面向单人和本地世界。涉及世界箱子和存档备份的功能以本地数据为准。

原模组作者 大肥鱼 & 半山口的H。柠版移植与维护 玖月酱。

# 更新日志

## 1.0.92

- 工作台物品区由 6 排改为 5 排，省下的高度让给材料详情和底部按钮，材料多的配方（如附魔剑）不再把四个按钮顶到屏幕外；面板整体上移 12 像素，滚动条长度与滚动范围同步按 5 排重算

## 1.0.91

- 台词统一成俏皮口吻：句尾补语气词和「～」，重复的「哦」压到 5 个（都是原有句子的）

## 1.0.90

- 台词「将物品丢进微光可以分解成合成物或上一级物」补全为「上一级物品」

## 1.0.89

- 修正台词错别字：「沙漠有时会挂起沙尘暴」改为「刮起」

## 1.0.88

- 萌新台词扩到 40 条：群系小攻略 32 条（海洋 3、太空 3、地狱 4、腐化 2、猩红 1、雪原 1、沙漠地表 2、沙漠地下 2、神圣 1、发光蘑菇地 2、地下 2、丛林 3、地牢 3、城镇 3）+ 8 条冷知识进空闲随机池；单句 1–45 字、不带句号、口吻更俏皮；台词表共 153 条

## 1.0.87

- 加入 30 条萌新向台词：25 条按群系触发（海洋、太空、地狱、腐化/猩红、雪原、沙漠地表与地下、神圣、发光蘑菇地、地下、丛林、地牢、城镇），5 条冷知识进空闲随机池；单句最长 38 字，中英双语

## 1.0.86

- 点面板外的空白处即可关闭面板（大胃袋/工作台、合成、建造、商店、拆家），面板被设备差异挡住时有了退出通道；判定用各面板实际绘制的区域与既有命中函数，面板边缘和面板内元素都算面板内
- 1.0.85 的返回键通道在柠版移动端收不到按键事件（返回键在底层被独占处理），不再作为主通道，改用上面的点外部关闭

## 1.0.84

- 作者署名改为玖月酱，原模组作者署名保留

## 1.0.83

- 命中区重建补上屏幕尺寸与可见槽位顺序签名：转屏/分辨率变化、槽位重排后不会再留下旧点击标签或旧几何
- 语言接口不可用时 UI 文案缓存直接绕过，切语言不会把旧语言文案钉死

## 1.0.82

- 运行优化：悬停与命中检测只遍历真实存在的元素（70 个格子 + 当前分类 + 10 个按钮），不再每帧空跑 500 个 id；面板布局、滚动位置和页面内容都没变时，不再重建命中区、不再整棵 UI 树重算几何

## 1.0.81

- 修复大胃袋合成站页的一键存入把整包物品都倒进站页：现在该页只收制作站，和页面用途一致

## 1.0.80

- 优化运行开销：移除高频诊断日志（每次抬手一条、每 5 秒一条、面板开启时每 2 秒一条），以及开合/存取/整理时全量扫槽位写快照；正常游玩不再付这份开销。描述文件去掉 BOM。清单不声明依赖、代码里也没有 SilkyUI 引用，不再需要 SilkUI

## 1.0.79

- 优化运行：储物/工作台面板开着时，聊天选项不再接收同一次点击（关闭面板那一下不会再被聊天选项吃掉）；面板已经打开或处在关闭静默窗口时，聊天里的“打开大胃袋/打开工作台”请求也不再排队重开

## 1.0.78

- 修复大胃袋关不掉、反复闪烁：打开逻辑在对话栏有内容时会把自己重新塞回队列，每帧清零重画、关闭后下一帧又被开回来；现在已打开时直接短路、去掉自排队、关闭即取消排队请求，关闭改为最终态

## 1.0.77

- 修复大胃袋关不掉、反复闪烁：触摸打开键只做了同帧去重，手指压着时会逐帧开/关对冲；改为 0.25 秒真实时间窗，并在关闭后的静默窗口内彻底不接开关请求，关闭那一下也不会漏回到底部按键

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

# Changelog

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
