# HattoriKatana 1.8.3

柠版启动器 0.5.6.6 / 泰拉瑞亚手机 1.4.6 的 C# 模组源码。
以 1.7.4-r.2（柠版泰拉启动器维护版）为底本清理冗余代码，1.8.0 起适配 0.5.6.6，1.8.1 微调距离并加后摇，1.8.2 重做斩线绘制并把居合改为瞬移斩，1.8.3 出刀即解除居合无敌 + 落地整段收招锁出刀。

- 入口：`HattoriKatana.cs`
- 物品：`Content/Items/Weapons/HattoriBlade.cs`（含 BL 兼容层 `Shoot` 桥）
- 连段/蓄力状态：`Common/Players/HattoriPlayer.cs`
- 挥砍与居合控制器：`Content/Projectiles/KatanaSwing.cs`
- 斩击/居合特效：`Content/Projectiles/KatanaSlashEffect.cs`
- 击杀顿帧：`Common/KatanaKillStop.cs`（模组设置可关）
- 官方刀光帧：`Content/Projectiles/KatanaSlash*.png`、`KatanaLoadB_*.png`、`KatanaHitSlash_*.png`（共 45 帧）
- 官方音效：`Assets/Sounds/Katana*.ogg`（1.6.7 起用 OGG Vorbis，1.2 MB → 116 KB）

## 居合瞬移（1.8.0，1.8.1 调整）

- 蓄势 8 帧 → `DoBlink()`：沿瞄准方向以 8px 步长扫描，找最远的、玩家整个碰撞箱（内缩 2px）不压实心块的位置，最远 `18 × 16 + 继承冲刺 × 5 ≈ 18~21 格`。
- 落点用原版 `Player.Teleport(topLeft, TeleportationStyleID.NoEffect)` 瞬移（不走原版传送尘/音效），传前查 `PlayerLoader.CanBeTeleportedTo(owner, pos, "HattoriKatana/HattoriIai")`。
- 视觉：起点向心坍缩银尘、落点炸开银/金火星；`DashAfter` 7 帧内用自带贴图 `Content/Projectiles/BlinkLine.png`（32×16，左端锚点按 length 拉伸）画一条柔光+白芯的斩线，并沿路径摆 6 把刀影残像（`DrawBlinkTrail`）。1.8.2 起不再用 `MagicPixel` 做非等比拉伸——手机上那会把 1×1 像素放大成半屏白块。
- 伤害：`CollectDashTargets(start, end)` 仍按 128×1.4 宽判定线收集目标，瞬移到位后按原伤害公式逐个结算；弹反在起点/中点/落点各扫一次（半径 200×1.4）。
- 联机：`SendExtraAI` 额外同步 `DashStart/DashEnd`，客机在 `DashAfter` 段同样绘制斩线与残影。
- 后摇：`DashAfter`（7 帧残留）→ `DashRecover`（12 帧后摇）→ `Done`，这 19 帧全程无敌。1.8.3 起出刀锁在**瞬移当帧**就写入（`DashLockTicks = 7 + 12 + 1 = 20`，`HattoriPlayer.IaiRecoverTicks` 同时拦 `CanUseItem` 与连段补发），残影那 7 帧也点不出下一刀。
- 无敌与解除（1.8.3）：`KatanaSwing` 里所有给无敌的地方统一走 `HattoriPlayer.GrantIaiImmunity(ticks)`（只在比当前 `immuneTime` 更长时才接管并记入 `IaiImmuneTicks`，该计数每帧递减，原版受伤无敌不会被覆盖）；`SpawnCombo` 开头调 `ClearIaiImmunity()`——出新一刀就把居合残留的无敌（含等级 ≥5 收招后的 30 帧）收回，`immuneTime` 比计数大时说明是原版/别的来源的无敌，不动。

## 打包规则（0.5.6.6）

- `manifest.json` 在包根，`blVersion: 3`，`entry` 指向 `HattoriKatana.dll`。
- 包内同时带 `HattoriKatana.dll`（包根预编译产物）和源码，启动器优先加载 DLL。
- 不放 `bin/`、`obj/`、`.csproj`、`.pdb`：`check_bl.py` 直接判失败。
- `Content/` 下每个 `.cs` 必须有同名 `.png`（`KatanaSwing.png`、`KatanaSlashEffect.png` 是占位图，实际贴图走 `Texture` 重定向）。

## 编译与自检

参考集来自 0.5.6.6 APK 的 `assets/dotnet`（`BunnyLoader.dll` + 83 个程序集，见 `../柠版编译检查/refs-0.5.6.6.rsp`），在本目录执行：

```bash
/home/user/.dotnet/dotnet /home/user/.dotnet/sdk/10.0.404/Roslyn/bincore/csc.dll -nologo \
  -target:library -langversion:latest -nullable:disable -optimize+ -out:HattoriKatana.dll \
  @../柠版编译检查/refs-0.5.6.6.rsp $(find . -name "*.cs" | tr '\n' ' ')

zip -q -r ../服部的武士刀-1.8.3.bl . -x ".*"
```

自检脚本：

```bash
bash ../柠版编译检查/check_compile_0566.sh ../服部的武士刀-1.8.3.bl
python3 /home/user/Doubao/chats/38457533587296770/check_bl.py ../服部的武士刀-1.8.3.bl
```