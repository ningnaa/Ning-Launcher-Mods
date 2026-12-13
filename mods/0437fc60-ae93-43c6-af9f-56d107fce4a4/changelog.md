## 星陨遗证 1.2.11-r.3（2026-12-13）

修复挥动卫戍圣剑时莲花剑阵连续报错、无法正常旋转的问题。保留多环旋转、索敌突进和命中回阵。沿用现有存档，仅限个人使用。

原作与移动版制作 江南梦。移动版汉化与维护 柠版泰拉启动器。原许可见包内说明。

## 星陨遗证 1.2.11-r.2（2026-12-13）

修正卫戍圣剑莲花剑阵在计时值缺失或弹幕位置被复用时可能出现的旋转异常。保留多环旋转、索敌突进和命中回阵。沿用原模组存档，个人使用许可见 license.md。

原作及移动版制作 江南梦。移动版维护 柠版泰拉启动器。

## 1.2.11-ning.1 (2026-12-01)
- 星泪钻计杀修复：去掉 damage<=0 过滤、OnKill 兜底取本地玩家、新增死亡跳变扫描 `sweepDeaths()` 与去重、每 10 秒诊断行。

## 1.2.10-ning.1 (2026-11-30)
- 星泪钻配置页补中文标签与说明（状态面板 / 显示完整列表 / 头顶飘字 / 死亡不清零）。

## 1.2.9-ning.1 (2026-11-30)
- 星泪钻（整合包内）：新增「死亡不清零」开关，开启后死亡保留累计与阶位。
- 修复杀怪数莫名回零：存档逐条 try + 冗余键 + 读档取最大值。
- 探针：`killJumpProbe` / `saveData` / `loadData` 三类日志。

## v1.2.2 · 2026-11-20

**Fixed: star tear no longer counts kills after a death**

- Kill counting moved from player hit hooks to the NPC death event; the hit hooks
  do not always fire on this loader, so a death (which zeroes progress) left the
  accessory permanently stuck at zero.
- Dropped the `NPCID.Sets.CountsAsCritter` lookup (the table can be unavailable in
  the merged pack and the exception was swallowed). Now uses the same rule as loot:
  skip units with <=5 max life or no attack.
- Diagnostics now print `kills / lowest / equipped / tier` every 10 seconds.
