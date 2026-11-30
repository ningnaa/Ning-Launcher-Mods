## 魔法存储 C# 版 0.7.0.11-r.12（2026-11-30）

修复与瑟银等模组一起启用时，某些不发射弹幕的物品导致排序、筛选报错，进而卡在加载阶段、无法进入游戏的问题。继续使用原前置 absoluteAquarian Utilities。

制作人员 · absoluteAquarian & Contributors（原模组作者）、柠版泰拉启动器（移动版汉化与维护）、Bloa（JS 版移动界面参考）、Titan camera（JS 版移植与界面参考）

许可 · MIT

## 魔法存储 0.7.0.11-r.11（2026-11-29）

整理存储单元、库存和前置库的说明。

适用于 Terraria Build 301720。

制作人员：absoluteAquarian & Contributors（原模组作者）、柠版泰拉启动器（移动版汉化与维护）、Bloa（JS 版移动界面参考）、Titan camera（JS 版移植与界面参考）。

## 0.7.0.11-r.10（2026-11-28）

修复蓝色叶绿、泰拉等升级存储单元放置后外壳变黑或消失，分别加载方块贴图与背包图标。 适用于柠版泰拉启动器 0.5.4.5（417），需要 absoluteAquarian Utilities。

原作者：absoluteAquarian & Contributors。移动版汉化与维护：柠版泰拉启动器。

## 0.7.0.11-r.9（2026-11-27）

- 满仓储物单元以实际库存判断能否拆除，外观显示为空仓时仍保留库存。沿用传输音效和旧角色提示优化。
- 使用柠版泰拉启动器 0.5.4.5（417）及 absoluteAquarian Utilities 1.0.6.2-r.2。
- 原作者：absoluteAquarian & Contributors。移动版汉化与维护：柠版泰拉启动器。

## 0.7.0.11-r.8（2026-11-26）

- 旧角色的便携存储提示在进入世界时迁移，免去每次绘制遍历玩家。收到服务器世界进度时继续保留本地旧角色的提示。
- 原作者：absoluteAquarian & Contributors。移动版汉化与维护：柠版泰拉启动器。

## 0.7.0.11-r.7（2026-11-26）

- 物品传输音效只更新正在倒计时的储存中心。空闲、移除中心和退出世界时停止处理。
- 原作者：absoluteAquarian & Contributors。移动版汉化与维护：柠版泰拉启动器。

## 魔法存储 0.7.0.11-r.6（2026-11-24）

关闭存储界面时停止插入常驻界面图层，仍会完成界面关闭和鼠标状态恢复。

此版本适用于柠版泰拉启动器 0.5.4.3（415）和 Terraria Build 1720。 需要 absoluteAquarian Utilities。

递归合成烈焰箭仍可能卡住游戏。联机时请让房主和玩家使用相同版本。

absoluteAquarian & Contributors（原模组作者）、柠版泰拉启动器（移动版汉化与维护）、Bloa（JS 版移动界面参考）、Titan camera（JS 版移植与界面参考）。许可为 MIT。

## 魔法存储 0.7.0.11-r.5（2026-11-23）

- 修复联机物品提取、带自定义数据的大库存快照及存储核心升级和还原。修复私有存储的操作权限与创造单元状态同步。
- 修复移动房主合成和微光操作后库存不变的问题，以及制作站装入或取回不同步、取回重复入包的问题。
- 修复制作页容量显示、数量与稀有度升降序、微光结果区高度及普通物品预览报错。

适用于柠版泰拉启动器 0.5.4.3（415）及 Terraria Build 1720，需要 absoluteAquarian Utilities。联机请使用相同版本。递归合成烈焰箭可能卡住游戏，此问题仍在排查。

absoluteAquarian & Contributors（原模组作者）；柠版泰拉启动器（移动版汉化与维护）；Bloa（JS 版移动界面参考）；Titan camera（JS 版移植与界面参考）。许可为 MIT。

# 0.7.0.11-r.4 本地修复版 · 2026-11-22

