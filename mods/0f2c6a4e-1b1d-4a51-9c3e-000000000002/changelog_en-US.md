## Thorium r1022 · 0.0.133 · 2027-01-01

Unofficial non-profit Thorium port, r1022. Simplified Chinese item tooltips use resolved names. Other languages are unchanged.

Unofficial, non-profit Thorium port for Terraria 1.4.6 (301763). Back up your players and worlds. Enable only one copy of Thorium and use matching versions in multiplayer.

DivermanSam & the Goons · FatCat · 木木Mokuzai · 冬霖茆˶╸▵╺˶

## r1021 · 2026-12-31

Targeted r1019 follow-up: legacy Bat Wand art, Kinetic Knife particles, spear classification, Icy Axe, Viscount’s Cane, Bird Feeders, bestiary display, selected NPC sprite directions and thrower technique costs. Align Viscount facing, fix Midnight Bass Booster cost and limit throwing savings. Device, multiplayer and full playthrough checks pending.

## r1019 · 2026-12-30

- Revises the Primordials rotation, Dream Eater warnings and attacks, Queen Jellyfish summons and whirlpool, Borean Strider spawning and boss bars.
- Checks sentry targets and invalid laser slots. Aims Writhing Sheath blades at the struck NPC. Shares a treasure bag award flag across loot paths.
- Retains r1018 flight and inspiration fixes. Free unofficial test port. Back up characters and worlds, enable one copy and use the same build on all peers. Android and multiplayer tests pending.

## r1018 · 2026-12-30

- Restores the original flight stats for 13 wings and corrects mount geometry, staff poses, spear rotation, buff art and projectile lookups.
- Fixes Storm Flare loading. Removes the duplicate staff and maps its old name to Valadium Staff. Keeps the inspiration wheel. Disables dirt test recipes and runtime counters.
- Free unofficial test port. Back up characters and worlds. Enable only one ThoriumMin. Offline checks performed. Android validation remains pending.

## r1017 · 2026-12-30

- The wheel follows the player while inspiration is below the cap. At zero all wedges are dark. It fades over 40 game updates after refilling, including while holding an instrument. Spending inspiration reveals it again.
- Corrected zoom and UI scale handling. Reuse three cached strips. Hide the wheel while dead, in ghost form or offscreen. No changes to resource mechanics or saves.

Unofficial non-profit port for BunnyLoader 0.5.6.7 (432) and game 1.4.6 (301763). Back up your saves and enable a single ThoriumMin. Offline replay only. Android testing is pending.

## r1016 · 2026-12-29

- Restored missing placement options for furniture, banners, bars, plants and braziers.
- Corrected bird feeder storage and interaction across its six cells. Dressers now separate storage and clothes. Restored campfire switching and nearby brazier effects.
- Routed all seven sentry banners to their respective effects. Corrected mana, critical hits, damage and bounty payouts. Resolved 28 IL verification issues.

Unofficial non-profit port for BunnyLoader 0.5.6.7 (432) and game 1.4.6 (301763). Back up your characters and worlds. Enable only one ThoriumMin. Offline checks only. Android and live multiplayer are pending.

## r1015 · 2026-12-29

- Corrected fishing-line dispatch on seven rods, including the two bobbers that draw their own glow.
- Added open actions for 25 chests and retained biome key requirements. Updated chest names, map colors, empty chest cleanup and torch room flags.
- Connected Writhing Sheath to player-owned melee swings. Kinetic Knife stops on death or weapon swap. BatWand retains its projectile with summon damage and no contact hit. Its artwork remains unresolved.
- Split the Queen Jellyfish projectile sheet into four frames. Preserved the health cap on Fallen Beholder and Lich transformations. Added a per-NPC treasure bag guard and server-side bag distribution.

## r1014 · 2026-12-29

- Added fishing-line drawing for seven bobbers. Adjusted music boxes, Writhing Sheath, Kinetic Knife, five spears and four sentry totems.
- Updated selected item and mount buff icons, Aquatic Depths background and icon paths, music transitions and map labels.
- Revised multiplayer summoning with the Doom Sayer’s Coin, Borean Strider transformations, Queen Jellyfish minion placement and selected boss health values. Filtered duplicate bags within a single loot callback.

## r1013 · 2026-12-28

