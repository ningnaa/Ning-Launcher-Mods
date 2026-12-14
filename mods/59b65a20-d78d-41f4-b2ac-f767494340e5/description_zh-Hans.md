## 衣甲同效 2.0.0（2026-12-14）

收录正式版。时装栏盔甲和饰品生效，三套配装同时结算。

适用运行库 301720 至 399999。OMO（作者）、OOO（多饰品栏生效（思路参考））、水旁邊的山（时装套装生效（思路参考））。

衣甲同效 v2.0.0 正式版

让时装栏和装备栏一样吃属性，三套配装同时生效。只补结算，不改物品、不改数值。

【怎么用】
把想生效的盔甲放进时装栏 10~12、饰品放进 13~19，跟穿在装备栏一样起作用。
配装 1/2/3 各放一套也行，切配装时三套的内容同时结算。
真饰品栏 3~9、隐藏槽、其它配装的饰品，也能被时装栏这批东西借到效果，不用来回换装。

【生效范围】
· 时装饰品的功能、防御、回血、召唤位、炮台位、词缀、信息类
· 时装盔甲的防御、暴击、攻速、伤害、生命、蓝量，以及整套效果
· 日耀盾、甲虫球与壳鳞、幽灵治疗与穿透、星云增益球、星旋潜行、星尘守卫、蘑菇矿潜行、叶绿水晶、神圣闪避
· 另外两套配装的盔甲、饰品和套装
· 跨模组套装：原版表认得出的那几类，打开「跨模组套装走原生」就交原版跑；效果写在自己代码里的自判型不认

【设置页 · 21 项，改完立即生效】
配装1生效 · 配装2生效 · 配装3生效
时装饰品生效 · 时装饰品词缀生效 · 专家限定物品也生效 · 相同饰品只生效一次 · 收藏件不重复计算
时装属性也生效 · 散件也算属性
防御取较高者 · 时装栏盔甲不计入防御 · 其它配装盔甲不计入防御
时装套装生效 · 其它配装盔甲套装也生效 · 两套套装效果并存 · 套装生效时聊天栏提示 · 写套装诊断日志
跨模组套装走原生 · 接管甲虫buff · 覆盖模式清原版套装

【命令】
/vs 全部状态
/vs info 一行摘要
/vs dump 整份导出到存档目录的「时装栏状态.txt」
/vs reset 恢复默认设置
/vs on / off 总开关
/vs l1 / l2 / l3 单套配装开关
/vs a 饰品 · S 时装套装 · s 配装套装 · p 词缀 · d 去重 · n 提示 · log 日志 · g 防御四档
/vs 探针 逐件读数 · /vs 借位 借位来源 · /vs 跨模组 判能不能被原版认

【多人】
只在本机结算，没有联机同步。你看到的防御、增益、套装效果都是自己客户端的，服务器和其他玩家那边按原版数值算。
单人玩没有影响；多人里自己刷可以，PVP 会不对等。

【版本】
只在 1.4.6（301763）上实测过。manifest 允许 301720 以上，但旧版本没有验证，不确定缺哪个字段。

【出错怎么办】
模组自己出错时，聊天栏会打一行「[衣甲同效] 某处出错：原因」，同一种只打一次。日志里另有一条带时间戳的完整记录。
遇到就把那行原文记下来，用启动器的导出日志功能打包发过来。/vs dump 还能导出一份当前状态到存档目录。

【授权】
可以：本机游玩、自己备份、原封不动地分享给别人。
不可以：改完再发布、拆出素材另用、跟别的模组整合、拿去收费。
在游戏内正常游玩不受限制，以上限制针对重新分发和二次发布。

致谢：多饰品栏生效（OOO）、时装套装生效（水旁邊的山）提供了「临时换甲跑原版套装判定再还原」的思路，本模组据此用 C# 重写。

【已知边界】
· 另外两套配装的坐骑、宠物饰品会被直接骑上、换外观
· 装备栏和时装栏同时放花靴时，花会比正常密一倍
· 时装饰品如果带靴子、翅膀这类外观，视觉受真饰品槽的隐藏开关控制
· 星旋双击上升沿 15 帧，手机摇杆快速左右拨可能误触
· 多人只在本机结算，没有同步

开发记录、逐版改动、上机自检清单见模组文档目录。

【English】
Vanity items in the social slots (armor 10-12, accessories 13-19) grant full stats, set bonuses and effects, just like real equipment. All 3 loadouts settle at the same time, and accessories in the real slots (3-9), hidden slots and other loadouts can borrow these effects too. 21 toggles, applied instantly, no restart needed.
Cross-mod sets that vanilla recognizes can run natively via the "Cross-mod sets run native" toggle; sets that implement effects in their own code are not supported.
Single-player only: there is no netcode, so the server and other players still compute vanilla values.
Tested on 1.4.6 (301763). Errors print one chat line with the reason; /vs dump exports the current state to the save folder.
