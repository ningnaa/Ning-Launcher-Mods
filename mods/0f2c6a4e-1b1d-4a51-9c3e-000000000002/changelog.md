## 瑟银（Thorium）· 柠版 432 r1022（C#） 0.0.133（2027-01-01）

r1022 调整简体中文物品提示，优先使用当前已加载的中文物品名。其他语言不应用这层覆盖，物品编号和素材保持不变。

非官方、非盈利移植测试版，仅供免费使用，禁止售卖和变相收费。原包面向柠版 432，游戏版本为 1.4.6（301763）。请先备份人物和世界，只启用一份瑟银，联机各端使用同一版本。

原作 DivermanSam & the Goons · 跨平台移植 FatCat · 柠版维护优化 木木Mokuzai · 柠版移植修复 冬霖茆˶╸▵╺˶

## r1021 · 2026-12-31

从 r1019 续做：蝙蝠魔杖保留旧 ID，换为原创武器图和四帧幻蝠弹幕；恢复动能刀粒子、两把矛的注册、碎冰斧与子爵手杖的原版参数，以及两种喂鸟器的物品贴图与放置限制。补图鉴掉落展示，修订个别 NPC 的朝向和投手技巧点的扣费/恢复。蝙蝠子爵本体与辉光统一朝向，午夜低音冲击波单次灵感为 1，投掷节省不再残留到卸装后或应用到非投掷武器。手机、多人及全流程待确认。

## r1019 · 2026-12-30

- 调整三灵轮换、首领血条、噬梦者六套攻击和预警。按原包修订水母皇后的漩涡和触手，分开重叠的小水母，修复极地遁蛛的首次自然刷新条件。
- 哨兵跳过空目标，激光生成失败后再试。扭曲剑鞘锁定本次命中的目标，宝藏袋多个掉落入口共用一次发放记录。
- 保留 r1018 的飞行修正和灵感圆盘。非官方免费测试。备份角色与世界，只启用一份瑟银，联机各端请使用相同版本。手机与多人实测待验。

## r1018 · 2026-12-30

- 补齐 13 种翅膀的水平加速、速度与飞行时间，恢复专属飞行动作。保留灵感圆盘。
- 修正坐骑分层尺寸、增益图标、长矛方向与法杖握姿，处理风暴信号弹装填及弹幕取错模组的问题。
- 删除旧版零魔力虚金法杖，旧名映射到正式物品。修正宝藏袋和设置中文，停用泥土测试配方与运行计数。
- 仅供非官方免费测试。请先备份人物和世界，只启用一份瑟银。已做离线核验，手机实测待确认。

## r1017 · 2026-12-30

- 灵感不足时显示头顶圆盘。0 点时没有亮格，恢复时逐格点亮。回满后即使仍手持乐器，也会在 40 次游戏更新内淡出。再次消耗会重新显示。
- 修正镜头和界面缩放下的定位，死亡、幽灵及出屏时隐藏。沿用三张原始帧条，按需缓存。此次只改圆盘显示，灵感消耗、恢复、装备加成和存档不变。

非官方非盈利移植。适配柠版 0.5.6.7（432）和游戏 1.4.6（301763）。备份存档，仅启用一个 ThoriumMin。已做离线回放，安卓真机待验收。

## r1016 · 2026-12-29

- 修复门、椅子、挂旗等的放置方向和挂法。补齐金属锭、部分植物与火盆等物块的尺寸和支撑条件。
- 修正喂鸟器的存档识别和六格交互。梳妆台上排储物、下排换装，装有物品时保护储物格。恢复渊光篝火亮灭和火盆的附近效果。
- 七面令旗分别传递效果编号，修正魔力、暴击、增伤和赏金结算。处理程序集验证发现的 28 处问题。

非官方非盈利移植。适配柠版 0.5.6.7（432）和游戏 1.4.6（301763）。备份角色和世界，只启用一个 ThoriumMin。已做离线核验，安卓实机和联机仍待验收。

## r1015 · 2026-12-29

- 修正 7 种钓竿的钓线调用。晶体收集者和元灵捕鲸者的浮标可以同时绘制钓线和发光层。
- 补上 25 种箱子的开箱逻辑，区分普通箱与钥匙箱。调整箱子的地图名称、颜色和空箱清理。调整 3 种火把的地图颜色与房间光源标记。
- 扭曲剑鞘识别柠版挥砍命中。动能刀在换武器或死亡时结束。蝙蝠魔杖保留自己的弹幕，取消近战判定，旧贴图仍待确认。
- 水母皇后的舞动水母弹幕按 4 帧绘制。堕落注视者和巫妖转阶段时保留生命上限，联机由服务端同步。宝藏袋按怪物实例防重复结算。

## r1014 · 2026-12-29