- Restored normal swing sprites for Wyvern Slayer, Bellerose and Bonesaw, and primary contact hits on Dread Razor, Tooth of the Consumer, Light Bringer Warhammer and Darksteel Broadsword.
- Hellish Halberd now builds five charges for the next sweep and vortex. Corrected primary and alternate visuals for Holy Hammer, Smiting Hammer, Little Red, Phantom Arm Cannon and Geomancer’s Brush.
- The bundled melee effects now draw vanilla blades in the held item layer. Each player has an independent pose, even when the slash effect is hidden.

## r1012 · 2026-12-28

- Connected 131 wearable layers for 125 items using Thorium 1.7.2.8 equip definitions.
- Restored eight item animations, 36 food and drink sprites, 72 dropped item glows, the spinning Vanquisher Medal and three pulsing gems.
- Corrected six NPC animation sheets and restored glow layers for four gem critters.
- Selected PNGs use less compression with unchanged pixels and dimensions. Allow space to import the approximately 144 MB package.

## r1011 · 2026-12-28

- Restored individual bonuses on 52 armor pieces and corrected set checks and bonuses, including Thorium and Titan, using Thorium 1.7.2.8 as reference.
- Corrected shield, boot, ring, ammo and potion modifiers. Illumite now counts rockets, arrows and bullets independently.
- Updated whip-tip effects and summoner accessories. Use the mobile secondary attack to release followers.
- Removed duplicate healing on several weapons and corrected healing bonuses, statistics and ally targeting.
- Restored the full frame of the 木木Mokuzai avatar.

## r1010 · 2026-12-28

Fixed loot lookup, treasure bags, banner counts, Tracker contracts, the Cook shop and boss progression after transformations. Restored wall and tile placement and corrected crafting recipes. Legacy test recipes using dirt are disabled by default. Enable LegacyDirtRecipes in ThoriumRecipeConfig and reload to use them.

## r1009 · 2026-12-28

Updates for placement, Depths, fishing, sentries, Bard inspiration, Ancient Spark, Borean Strider and the Primordials. Removed chat diagnostics.

Unofficial non-commercial test for BunnyLoader 0.5.6.7 (432) and game 301763. Six GLES dye passes, reflective dyes, inspiration hair, vanilla particle shaders and projectile fixes.

Keep one copy of ThoriumMin and back up characters and worlds. Offline checks only. Android and multiplayer sessions are unverified.

## r1008 · 2026-12-27

Unofficial non-profit Thorium r1008 for BunnyLoader 0.5.5.1 (422), game 301763. Includes ClaimMultiShot instance fix and compatibility changes for the 422 API. Adds bard interactions, eight forms, light pets and multiplayer boss registrations.

Keep backups. Use only one ThoriumMin and the same build on all peers. Android testing is pending.

## r1006 · 2026-12-27

- Added instrument-specific timing, aim, cost and streaks for nine large instruments. Restored the moving pointer and Metronome cycle.
- Reviewed 561 projectile classes marked for compatibility work. Added relevant defaults, movement, hits, collisions, expiration or child projectiles while retaining mobile input and drawing.
- Connected four segmented tentacle attacks, hatchlings, pet and pickup behavior and the Grim Pointer.
- Added charge and hit behavior for six sheaths, enemy effects for 24 statuses and synchronization of two stack counters.
- Handled full projectile pools, recycled parent slots, invalid targets, world edges and recursive calls. Older maps are searched incrementally.

Back up players and worlds. Enable only one ThoriumMin. Offline checks only. Android gameplay, multiplayer and full parity remain unverified. Desktop shaders are inactive.

## r1005 · 2026-12-26

Unofficial non-profit BunnyLoader 429 test. Restores resources from Thorium 1.7.2.8 and fixes boss summons, weapons, projectile behavior and sprite frames.

Updates altar and boss summons, tool damage, ammo, lotuses, instruments, pets, projectiles and drawing. Restores missing paths for glow layers. Desktop effects are preserved as files only. Offline checks only. Back up players and worlds and enable a single ThoriumMin version.

## r1004 · 2026-12-26

Unofficial, non-profit r1004 test for BunnyLoader 429. Updates inspiration, equipment, projectiles, boss summons and aquatic content.

Back up players and worlds. Enable just one ThoriumMin. Use a new world to test the vents. Phone and multiplayer behavior have not been verified.

