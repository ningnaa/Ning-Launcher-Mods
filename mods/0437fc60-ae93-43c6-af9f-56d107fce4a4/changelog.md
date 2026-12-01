## 星陨遗证 1.2.11-ning.1（2026-12-01）

修复星泪钻漏记击杀的问题，补记未被原有击杀回调捕获的死亡，并防止同一敌人重复计数。

适用于 Terraria 1.4.5.8.6（Build 301720）。作者江南梦负责代码与美术。原许可允许署名转载完整整合包，禁止拆出素材二次发布或商用。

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