- 为 7 种浮标补画钓线，调整音乐盒、扭曲剑鞘、动能刀和 5 种矛的行为，修正 4 种图腾的哨兵标记。
- 修正部分物品和坐骑增益的贴图引用，补齐深海背景与图标的兼容路径，调整深海音乐切换与地图名称。
- 调整末日预言者的硬币在联机时的召唤流程、极地遁蛛的形态切换、水母皇后随从的出生位置和部分首领的难度血量。限制同一次掉落中的同名宝藏袋重复发放。

## r1013 · 2026-12-28

- 修复斩龙剑、玫瑰伞刃和骨锯普攻时只见动作、看不到武器的问题。恢复恐惧之锋、肉食者之牙、光明使者战锤和暗钢阔剑的普攻近战判定。
- 地狱戟突刺命中重新积攒充能，满 5 次后下一击横扫并释放火焰漩涡。修正神圣之锤、惩魂锤、新月玫瑰、幻影臂炮和风水先生的画笔的主副攻击显示。
- 内置近战特效接管的原版剑改由人物手持层绘制。关闭刀光、起手或切换武器时单独检查剑身。多人挥剑分别记录朝向与武器，避免残影抢占当前动作。

## r1012 · 2026-12-28

- 按瑟银 1.7.2.8 的装备定义，为 125 件装备接入 131 层穿戴贴图，涵盖盾牌、鞋、腰饰、项链等部位。
- 恢复 8 件物品的动画、36 种食物和饮料的分帧，以及 72 件地面物品的发光效果。补回征服者勋章旋转和三种大型宝石的闪动。
- 修正风暴雏鸟、血滴、能量屏障、尸花花瓣、堕落窥视者第二形态和潮汐泡影的分帧。补回四种宝石小动物的发光层。
- 部分 PNG 降低无损压缩率，保留原图尺寸与像素。约 144 MB，请预留导入空间。

## r1011 · 2026-12-28

- 按瑟银 1.7.2.8 源码补上 52 件护甲的单件效果，修正瑟银、泰坦等套装的判定和加成。
- 修正战盾、靴子、宝石戒指、弹药与药水的加成。荧光套分别记录火箭、箭和子弹射击次数。
- 修正鞭梢命中和召唤饰品联动，手机可用“瑟银·副攻击”释放跟随物。
- 移除部分武器重复回血，修正治疗加成、治疗统计和队友判定。
- 木木Mokuzai 的头像改为完整原图等比缩放。

## r1010 · 2026-12-28

修复掉落查找、宝藏袋、旗帜计数、赏金合同、厨师商店和部分首领的击败记录。补上墙与旧物品的放置设置，修正配方。测试用的泥土配方已默认关闭，可在 ThoriumRecipeConfig 中打开 LegacyDirtRecipes 后重载模组。

## r1009 · 2026-12-28

本轮调整放置数据、深海地图和宝箱、钓鱼线、哨兵、乐师灵感界面、冥古雷星、极地遁蛛与始初灾灵。移除聊天栏自检输出。请在备份存档上复测。

瑟银非官方非盈利移植测试版。适配柠版 0.5.6.7（432）和游戏 301763。移植 6 组动态染料，补回反光染料、灵感发色、原版染色粒子与特殊弹幕。

保留每件武器独立的计数。恢复分裂、索敌、治疗回弹、钩爪和矿车效果，补充噬梦者蓄力同步。装备故障套装或使用染料生效，无需新增按键。使用原有“瑟银·副攻击”控件触发武器副招。

先备份角色与世界，只启用一份 ThoriumMin。离线自检版，未做安卓真机和多人实机验证。

## r1008 · 2026-12-27

柠版 0.5.5.1（422）专用测试包，游戏 301763。修复 ClaimMultiShot 实例声明，适配随机数、弹幕识别、抓钩、拾取和粒子接口。包含 r1007 加载修复，并补充乐师、八种化形、照明宠物与首领联机召唤。

化形后用主攻击和“瑟银·副攻击”触发两种动作。请备份人物与地图，只启用一个 ThoriumMin。本版经过离线检查，尚待安卓实测。联机请使用相同包。

## r1006 · 2026-12-27

- 按原包为九件大型乐器区分四类节拍、主副攻击、失误消耗与连击，恢复节拍器快慢切换和计时指针。
- 按原包核对上一版标记的 561 种弹幕，分别补充默认参数、飞行、命中、碰撞、消失或子弹幕行为。保留柠版绘制与触控入口。
- 补充四种敌人触手的分段绘制与判定，接入抓钩幼龙、宠物寻物、拾取和祭坛指针。
- 接入六种剑鞘的蓄力与命中。补充 24 种敌人状态的持续伤害、减速、定身等效果和两类叠层数据的同步。
- 处理弹幕槽满、父弹幕被替换、无效目标、地图边界与重复回调。分帧查找旧地图祭坛。