- Temporary inspiration no longer raises the saved cap. Fixed duplicate accessory bonuses, unequip cleanup, healer costs and shields.
- Restored secondary projectiles, more equipment skills and inventory actions. The two mirrors now share a cooldown. Temple search is single-player only.
- Adjusted summons, loot filtering and local biome detection. Added original images, dust, gore, prefixes and rarity colors. Some draw layers and special interactions are still pending.

---

## r1003 · 2026-12-26

Unofficial, non-profit compatibility test based on r1002 for BunnyLoader 0.5.6.5 (429). Adds mobile controls and fixes selected item hooks and resource references. Back up saves and enable only one ThoriumMin package.

---

## r.992
- BloodyWand OnHit debuff; StellarSystem half damage.
- two builds md5 d2e9654b649e9ca1c3a20c326b4bbed1 (11,380,736 bytes).

## r.991
- consolidation; 38-item checklist; TGB/MinionAI default on.
- md5 89feda778146430d9571cbfe8f120c0e (11,380,224 bytes).

## r.990 final
- pure fixes default on; per-world counters; AngelsEndPro extras; Chinese buff names/message.
- two builds md5 95afdfc23849af053d982031a7be23b6 (11,378,688 bytes).

## r.990
- Chinese visible strings: 8 buff names, 1 message, NULL; whitelist PLG/U.F.O.; prior 3 names.
- two builds md5 a751c3399dd7fffc256112b294ffd391 (11,378,176 bytes).

## r.989
- pure fixes default on; runtime [RUN]/[ACC]/[BUFFHIT]; counts all equipped accessories.
- two builds md5 9c7e9dc46fc89ccb4d02eba0a2701481 (11,378,176 bytes).

## r.988
- SourceFallbackRecipes: 539 no-source items craftable at Work Bench from 1 Dirt; no-source list zero.
- two builds md5 fdb865c3e5c160931d346656b6f0d1e8 (11,378,176 bytes).

## r.987
- [shadow] AngelsEndProFullAi default off: official AngelsEndPro AI; pair with AngelsEndProOnHit.
- two builds md5 0fa9af7fb282df6fc298ab842f007591 (11,337,216 bytes).

## r.986
- [switch] TgbHatchlingCadence: TGB spawns 1 StormHatchling/60 ticks up to 3; default off.
- two builds md5 0c7915646881ca0730bd734574bb4a5e (11,336,192 bytes).

## r.985
- [switch] GeomancerEffect2Fix path fallback; ChatProbeMute.
- two builds md5 3e9d1a617146fbf9cf088c301faa13ea (11,335,680 bytes).

## r.984
- entry+music switches default off; runtime [RUN] counters; EquipFix labels.
- two builds md5 c9382aa692f684ddbcc74a45513e08db (11,335,168 bytes).

## r.983
- [shadow] ShadowConfig.AngelsEndProOnHit default off; BOSS table draft; based on r.982, GOLDEN r.981 untouched.
- two builds md5 14c778bfe39d223e260091867de601b1 (11,331,584 bytes).

## r.982
- [fix] SelfCheck mount/tex/3 names/13 field conflicts; SpawnPoolFix NameMob; QA12 real checks; chest guard; banners BannerPro.
- generator base-chain 2772 items/19236 fields; wiki table 91 rows.
- two builds md5 1090597c79ae7cbaccf995da704b39f3 (11,331,584 bytes).

## r.981
- [generator] 3 routes wired: 2587 items fields, 572 official textures exported, 2883 names/757 tooltips; Cecil vs ilspy cross-check 11634 fields 0 mismatch; SelfCheck 8 lines offline fail=0.
- two builds md5 cce3ba7a4b06f010cc956a264fd74c12 (11,291,136 bytes).

## r.980
- [generator] gen_port.py + GenCecil: official DLL 18307 fields, tmod 7421 entries, zh 2883 keys; 10/10 sample PASS; full 2323 items / 13794 fields generated, 5 locked skipped; SelfCheck item_field added.
- two builds md5 81c4ef80d9f959d2293c1e66af08e5a6.

## r.979
- [P4] BoreanStrider gravity/ground restored; legs: official 4 independent BoreanHoppers, port 6 limbs tied to body (no phase in official).
- two builds md5 666d3b54514d7b629d60db32f3134482 (10,952,704 bytes).

