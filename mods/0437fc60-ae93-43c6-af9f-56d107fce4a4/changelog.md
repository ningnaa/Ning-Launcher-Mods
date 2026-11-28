## 1.2.7-r.2（2026-11-26）

- 星泪钻面板和飘字只在实际需要显示时进入绘制批次。打开背包、箱子、NPC 对话或处于标题菜单时跳过批次。
- 已有的属性数值、开关、面板和原作者署名保留。

## v1.2.2 · 2026-11-20

**Fixed: star tear no longer counts kills after a death**

- Kill counting moved from player hit hooks to the NPC death event; the hit hooks
  do not always fire on this loader, so a death (which zeroes progress) left the
  accessory permanently stuck at zero.
- Dropped the `NPCID.Sets.CountsAsCritter` lookup (the table can be unavailable in
  the merged pack and the exception was swallowed). Now uses the same rule as loot:
  skip units with <=5 max life or no attack.
- Diagnostics now print `kills / lowest / equipped / tier` every 10 seconds.