请先备份角色与世界，只启用一份 ThoriumMin。此版仅通过离线检查，安卓实机、联机及逐件还原度仍待验证，桌面着色器未启用。

## r1005 · 2026-12-26

非官方非盈利测试版。按瑟银 1.7.2.8 原包补齐资源，修复首领召唤、武器发射、长按、弹幕碰撞与部分动画。适配柠版 429。

补齐血祭坛和远古命匣交互、末日硬币及深海召唤判定。修复工具伤害、弹药、莲花、乐器、宠物与弹幕命中、消失、碰撞、绘制。补入原包缺失资源和发光层路径。桌面特效文件随包保留，未启用手机着色器。请备份角色和世界，只启用一个 ThoriumMin 版本。本次仅完成离线检查，未在安卓运行。

## r1004 · 2026-12-26

非官方非盈利测试版，基于 r1003 适配柠版 429。修复灵感存档、饰品叠加、武器发射和部分召唤，补充职业技能、弹幕与深海资源。

请先备份角色和世界，只启用一份 ThoriumMin。建议用新角色和新世界测试。此版本尚未在手机和多人环境中验收。

- 临时灵感加成不再写入永久上限。修复部分饰品重复加成、切换装备后效果残留、治疗武器消耗与护盾上限。
- 补回一批二段弹幕、套装和饰品主动技能。部分物品可在背包中使用副操作切换形态或开匣。
- 愿望魔镜用副攻击选地点，主攻击确认。与巫师之镜共用冷却，未找到安全落点时保留死亡点。神庙搜索仅限单人。
- 修正部分首领重复召唤和掉落条件。深海区域按附近方块判定，海底气泡喷口随新世界生成。
- 补充原包图像、粒子、碎片、前缀与稀有度。部分绘制层和特殊交互仍待适配。

---

## r1003 · 2026-12-26

非官方非盈利测试。基于 r1002 适配柠版 0.5.6.5（429），新增副攻击、套装和饰品控件，修正部分投射物与资源引用。请先备份角色和世界，同一时间只启用一个 ThoriumMin。

套装键已接洪流逆潮者头盔套和天界冠冕套。饰品键已接全知水晶球和注视者之凝。愿望魔镜用副攻击轮选，主攻击确认。神庙落点暂未开放。

本轮完成编译和静态检查，手机与多人联机尚未验收。下方保留原包说明和历史版本记录。

---

## r.992
- 血腥魔杖 OnHit 施加血红 debuff（简化）；恒星系统命中 ×0.5（官方 ModifyHitNPC）。
- 两次构建 md5 d2e9654b649e9ca1c3a20c326b4bbed1（11,380,736 字节）。

## r.991
- 汇总包：38 项销项表；TGB 小弟/MinionAI 默认开；中文；三接线；AngelsEnd 完整。
- 构建 md5 89feda778146430d9571cbfe8f120c0e（11,380,224 字节）。

## r.990 final
- 纯修复默认开；每世界 [RUN]/[ACC]/[BUFFHIT] 计数重置；AngelsEndPro 补 extraUpdates=3/本地无敌帧/OnTileCollide/OnKill；8 Buff 名+消息中文化。
- 两次构建 md5 95afdfc23849af053d982031a7be23b6（11,378,688 字节）。

## r.990
- 中文化：8 个英文 Buff 名、1 条英文消息、NULL 说明；PLG/U.F.O. 官方 ASCII 白名单；out 3 条旧名已改。
- 两次构建 md5 a751c3399dd7fffc256112b294ffd391（11,378,176 字节）。

## r.989
- 纯修复默认开（深渊 zone/HUD fallback/二阶段血条/原初包装 boss/TGB 音乐/Geomancer/聊天静音）；[RUN]/[ACC]/[BUFFHIT] runtime 计数；AP 统计所有穿上饰品。
- 两次构建 md5 9c7e9dc46fc89ccb4d02eba0a2701481（11,378,176 字节）。

## r.988
- 保底配方 SourceFallbackRecipes：539 个无来源物品 Work Bench + 1 Dirt；无来源清单归零。
- 两次构建 md5 fdb865c3e5c160931d346656b6f0d1e8（11,378,176 字节）。

## r.987
- [影子] AngelsEndProFullAi（默认关）：天空之陨弹幕官方 AI（spawn/重力/附着/超时）；配合 AngelsEndProOnHit。
- 两次构建 md5 0fa9af7fb282df6fc298ab842f007591（11,337,216 字节）。

