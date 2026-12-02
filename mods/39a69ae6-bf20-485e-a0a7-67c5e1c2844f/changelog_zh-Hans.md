## 投掷长矛 2.5.4011-mobile.34（2026-12-03）

首次收录移动版。手持长矛可用屏幕按钮在突刺与投掷之间切换。修复切换时报错及切换后只挥动、未投出标枪的问题。

适用运行库 301720 至 301763，需要 SilkyUI。原作者 Plantare（世纪小花），移动版移植月中诗。按包内作者声明，仅限非商业使用。

## 投掷长矛 2.5.4011-mobile.34（2026-12-03）

首次收录移动版。手持长矛可用屏幕按钮在突刺与投掷之间切换。修复切换时报错及切换后只挥动、未投出标枪的问题。

适用运行库 301720 至 301763，需要 SilkyUI。原作者 Plantare（世纪小花），移动版移植月中诗。按包内作者声明，仅限非商业使用。

## 2.5.4011-mobile.34（2026-12-02 投掷形态回退到可用的原版出弹路径）

- 修复「切换形态时报错」：`S2JPlayer.TryToggleJavelinForm` 直接调用 `Item.GetGlobalItem<S2JGItem>()`，移动端运行时（BunnyLoader）在全局物品未挂到该物品实例时会抛 `KeyNotFoundException: S2JGItem does not apply to this Item`，按一次键就弹一次错误框。
- 现统一改走 `Item.TryGetGlobalItem`，并在取不到时退回自持记录（`S2JCompat.GetIsAJavelin` / `SetIsAJavelin`），按键不再报错。
- 切换目标改为优先取 `Player.HeldItem`（部分移动端运行时 `inventory[selectedItem]` 为副本，改它不生效），取不到长矛时才退回背包槽位。
- `S2JVanillaItem.TransIntoJavelin`、`GlovePlayer.ModifyWeaponDamage` 同步改用兼容层读取，避免同类异常。
- 修正上一版的编译错误：移动端的 `Item` 是值类型（句柄包装），不能作为 `ConditionalWeakTable` 的键，兜底形态改为按物品 `type` 记录；`GlovePlayer` 里改用直接引用 `S2JCompat`（`SpearToJavelin.S2JCompat` 会被解析成模组主类而不是命名空间）。
- 修正「按了切换键但形态不变」：移动端 `Item` 是值类型（句柄包装），`TryGetGlobalItem` 拿到的全局实例可能是临时副本，写进去的 `IsAJavelin` 读不回来，于是切换被静默吞掉。形态状态改由本模组自己按物品 `type` 记录（`S2JCompat.JavelinFormState`）作为唯一可信来源，全局实例仅在可取到时顺手同步，不再参与读取。
- 切换成功后聊天栏给出确认（「已切换为投掷形态 / 已切换为近战形态」），便于确认按键是否真的触发。
- 修正「聊天栏有提示、但形态没变」：切换时改的是按值取回的物品副本（移动端 `Item` 为值类型），写进去的 `useStyle` / `noUseGraphic` 不落地。现在切换直接操作真实槽位引用（`ref Player.inventory[selectedItem]`），`ApplyForm` 增加 `ref` 重载；并在 `PreUpdate` 里对当前投掷形态做每帧兜底（只写绝对值，重复调用安全）。
- 切换时向日志输出一行诊断：`S2J toggle: type=… form=… useStyle=… noGraphic=… spearSet=…`。
- 投掷形态不再把物品贴图藏起来（`noUseGraphic = false`）：手机端原本靠手持标枪绘制层显示外观，而该层在设备上不一定绘制（「手持长矛」配置关闭时完全不画），于是手上空着、看起来像没切换。
- 手持标枪绘制层增加「物品本体已绘制则不叠画」的判断，避免出现两把矛。
- 修正「切到投掷形态后只是挥动、不投矛」：不再只依赖 `GlobalItem.Shoot` 回调。投掷形态下把物品自身的 `shoot` 指向对应标枪弹幕并置 `noMelee = true`，即使运行时没有回调 `Shoot`，原版“挥动→发射”流程也会把标枪打出去；`shoot` / `noMelee` 的原值纳入形态快照，切回近战会还原。
- 增加两条探针日志：`S2J shoot hook:`（`GlobalItem.Shoot` 是否被回调）、`S2J modify-shoot-stats:`（`ModifyShootStats` 是否被回调）。
- 投掷初速与 PC 版对齐：投掷形态下把 `item.shootSpeed` 直接设为该长矛的 `JavelinShootStats` 初速（PC 版是在 `ModifyShootStats` 里做同样的换算），速度与抛物线随之一致；原值已进形态快照，切回近战还原。
- 投掷动画改为「挥动时不显示矛本体」：只在 `player.ItemAnimationActive` 期间隐藏物品贴图，平时仍显示武器。挥动时看不到拿矛在挥，只有标枪飞出，观感更接近投掷。
- 关键修复：投掷形态的 `item.shoot` 之前被置 0，原版会把它当成“无伤害、无弹幕”的物品，按攻击键毫无反应（表现就是“切了但什么都没变”）。现在把弹幕挂回物品（`JavelinProjID`），并保留 `shootSpeed = flySpeed`，走原版“挥动→发射”的流程，初速仍是 PC 版数值。
- 移除上一版自行生成弹幕的 `TryThrowOnStart`（它依赖输入轮询，在这套运行时不稳定）。
- 按用户要求去掉屏幕左侧的形态切换按钮及其绘制层，只保留键位与启动器自带触摸键。
- 修复 `CS1525`：局部变量名用了保留字 `using`，改为 `usingItem`。
- 投掷改为“攻击键触发”：不再等 `player.itemAnimation` 上升沿（该运行时不可靠，切换日志里 `anim=0` 就是证据），改为轮询 `Player.controlUseItem` / `Main.mouseLeft`，按物品 `useTime` 限速，行为等价 PC 版左键投矛。
- 修复 `CS0120`：静态绘制方法里不能直接用实例属性 `Mod.Logger`，点击日志改为经 `S2JPlayer.ToggleViaButton` 标记后在切换函数内统一输出。
- 形态切换冷却改为 `Main.GameUpdateCount` 时间戳，不再依赖 `PreUpdate` 每帧自减（原先一旦 `PreUpdate` 不被调用，冷却永远不回落，第二次起切换被静默吞掉）。
- 切换键同时识别 `JustPressed` 与 `Current`，兼容启动器把触摸按键合成成“单帧按下”的行为。
- 屏幕左侧新增可点的形态切换按钮（手持长矛时出现，点一下切换），不依赖物理键盘。
- 新增诊断日志 `S2J toggle called:` 与 `S2J btn: tap`，并给 `S2J toggle:` 追加 `special=` 字段，便于区分“没调用 / 调用了但形态表为空”。
- 修复 `CS1503`：移动端只有带 `IEntitySource` 的 `Projectile.NewProjectile` 重载，生成投掷弹幕时改用 `Player.GetSource_ItemUse`。
- 投掷形态不再绘制任何手中长矛/标枪贴图，只保留人物动作。
- 投掷弹幕改由模组在“起手那一帧”自己生成（初速 `flySpeed`、位置取持矛点、伤害/击退倍率一起算），不再依赖原版 `item.shoot` 流程。
- 投掷形态只在出招的那几帧显示手中标枪，出招结束立刻收起（上一版是全程显示，标枪贴图会一直挂在手上）。
- 投掷形态改为 PC 版的外观方案：隐藏物品本体（`noUseGraphic = true`），由手持标枪绘制层画出手中标枪。绘制层不再受「手持长矛」配置与“刚投过”状态限制，只看是否处于投掷形态。
- 绘制层加了数据/贴图空值保护，并输出一次 `S2J layer draw ok:` 日志，用来确认这层到底有没有在画。
- 玩法数值与规则未改动。