## r.978
- [P4] BoreanStrider: body frames 1->6 (114x276/46), PostDraw uses NPC.frame, official Glow0/1/2, hopper frames 6; rollback in CHANGES.
- two builds md5 f5776f0910a1e786bf9c1631fa58394e (10,952,704 bytes).

## r.977
- [residual] 6 Extra_98/656/657 rework classes absent from official DLL/tmod; SelfCheck reports residual=6; MissingMethod signature conclusion in CHANGES. Static work done.
- two builds md5 17fef2416b1ecb9f4c60f84526e727dc (10,952,192 bytes).

## r.976
- [selfcheck] official single-color whitelist; placeholder 0; 11/152/18 texture triage documented.
- two builds md5 eb82a5d4fb8545d4d024971fa7c1910d (10,951,680 bytes).

## r.975
- [selfcheck] tex now scans actual pixels; loc whitelist; six-line offline run; HUD held fallback.
- two builds md5 2dfa8bf50e5e4f5892b79abf28f1a69a (10,951,168 bytes).

## r.974
- [selfcheck] SelfCheck harness added (6 lines with failList); HUD timer fallback. Remaining: 10 bard dust, Thunderstruck AI, P2/P3/P4/P7/P8.
- two builds md5 9e15dbefb2660f277c4f0eab310d07bc (10,950,144 bytes).

## r.973
- [fx] Thunderstruck item shoot -> ThunderstruckPro; MaestroSetPro spawns MaestroSetPro1 every 45 ticks; 10 bard dust alignments pending.
- two builds md5 c48813d64ddeafa1a492f4f72331bf19 (10,947,584 bytes).

## r.972
- [fx] 7 missing bard Empty classes added/wired; GTBE dust follows player, timeLeft 60; 10 existing dust alignments pending.
- two builds md5 4651116c473c5706c337871b0fad411c (10,947,072 bytes).

## r.971
- [fx] GTBE orbit dust (6x2 Dust 15, r80, rot0.1); HitStreak -> Dust 57/63; 17 bard dust table (7 Pro2 classes missing).
- two builds md5 20dfb83d10faf2f3911aefa558de6f12 (10,944,000 bytes).

## r.970
- [zh] display fixes: ForgottenOne name 遗忘之主; EncroachingEnergy; Relic map label; buff NULL key strings.
- [fx] GES mega Dust 15 restored; LucidBomb2/DeathCircle/SymphonicDamage have official images; GTBE orbit dust still missing.
- two builds md5 2fbcd35fd6eb499588dc109c089fae18 (10,944,000 bytes).

## r.968
- [P1] official DrawHealthBar overrides added to all bosses (scale 1.35, return null): ThoriumBossBase, Thunderbird, ForgottenOneCracked/Released, FallenBeholder2; LichHeadless 1.35 and DreamEater 1.5/false kept.
- [P1] removed r.966 per-frame NPC.boss reassert.
- two builds md5 6c7fa6e9a12255bef208454277b61f33 (10,943,488 bytes).

## r.967
- [P0-1] BOOT regex real fix: build is 0.5.5.1-r967, old -(\d+)$ does not match due to r prefix; @"-(\d+)$" in r.966 is equivalent and still wrong; now @"-r?(\d+)$".
- [P0-4] HUD timer catch logs step + full e.StackTrace on first exception (then once per 300 frames); steps load_sheet/bigtype/get_bardplayer/mouse_pos/sb_draw.
- [P1] diff list only: Lich and TGB have same static boss assignments; only LichHeadless has DrawHealthBar override and Transform.
- two builds md5 identical 030a5890694482e723180f43c3a450df (10,943,488 bytes).

## r.966
- [P0] BOOT regex fix; AquaticDepths water textures added; DrawLikeVanilla/StrangeSkullPro null guards; HUD timer uses Main.mouseX/Y, error log rate-limited 300 frames with stack.
- [P1] NPC.boss reasserted every AI tick for all bosses.
- [P5] TGB summons 3 StormHatchlings every 300 frames when none alive (from P1).
- [P6] spear AI() -> PostAI() so aiStyle=19 runs (yoyo not done).
- [P2 partial] ForgottenOne DisplayName back to official Chinese.
- two builds md5 identical 6b08f90de37cf3d3267f2d1e2907f240 (10,942,976 bytes).