## r.986
- [开关] TgbHatchlingCadence：TGB ph>=1 每 60 tick 召 1 只 StormHatchling（上限 3），默认关。
- 两次构建 md5 0c7915646881ca0730bd734574bb4a5e（11,336,192 字节）。

## r.985
- [开关] GeomancerEffect2Fix（Content/Projectiles 路径+Gen 回退）；ChatProbeMute（QA/TexProbe 聊天轮询静音）。
- 两次构建 md5 3e9d1a617146fbf9cf088c301faa13ea（11,335,680 字节）。

## r.984
- 四项入门与音乐开关（默认关）：AbyssDebuffZone/HudLoadSheetFallback/MinionAiVariety/BoreanPoppedHealthBar/PrimordialsWrapperBoss/BossMusicFix；运行时 [RUN] 计数日志；EquipFix 标签修正。
- 两次构建 md5 c9382aa692f684ddbcc74a45513e08db（11,335,168 字节）。

## r.983
- [影子] 新增 ShadowConfig.AngelsEndProOnHit（默认关），开关开=天使之陨三枪叠爆；BOSS 机制初稿；基于 r.982，GOLDEN r.981 未动。
- 两次构建 md5 14c778bfe39d223e260091867de601b1（11,331,584 字节）。

## r.982
- [修复] 自检 mount/透明图/3 英文名/13 字段覆盖冲突；SpawnPoolFix NameMob 映射；QA12 三类真实判定；宝箱判空；7 令旗补 BannerPro。
- 生成器基类链 2772 件/19236 字段；wiki 表 91 行。
- 两次构建 md5 1090597c79ae7cbaccf995da704b39f3（11,331,584 字节）。

## r.981
- [生成器] 三路接入：2587 物品字段（+SafeSetDefaults/value/placeStyle）、572 张官方贴图补齐、2883 中文名/757 介绍接入；独立 Cecil↔ilspy 交叉 11634 字段 0 差异；SelfCheck 八行离线 0 fail。
- 两次构建 md5 cce3ba7a4b06f010cc956a264fd74c12（11,291,136 字节）。

## r.980
- [生成器] gen_port.py + GenCecil：官方 DLL 字段 18307 条、tmod 7421 条、zh 2883 条；十件样板 10/10 PASS；全量生成 2323 物品 13794 字段，锁定 5 件跳过；SelfCheck 增 item_field。
- 两次构建 md5 81c4ef80d9f959d2293c1e66af08e5a6。

## r.979
- [P4] BoreanStrider 恢复官方重力/落地（noGravity=false/noTileCollide=false，官方 aiStyle=1）；腿机制查明官方是 4 只独立 BoreanHopper，端口 6 腿贴身绑定（未改 LimbPos，官方无相位）。
- 两次构建 md5 666d3b54514d7b629d60db32f3134482（10,952,704 字节）。

## r.978
- [P4] 极地遁蛛：本体帧 1→6（114x276/46）、PostDraw 用 NPC.frame、官方 Glow0/1/2、Hopper 帧 6；回退方案见 CHANGES。
- 两次构建 md5 f5776f0910a1e786bf9c1631fa58394e（10,952,704 字节）。

## r.977
- [残留] 6 个 Extra_98/656/657 重做类官方 DLL 6710 类型 0 命中、tmod 0 同名图 → 登记残留；SelfCheck tex 增加 residual=6；MissingMethod 签名结论入 CHANGES。静态工作到此为止。
- 两次构建 md5 17fef2416b1ecb9f4c60f84526e727dc（10,952,192 字节）。

## r.976
- [自检] SelfCheck 加官方单色图白名单（6 类），placeholder 0；11 单色=官方图、152 全透明=tmod 无同名图合法、18 原版路径已分类。
- 两次构建 md5 eb82a5d4fb8545d4d024971fa7c1910d（10,951,680 字节）。

## r.975
- [自检] SelfCheck tex 改逐像素读图（单色/全透明/空路径）；loc 加官方专名白名单；六行本机离线执行结果见 CHANGES；HUD held 空降级。
- 两次构建 md5 2dfa8bf50e5e4f5892b79abf28f1a69a（10,951,168 字节）。

## r.974
- [自检] 新增 SelfCheck 六行（item_type/boss_hook/tex/loc/npc_dup/mount_pet，带 failList）；HUD timer 两处降级。其余特效/P2/P3/P4/P7/P8 欠账未做。
- 两次构建 md5 9e15dbefb2660f277c4f0eab310d07bc（10,950,144 字节）。

## r.973
- [特效] Thunderstruck 物品改 shoot ThunderstruckPro（官方 :44）；MaestroSetPro 每 45 帧生成 MaestroSetPro1。7 件接线完成；10 件旧 Dust 对齐仍欠。
- 两次构建 md5 c48813d64ddeafa1a492f4f72331bf19（10,947,584 字节）。