## 2.5.4011-mobile.18（2026-12-01）

- 将 SilkyUI（`ffacb771-9540-5b79-bf9d-f28d8a3e705e`）登记为必需前置。开启「投掷长矛」时，启动器会一并开启 SilkyUI（提示「已开启 投掷长矛 及其前置模组」）；若本机没有 SilkyUI，会弹出「需要前置 SilkyUI，请安装并启用」的提示。
- 说明：本模组自身不调用 SilkyUI 的界面 API（界面仍用原版 `LegacyGameInterfaceLayer` 绘制），此项仅用于把前置状态统一，避免依赖 SilkyUI 的其他模组逐个报缺前置。
- 玩法代码未做任何改动。

## 2.5.4011-mobile.17（2026-12-01）

- 适配柠版泰拉启动器 0.5.4.6（build 419）：该版本新增对游戏 build 301763 的运行时支持（原 301720 仍保留）。
- 模组 `gameVersion` 范围由 `[301720, 301720]` 放宽为 `[301720, 301763]`，两个游戏版本均可安装运行。
- 本移植使用的 4 个游戏钩子（`Main.UpdateTime`、`Main.DrawDust`、`Projectile.CanBeReflected`、`WorldGen.ShimmerCleanUp`）在新加载器中仍存在且签名一致，无需改代码。
- 未改动任何玩法代码。