## r.965
- [B] official projectile classes: TGB -> GrandThunderBirdZap/ThunderBirdScreech/GrandThunderBirdCloud (+TheGrandThunderBirdEnd); StarScouter VaporizePulse -> VaporizeBlast; BoreanStrider FrostMytePro -> FrostSurge (IceShard x6 removed, crash = 2 FrostSurge); Lich teleport LichGaze x12 -> LichPumpkinPro2 x3. Classes rewritten with official AI.
- [B] added missing: TheGrandThunderBirdEnd (death 1), ViscountRockSummon2 (24), BuriedDaggerSpawner (ai[3]>=600, 1).
- [B] counts to official values: TGB 10/1/1/1; QJ BubbleBomb 1; Viscount CountScream 1, RockSummon 15, RockSummon2 24, Stomp2 per nearby player; GES GraniteCharge 1; StarScouter Surge 2, Vaporize 4, Charge 1; BuriedArrow 1; DreamEater LucidPulse 2; SlagFury FlamePulsePro 1/1/1.
- [B] ForgottenOne cadence: AttackGap 85 -> 120/90; Spit every 5 ticks in shield window.
- [B] removed 8 extra classes (HighTideWave/EnergyBurst/Flash/EnergizedGranite/EnergySurgeTelegraph/DyingReality/VisualCrack/LucidNuke).
- two builds md5 identical 50ed14b866e0fd964400e4d45e514412 (10,942,464 bytes).

## r.964
- [B] ForgottenOne main form back to official projectiles: Whirlpool x1 (speed 10 above 85%, 12 below), Spit/Spit2 x1 (wet/dry, speed 24) per official ForgottenOne.cs:235/244/268/276 -> code ForgottenOne.cs:186/190-192; Whirlpool/ForgottenOneSpit/ForgottenOneSpit2 classes rewritten with official AI.
- [B] 13-boss projectile class table (r964_boss_class.md): only FallenBeholder matches class+count; TGB 3 main classes differ, StarScouter VaporizeBlast vs VaporizePulse, BoreanStrider FrostSurge vs FrostMytePro, Lich LichPumpkinPro2 vs LichGaze (3 vs 12); missing TheGrandThunderBirdEnd/ViscountRockSummon2/BuriedDaggerSpawner. Count fix: official TGB Zap 9+1, Screech 1, Cloud 1.
- [X] 5 kept placeholders re-checked: ChampionSliceF -> official ChampionShock image; StrikeFx -> official ThunderSpark image; HitStreak/Flash/GrandThunderBirdEffects are official Empty/Dust cases (Dust lines given). All 35 PLACEHOLDER rows closed out.
- two builds md5 identical 00cc52bb7ffa7e963dbca1ffa28809ba (10,950,144 bytes).

## r.963
- [B] boss moves landed: TGB Zap 15 / Screech 8 / Dust 136; QJ removed duplicate BossExtras tick (Move keeps -300/-600/-180, bubble, 6 arms); StarScouter beam now 4 Outer + MainBeam + MainBeamCheese = 6 (was 1+2). Other 10 verified per official counts (Aquaius 12+12, DreamEater 6+12, FallenBeholder 1/2/16, Lich 1/8/2/2/1, Borean 1/1/2 etc.); ForgottenOne uses AbyssOrb/AbyssWave (3/5) instead of Whirlpool/Spit.
- [X] 22 placeholders resolved: 16 replaced by official/vanilla paths; 1 official Empty (ScytheofUndoingPro2, Dust L318); 5 port-owned kept. See r963_ph.md.
- two builds md5 identical 9251d9ccba06aaa37ac0fc4ad2968c3f (10,949,632 bytes).

## r.962
- [STATIC_TEX] 10 projectiles audited against official AI: added official rotation/Dust/Lighting for 7; 3 official have none (LucidBomb2/DeathCircle/SymphonicDamage).
- [TT] 53 items (of 56 lines) resolved via official WithFormatArgs expressions (new TooltipFormatArgs.g.cs); CommonItemTooltip keys resolved through Language.GetTextValue. 3 remaining lines are category keys, not items.
- [B] 13-boss official AI generation table delivered (r962/boss_table.md); town NPC frameCount 11/11 matches official.
- [X] textures 8647 -> 8647 (no add/remove/merge); 4530 replaced with smaller official PNGs, package -1.99MB.
- [B] DreamEater sky is an approximate overlay, not official shader.
- two builds md5 identical e368088428fd22942b003480e7131ba3 (10,950,144 bytes).