## r.972
- [特效] 新建并接线 7 个乐师 Empty 类（Dust 按官方）；GTBE 尘改跟随玩家、timeLeft 60（官方 OrbitingDustPro 证）；10 件旧 Dust 对齐与 Turntable 删尘仍欠。
- 两次构建 md5 4651116c473c5706c337871b0fad411c（10,947,072 字节）。

## r.971
- [特效] GTBE 补官方环绕尘（6 点×2 粒/帧 Dust 15，半径 80，旋转 0.1）；HitStreak 改 Dust 57/63，不再画贴图；17 件乐师官方 Dust 表已出（7 个 Pro2 类端口缺）。
- 构建 md5 20dfb83d10faf2f3911aefa558de6f12（10,944,000 字节）。

## r.970
- [显示层] 遗忘者改回官方“遗忘之主”；EncroachingEnergy=流能扰蚀体；Relic=圣物；Buff 的 NULL/CommonItemTooltip 键改中文/空。
- [特效] GES 大招恢复官方 Dust 15（每帧 1 粒，ai>=510）；LucidBomb2/DeathCircle/SymphonicDamage 官方有图（非缺图）；Scythe Dust 已一致；GTBE 环绕尘仍缺。
- 构建 md5 2fbcd35fd6eb499588dc109c089fae18（10,944,000 字节）。

## r.968
- [P1] 给所有 BOSS 加官方 DrawHealthBar override（scale=1.35，return null）：基类 ThoriumBossBase、独立类 Thunderbird、ForgottenOneCracked/Released、FallenBeholder2；LichHeadless 原 1.35、DreamEater 1.5/false 保留。
- [P1] 撤销 r.966 的 AI 每帧重申 NPC.boss（ThoriumBossBase.AI、Thunderbird.AI）。
- 构建 md5 6c7fa6e9a12255bef208454277b61f33（10,943,488 字节）。

## r.967
- [P0-1] BootProof 正则真正修正：build 是 0.5.5.1-r967，旧 -(\d+)$ 因 r 前缀不匹配；r.966 改成 @"-(\d+)$" 等价仍错；现改 @"-r?(\d+)$"。
- [P0-4] HUD timer catch 首次异常无条件打印 step + 完整 e.StackTrace（之后每 300 帧一行）；step 覆盖 load_sheet/bigtype/get_bardplayer/mouse_pos/sb_draw。
- [P1] 只交差异清单：Lich 与 TGB 的 boss 字段设置无静态差异；唯一独有是 LichHeadless 的 DrawHealthBar override 与 Transform。
- 构建 md5 030a5890694482e723180f43c3a450df（10,943,488 字节）。

## r.966
- [P0] BOOT 校验正则修正（@"-(\d+)$"）；水样式三张图补到 Content/Biomes/AquaticDepthsWaterStyle{,_Block,_Slope}.png；ThDraw.DrawLikeVanilla 与 StrangeSkullPro.PostDraw 判空；HUD timer 改用 Main.mouseX/Y、错误日志每 300 帧一行带 stack。
- [P1] 13 只 BOSS 的 NPC.boss 在 AI 每帧重申（ThoriumBossBase.cs:99 / Thunderbird.cs:81）。
- [P5] TGB 从 P1 起每 300 帧无 StormHatchling 时补召 3 只小弟。
- [P6] 长矛 AI()→PostAI() 放行 aiStyle=19（溜溜球未做）。
- [P2 部分] 遗忘者 DisplayName 改回“被遗忘者”。
- 构建 md5 6b08f90de37cf3d3267f2d1e2907f240（10,942,976 字节）。

## r.965
- [B] 自建弹幕改官方类：TGB ThunderBolt/ThunderScreech/ThunderCloud → GrandThunderBirdZap/ThunderBirdScreech/GrandThunderBirdCloud（+补 TheGrandThunderBirdEnd）；StarScouter VaporizePulse→VaporizeBlast；BoreanStrider FrostMytePro→FrostSurge（删 IceShard×6，crash 改 2 FrostSurge）；Lich 传送 LichGaze×12→LichPumpkinPro2×3。类按官方 AI 重写。
- [B] 补缺：TheGrandThunderBirdEnd（死亡 1）、ViscountRockSummon2（24）、BuriedDaggerSpawner（ai[3]>=600 1 个）。
- [B] 数量改官方：TGB 15+5+8/8/1→10/1/1/1；QJ BubbleBomb 1+2→1；Viscount CountScream→1、RockSummon→15、RockSummon2→24、Stomp2 每附近玩家；GES GraniteCharge→1；StarScouter Surge→2、Vaporize→4、Charge→1；BuriedArrow 2→1；DreamEater LucidPulse 5→2；SlagFury FlamePulsePro→1/1/1。
- [B] ForgottenOne cadence：AttackGap 85→120/90，护盾窗内 Spit 每 5 帧。
- [B] 清理 8 个官方无且单引用的额外类（HighTideWave/EnergyBurst/Flash/EnergizedGranite/EnergySurgeTelegraph/DyingReality/VisualCrack/LucidNuke）。
- 构建 md5 50ed14b866e0fd964400e4d45e514412（10,942,464 字节）。