- 修复同类型数据物品的点选提取、跨单元提取的数据合并与失败回滚，并显示 JS 物品的实际模组名称。
- 需要配套的 0.5.4.2 混用修复版启动器。
- 原作者与贡献者：absoluteAquarian & Contributors（原模组作者）；柠版泰拉启动器（移动版汉化与维护）；Bloa（JS 版移动界面参考）；Titan camera（JS 版移植与界面参考）。原许可见包内许可文件。

## 魔法存储 0.7.0.11-r.4 本地检查候选（2026-11-22）

- 修复部分提取带拆堆附加数据的物品时未执行拆堆回调的问题；拆堆回调失败时中止临时操作，保留原物品和提取请求。
- 需要柠版泰拉启动器 0.5.4.2 或更新版本。

原作者：absoluteAquarian & Contributors。移动版汉化与维护：柠版泰拉启动器。Bloa 与 Titan camera 提供移动界面及移植参考。原许可：MIT。

## 魔法存储 0.7.0.11-r.4（2026-11-21）

- 修复联机首次进房或重新加入时，魔法存储在接收初始地图期间提前请求区块、库存和单元外观导致掉线的问题。进入世界后会按权限补齐完整库存，库存同步期间保留已接收的物品。
- 适用于柠版泰拉启动器 0.5.4（413）及 Terraria Build 1720，需要 absoluteAquarian Utilities。联机房主和玩家使用相同版本。

原作者为 absoluteAquarian & Contributors。移动版汉化与维护为柠版泰拉启动器。Bloa 提供 JS 版移动界面参考，Titan camera 提供 JS 版移植与界面参考。原许可为 MIT。

## 魔法存储 0.7.0.11-r.3（2026-11-21）

- 修复手机房主收到进房玩家的存储权限列表请求时误按响应读取而报错的问题。进房玩家可接收房主返回的列表。
- 适用于柠版泰拉启动器 0.5.4（413）及 Terraria Build 1720，需要 absoluteAquarian Utilities。房主和玩家使用相同版本。

原作者为 absoluteAquarian & Contributors。移动版汉化与维护为柠版泰拉启动器。Bloa 提供 JS 版移动界面参考，Titan camera 提供 JS 版移植与界面参考。

## 魔法存储 0.7.0.11-r.2（2026-11-21）

- 修复世界加载后，储存核心和远程入口解析已有连接时可能发生的索引越界。
- 适用于柠版泰拉启动器 0.5.3（412）及更新版本和 Terraria Build 1720，需要 absoluteAquarian Utilities。

原模组作者为 absoluteAquarian & Contributors。移动版汉化与维护为柠版泰拉启动器。JS 版移动界面参考为 Bloa，JS 版移植与界面参考为 Titan camera。原许可为 MIT。

## 魔法存储 0.7.0.11-ningcs.1.fix.20261117.2.mobile4.draw3.ui.1（2026-11-20）

- 储存面板或使用指南失去绘制权限时会正常关闭。关闭储存面板后恢复启动器按钮，并可再次打开。
- 弹窗关闭后恢复游戏界面需搭配柠版泰拉启动器 0.5.2（411）或更新版本。适用 Terraria Build 1720。需要 absoluteAquarian Utilities。

制作人员：absoluteAquarian & Contributors（原模组作者）、柠版泰拉启动器（移动版汉化与维护）、Bloa（JS 版移动界面参考）、Titan camera（JS 版移植与界面参考）。

## 魔法存储 0.7.0.11-ningcs.1.fix.20261117.2.mobile4.draw3（2026-11-19）

- 修复 Android 上存储平台的图块动画帧处理和存储界面绘制。
- 适用于柠版泰拉启动器 0.5.1（410）与 Terraria Build 1720。需要 absoluteAquarian Utilities。

absoluteAquarian & Contributors（原模组作者）、柠版泰拉启动器（移动版汉化与维护）、Bloa（JS 版移动界面参考）、Titan camera（JS 版移植与界面参考）。