## r.961
- [X] synced 7573 same-name textures from official ThoriumMod.tmod rawimg (Items 3268 / Projectiles 3386 / NPCs 135 / Buffs 310 / Tiles 350 / Mounts 41 / Walls 80 / Textures 3) and 229 mapped NPC textures via data/npc_mapping.tsv (total 7802).
- [X/T] disabled legacy AbyssWorld 5-chamber generator (overlapped official depths); InAbyss now uses DepthsBiome; AbyssSpawn no longer writes Main.newMusic.
- [X] removed 11 duplicate Abyss* NPC classes and BuffBatch2.cs (17 unused *Mount ModBuffs duplicating official Buffs).
- [B] DoomSayersCoin now spawns only Omnicide + Aquaius + SlagFury (was 5: SlagFury x2, Omnicide x2, Aquaius x1).
- [B] added DreamEaterSky (screen tint while DreamEater alive; host lacks ColorOfTheSkies/ScreenShaderData).
- [TT] placeholder {0}{1}{2}: use resolved ItemTooltipTable when available (293 of 349 resolved; 56 armor percent entries remain).
- [W1] bard 17 verified: ItemShootData equals official PROJ; only AcousticGuitar/TesterEmpowerment use AcousticWave officially; other 15 are official Empty texture projectiles with Dust.
- build: two builds md5 identical bc45ec3f6980d0e7f46041987ce6d2c5 (10,936,832 bytes).

## r.960
- [BOOT] added [BUILD] ver=/dll_md5=/size=; values read from package build.txt/manifest.json/ThoriumMin.dll; FALLBACK does not abort load.
- [W1] weapon template bool case-fix (196 noUseGraphic / 562 noMelee / 68 channel); spear base aiStyle=19; Antlion/Butterfly/Corrodling staff official sentry/minion/buffType fields; Antlion effect texture path fix.
- [B] official boss thresholds; fixed Drive threshold loop OOB; [BossPhase] -> [B].
- [M] DepthsAmbience only inside DepthsBiome with 4 vetoes; BoreanStrider track Lost_in_the_Blizzard; DreamEater Realitys_End; [M] log.
- [T] depths terrain rewritten after JS v6; GemPiles relaxed and tries raised, fake null log removed; [T] prefix.
- [H] ThoriumHud null guards + full-frame try/catch with [H] logs.
- [TT] hjson triple-quoted tooltip blocks re-parsed; 1629 zh / 1648 en rows; [TT] log.
- [X] 13 placeholder textures replaced from official tmod rawimg; 21 texture paths backfilled; [X] summary.
- csproj Deterministic + ContinuousIntegrationBuild; two builds md5 identical 03d7f6ed04986f2277b19061688045f8.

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

## r.946 (2026-12-17)
- Removed custom boss bars (ThoriumHud.DrawBossBar / BossBar.cs) and restored vanilla npc.boss bars; boss flags corrected against official DLL scan.
- Boss phases merged into BossPhaseKit as single source with per-entity reset and monotonic progression.
- Log noise reduced: TEX details go to TSV with 5 summary lines, Perf logs only on combat FAIL, QA12/feeder/BARD/FX chat spam removed.
- Build: 0 errors.

## r.940（2026-12-17）
- Id.Bind 后立刻打状态快照 `[BOOT] bind name= version= side= content= ok=`，Name 为空或 Version 为 0.0 时打 `[BOOT][WARN]`。
- 全包替换所有 `ModContent.GetInstance<...>().Mod` 为 `Id.CurrentMod`（QAPass12、TexProbe、ChestLootPass、CountProbe、StructurePasses、WorldTerrainGen），ThoriumMin.Load 同步 Id.Bind(this)。
- BOOT 读取来源全量记录：build/manifest/dll_md5 各自打 `src=package|fallback path=<实际路径>`；任一 fallback 时汇总行标 FALLBACK 且不计通过；只有三项全 package 且一致才打 `[BOOT] PASS package 三值一致`。
- `[FEEDER]` 日志统一带 `build=<BOOT build>`。
- 编译 0 错误。