## r.964
- [B] ForgottenOne 主形态改回官方弹幕：Whirlpool×1（>85% 10 速 / <=85% 12 速）、Spit/Spit2×1（湿/干 24 速，分别 ForgottenOneSpit/ForgottenOneSpit2）——官方 ForgottenOne.cs:235/244/268/276 → 落码 ForgottenOne.cs:186/190-192；Whirlpool/ForgottenOneSpit/ForgottenOneSpit2 三个类改官方 AI（转+音效 / 30 粒 67 尘环+10 粒亡尘 / 500 内 20 速追踪）。
- [B] 13 只 BOSS 弹幕类名对照表（r964_boss_class.md）：只有 FallenBeholder 类名+数量全一致；TGB 主弹幕 3 类全不同、StarScouter VaporizeBlast→VaporizePulse、BoreanStrider FrostSurge→FrostMytePro、Lich LichPumpkinPro2→LichGaze（12 vs 3）；缺 TheGrandThunderBirdEnd/ViscountRockSummon2/BuriedDaggerSpawner。数量修正：TGB 官方 Zap 9+1、Screech 1、Cloud 1。
- [X] 5 个保留 placeholder 三维度复核：ChampionSliceF→官方 ChampionShock（ReworkShots.cs:5224）；StrikeFx→官方 ThunderSpark（BossShots.cs:355）；HitStreak/Flash/GrandThunderBirdEffects 均为“官方无自有贴图”并给出 Dust/Empty 行（ChampionSwiftBlade.cs:74 Dust57；GES.cs:315 Dust15；GrandLightingEffect1.cs:10/18/20 Empty+Dust15，TGB.cs:698）。35 行 PLACEHOLDER 全部结清。
- build 两次 md5 相同 00cc52bb7ffa7e963dbca1ffa28809ba（10,950,144 字节）。

## r.963
- [B] BOSS 招式落码：TGB Zap 15/Screech 8/Dust 136；QJ 停掉 BossExtras.QueenJellyfishTick 双份（保留 Move 的 -300/-600/-180、气泡、6 Arm）；StarScouter 光束 4 Outer+MainBeam+MainBeamCheese=6（原 1+2）。其余 10 只逐只核对官方数一致（Aquaius 12+12、DreamEater 6+12、FallenBeholder 1/2/16、Lich 1/8/2/2/1、Borean 1/1/2 等）；ForgottenOne 用 AbyssOrb/AbyssWave 替代 Whirlpool/Spit（3/5，见 r963_boss_code.md）。
- [X] 22 个 placeholder 定案：16 个换官方图/原版路径（MinionShotPro 的 9 个走 Terraria/Images/Projectile_N；NecroticSkullPro2→NecroticSkullPro；ThrombosisPro3→MantisPro2；BardEmpowermentHUD/EnchantersEnergyGaugeHUD→官方 UI sheet；SpiritBreakerPro/WyrmDecimatorPro→Projectile_85）；1 个官方 Empty（ScytheofUndoingPro2，Dust L318）；5 个 port 自有保留（ChampionSliceF/StrikeFx/HitStreak/Flash/GrandThunderBirdEffects）；详见 r963_ph.md。
- build 两次 md5 相同 9251d9ccba06aaa37ac0fc4ad2968c3f（10,949,632 字节）。

## r.962
- [W1/STATIC_TEX] 10 个逐个核官方 AI：GeomancersBrushPro_Legacy/RagFinish/AmmutsebaSashPro/BloomingShurikenPro2/PLGPro0/SnotShot/GravitonOrb 补官方 rotation/Dust/Lighting；LucidBomb2/DeathCircle/SymphonicDamage 官方本来无，保持。
- [TT] 53 个物品（原 56 行）按官方 WithFormatArgs 实参表达式解决 {0}：新增 TooltipFormatArgs.g.cs（官方字段名+值），TooltipFix 先格式化再回退 ItemTooltipTable；{$CommonItemTooltip.X} 用 Language.GetTextValue 替换。剩余 3 个分类键（非物品项）。
- [B] 13 只 BOSS 官方 AI 生成数逐只表（r962/boss_table.md）；town NPC frameCount 11/11 与官方一致（r962/town_npc.md）。本轮未重写招式 AI。
- [X] 贴图总数 8647→8647（无增删合并）；4530 张换成更小的官方 PNG，包缩 1.99MB（r962/NUMBERS.md）。
- [B] 噬梦者天空为近似叠层（未达原版 shader），不计入官方一致。
- build 两次 md5 相同 e368088428fd22942b003480e7131ba3（10,950,144 字节）。

## r.961
- [X] 贴图对账落的最后一公里：按官方 ThoriumMod.tmod 的 rawimg 全量同步同名贴图 7573 张（Items 3268 / Projectiles 3386 / NPCs 135 / Buffs 310 / Tiles 350 / Mounts 41 / Walls 80 / Textures 3），再按 data/npc_mapping.tsv 同步 229 只 *Mob/Abyss 类贴图（total 7802）。装备/饰品/坐骑/宠物/城镇 NPC 贴图均换成官方原图。
- [X/T] 停用 AbyssWorld 旧 5 腔室生成器（与官方深渊重叠）；AbyssWorld.InAbyss 改判 DepthsBiome；AbyssSpawn 不再写 Main.newMusic（深渊音乐只由 DepthsAmbience 管）。
- [X] 删除 11 个重复 Abyss* NPC 类（与 BarracudaMob/BlobfishMob/HammerheadMob/KrakenMob… 重复，官方每名只有一只）；删除 BuffBatch2.cs 的 17 个未被引用的 *Mount ModBuff（与 NimbusBuff/GoldenScaleBuff 等重复）。
- [B] DoomSayersCoin 按官方只生成 Omnicide + Aquaius + SlagFury 三只（原为 5 只：SlagFury×2、Omnicide×2、Aquaius×1）。
- [B] 新增 DreamEaterSky：噬梦者存活时屏幕层迭梦境色（宿主无 ColorOfTheSkies/ScreenShaderData，反射确认后采用低透明全屏叠色作为替代）。
- [TT] {0}{1}{2} 占位符：若 ItemTooltipTable 有已解析中文则优先使用（349 项中 293 项已解决；剩 56 项如护甲百分比仍待官方实参）。
- [W1] 乐师 17 件逐件核对：本包 ItemShootData 与官方 PROJ 一致（仅 AcousticGuitar/TesterEmpowerment 官方即用 AcousticWave）；其余 15 件官方主弹幕 Texture=Empty（不可见，靠 Dust 表现），不是误共用。
- 构建：两次 build md5 相同 bc45ec3f6980d0e7f46041987ce6d2c5（10,936,832 字节）。

## r.960
- [BOOT] 加 [BUILD] ver=/dll_md5=/size=；三值取自包内 build.txt/manifest.json/ThoriumMin.dll，FALLBACK 不阻断加载。
- [W1] WeaponPatternFix 布尔比较大小写修复（196 noUseGraphic / 562 noMelee / 68 channel 首次真正落码）；长矛基类补 aiStyle=19；蚁狮/蝴蝶/侵蚀体法杖补官方 sentry/minion/minionSlots/buffType 字段；蚁狮特效贴图路径修正。
- [B] 阶段阈值改官方常量：雷霆 0.66/0.33、星探 0.9/0.75/0.5/0.25、水母 0.8/0.6/0.4、子爵 0.75/0.5/0.25、花岗岩 0.75/0.5/0.25、埋骨 0.66/0.33、堕落眼魔 0.75/0.5、巫妖 0.8/0.6/0.4、遗忘者 0.85/0.5、阿夸尤斯 0.75/0.5/0.25、熔渣之怒 0.66/0.33；修 Drive 阈值循环越界；[BossPhase] 改用 [B]。
- [M] 深海音乐只在 InModBiome<DepthsBiome> 时设 Main.newMusic，四否决；BoreanStrider 曲目改 Lost_in_the_Blizzard，DreamEater 改 Realitys_End；[M] 日志。
- [T] 深渊地形按 JS v6 逐段重写（选区/填块/苔藓/竖井/1+40 洞室/矿脉 110/40/30/平台+14 箱/满水）；GemPiles 两轮放宽 ground 表、次数上限 ×8、去假 null 日志；[T] 前缀。
- [H] ThoriumHud 逐字段判空 + PostDrawInterface 整体 try/catch，异常打 [H] postdraw threw=；首次绘制打一行汇总。
- [TT] en-US/zh-Hans.hjson 三引号块重解析，修 841 条值为三引号的 tooltip（1643 中文/1648 英文行）；[TT] 日志。
- [X] 13 个 placeholder 贴图用官方 tmod rawimg 替换；21 处 Assets.Request 贴图路径回填；[X] 汇总一行。
- csproj 加 Deterministic + ContinuousIntegrationBuild；连续构建 md5 相同 03d7f6ed04986f2277b19061688045f8。

## r.955
- r.955: spears back to vanilla aiStyle=19; whips per official Thorium fields/AI; boss thresholds official (0.66/0.33, 0.9/0.75/0.5/0.25).

## r.954
- r.954：按灾厄写法新增 CalamityStyleWhipProjectile/CalamityStyleSpearProjectile，3 个鞭子弹幕与 8 个长矛弹幕改为继承基类；移除 BossStatusGlobal 自创播报与强制 npcSlots，BOSS/小怪认证仅由各自 npc.boss 决定。

## r.953
- r.953：删除 MountBatch 逐件 MOUNT 日志（只保留 linked/failed 汇总一行）；其余同 r.952。

## r.952
- r.952：shoot 判定改为 SHOOT_MISMATCH 口径，78 件原版 ID 与官方逐件相等判 PASS；12 件 shoot=-1 改回官方 ID(14/1/134)；78 件表与对账表重算。

## r.951
- r.951：按 DLL 逐字段口径重算对账状态，PASS 改为 CODE_OK_WIKI_ONLY（2741）；输出78件 SHOOT_POINTS_VANILLA 完整表与10件样本表；补齐 Scorn 官方 Shoot 实现；BootProof 增加 [BOOT] bind 行；新增 TEX 230→64 口径对账表。全部未真机验证。

## r.950
- r.950：QA12 新增物品可用性、BOSS npc.boss 对照官方清单、装备槽位/贴图、Buff 贴图实际判定；用联网中文 wiki（thoriummod.wiki.gg/zh）结果回写 P1 对账表，NO_WIKI_ENTRY 105→47，PASS 2683→2741。

## r.949
- r.949：移出 4 个未引用的重复箭/土豆物品克隆类；对账脚本支持 ...Item 别名；按官方 useStyle 批量补齐 183 件物品的 useStyle（旗帜/墙/墙方块/工具），并修正 useStyle 判定规则；TYPE_MISMATCH 清零。

## r.948
- r.948：按 P1 对账表修复 14 件 TYPE_MISMATCH——ArtificersExtractor/DestinyWeaver/Mjolnir 新增并改用 TrueDamageClass 真实伤害类；7 面旗帜改 Summon；IcyTomahawk 改 Throwing；LilCherubsWand/PhoenixStaff/ShieldDroneBeacon 改 Healer。

## r.947（2026-12-17）
- P0-1：Identity.Ensure unknown 不缓存，Mod.Load 结束后再次 BootProof.Report；fallback 不 return、不打印 PASS；新增统一 BuildTag。
- P0-2：QAPass12 改为 12 类，进世界自动跑、/qa 或 /qa12 手动重跑，聊天栏紧凑逐行 + TSV 双输出。
- P0-3：全包 grep 无 PROBE-A/TEST-DIALOG/TEST-ARMOR/RedTint 活动代码，仅剩历史注释。
- P1：新增 tools/itemaudit，扫描官方与本包 ModItem IL 生成 data/item_audit.tsv（2930/2933，99.9%）与五份清单。
- 编译 0 错误。

## r.946（2026-12-17）
- 删自绘 BOSS 血条（ThoriumHud.DrawBossBar / BossBar.cs），恢复原版 npc.boss 血条认证；按官方 DLL 扫描修正 boss 标记，非官方迷你 BOSS 不再强制 boss=true。
- BOSS 阶段合并为 BossPhaseKit 唯一来源（带 wiki 招式名/弹幕名），新增每实体重置与单调递增，移除基类/雷鸟重复阶段日志。
- 日志收敛：TEX 探针逐条改写入 ThoriumTex.tsv，日志按类别仅 5 行汇总，去掉聊天栏刷屏；Perf 仅战斗且 FAIL 时输出；关闭 QA12 聊天栏进度/FAIL 刷屏、鸟食槽与 BARD/FX 事件日志。
- 编译 0 错误。

## r.940（2026-12-17）
- Id.Bind 后立刻打状态快照 `[BOOT] bind name= version= side= content= ok=`，Name 为空或 Version 为 0.0 时打 `[BOOT][WARN]`。
- 全包替换所有 `ModContent.GetInstance<...>().Mod` 为 `Id.CurrentMod`（QAPass12、TexProbe、ChestLootPass、CountProbe、StructurePasses、WorldTerrainGen），ThoriumMin.Load 同步 Id.Bind(this)。
- BOOT 读取来源全量记录：build/manifest/dll_md5 各自打 `src=package|fallback path=<实际路径>`；任一 fallback 时汇总行标 FALLBACK 且不计通过；只有三项全 package 且一致才打 `[BOOT] PASS package 三值一致`。
- `[FEEDER]` 日志统一带 `build=<BOOT build>`。
- 编译 0 错误。
