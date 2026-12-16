# Changelog

## 0.7.3 — 2026-12-16

**Bigger text, and the bottom toggle is now a full-width bar you can actually hit.**

- **Panel enlarged**: Seven Sins panel 720x540 -> 780x600, base font scale 0.66 -> 0.80 (about 21% larger), so names, Latin names, pips and summaries all grow together.
- **Subpage body larger**: body scale cap 0.9 -> 1.02.
- **Toggle rebuilt**: the old 200px button is now a bar spanning most of the panel, 44px tall, centered and larger text, with the hit box padded another 8px.
- **Toggle shows your own switch**: it previously reflected "global config AND per-seal switch", so with the global option off clicking appeared to do nothing; now it reflects the per-seal switch, and the footer shows a red warning when the global option is off.
- **Vault panel scaled up too**: font factor 1.18 -> 1.26, bag row height 26, set row step 24, sections moved down so nothing overlaps.

## 0.7.2 — 2026-12-16

**Layout rebuild: no more overlapping text, no more flat boxes.**

- **Master list is now two lines per row**: name + Latin name on the first (auto-ellipsized), pips + Lv + boon summary on the second; Latin is placed using the measured name width so they never collide.
- **Subpage header is laid out from measured text height**: quote and level bar are positioned after the real name height, so the quote no longer sits on top of the name. The toggle button grows with its text.
- **Vertical gradient background** with a top highlight and a title divider instead of a flat slab.
- **Rows sit on a shared darker plate** with zebra striping, a left status bar and hover highlight.
- **Scroll masks reuse the same gradient**, so no mismatched color band remains.
- **Vault panel spacing fixed**: set-row line step 16 -> 22, set and bag sections moved down, so set names and bag rows stop overlapping; set rows got a status bar and zebra striping; hint text now measures and draws at the same scale.
- All long strings inside the panels (set names, seal names, quotes, toggle labels) now have width protection.

## 0.7.1 — 2026-12-16

**The Seven Sins subpage body is now scrollable, so nothing is cut off.**

- **Drag the body**: drag up and down inside the text area (with inertia); tap the ▲ / ▼ arrows to page through, and a thin scrollbar shows where you are.
- **No more hard truncation**: each section used to be limited to 2-3 lines; now it lays out as many lines as it needs.
- **Scrolling is confined to the body**: title, back button, toggle and close button are not draggable, so you cannot hit the toggle by accident while scrolling.
- **Footer hint**: when content exceeds one screen, the bottom right shows "drag the text up or down to see everything".

## 0.7.0 — 2026-12-16

**A pass focused on readability, multiplayer sync, and visible numbers.**

- **Vault panel text scaled up by 18%**: title, set rows, bag rows and footer all scale together, bag row height 22 -> 24, tabs widened to 60px.
- **The "Seven Sins" tab now opens the dedicated panel** instead of squeezing seven lines of tiny text into the vault panel.
- **Seven Sins now sync in multiplayer**: levels, progress and per-seal toggles are broadcast and relayed by the server, so teammates see the same numbers.
- **Greed drop rate is now verifiable**: the Greed subpage shows the current drop-rate modifier (+X%), computed through the luck channel including Envy penalties and vault burden scaling.
- **Overflowing subpage text now ends with an ellipsis** instead of being hard-truncated.
- **Movement freeze is split for SP/MP**: single player locks position and velocity; multiplayer only clears inputs so the server never snaps you back.
- **`blockInput` handling restores the previous value** instead of forcing false, so it no longer fights other UIs.
- **English text completed**: zh/en localization keys match one-to-one with no gaps.

## 0.6.9 — 2026-12-16

The Seven Sins panel is now a parent/child menu, so scrolling (and its clipping glitches) is gone and the text is bigger.

- **The parent page is just the seven-row overview.** All seven seals fit on one screen: glyph, name, Latin name, level pips, Lv, a one-line boon summary and a thin progress bar, with a › hint on the right. No scrolling, so no visual bleed.
- **Open a child page for details.** Tapping a row shows that seal's page: sin quote, level and progress, then earning method, boon, price and mastery in four blocks, auto-wrapped to 2–3 lines with type about 30% larger than the overview.
- **The child page has an on/off button.** "Seal: ON / OFF" toggles it, "‹ Back" returns to the overview, and the title bar still drags the whole panel.
- **Panel is smaller**: 720×540 (scaled down on short screens), so it no longer covers the whole screen; combined with the input lock it no longer fights the touch controls.

## 0.6.8 — 2026-12-16

This version fixes "panel open but still misfiring" and "the Seven Sins list won't scroll", plus the same class of issue elsewhere.

- **Input is fully locked while a panel is open.** Besides clearing attack, use-item, jump, movement, hook, quick heal, mount and throw flags every frame, it now clears them again right before movement resolves (mobile joysticks write later than that), takes over the game's own input-block switch, and restores the player's position and velocity at the end of the frame. A finger on the joystick or jump button no longer moves or attacks.
- **The Seven Sins list scrolls now.** Mobile sometimes only reports coordinates on press and release, so scrolling is decided by total displacement: moving more than 7 pixels counts as scrolling, and only a nearly still touch toggles a seal, so a swipe can't switch one off by accident.
- **▲▼ arrows added on the right.** Tap scrolls one row, holding keeps scrolling, and the arrows and scrollbar have their own hit areas.
- **Same fix applied to the vault panel**: it is now clamped inside the screen and recenters every time it opens, so it can't be dragged into a corner where its lower half is unreachable.

## 0.6.7 — 2026-12-16

The Seven Sins panel is now a vertically scrollable list.

- **The panel became a viewport; the seven rows scroll.** Height dropped from 794 to 560 (max 80% of the screen), showing about four rows at a time. Drag up or down to browse all seven seals, with a scrollbar on the right.
- **Drag has inertia and taps stay taps.** Moving more than 7 pixels counts as scrolling and keeps a little momentum on release; a row only toggles if you press and release without dragging, so a swipe can't accidentally switch a seal off.
- **Scrolled content is masked at the edges** so off-screen rows never bleed into the title bar or the bottom hint.
- **The panel reopens at the top, still clamped on screen**, and the title bar still drags the whole panel.

## 0.6.6 — 2026-12-16

This update fixes the Seven Sins panel's unreadable glyphs and the bottom rows running off-screen.

- **Single-layer shadow and wider line spacing.** Body text previously used an 8-direction black outline with only 0.43× line spacing, so Chinese glyphs merged into a blob. It now uses a single shadow with 19px spacing, so every character is legible even at 0.62 scale.
- **Row height and font size now derive from the panel's real inner height**, so all seven rows always stay inside the panel and can't be clipped or become unclickable.
- **The panel recenters when opened and is clamped inside the screen.** Height adapts to the screen (max 86%), and dragging can no longer push it past the screen edges.

## 0.6.5 — 2026-12-16

This update enlarges the Seven Sins panel and makes both panels modal, so opening one can no longer trigger on-screen buttons underneath.

- **The Seven Sins panel is bigger.** It goes from 640×548 to 820×770, and the seal name, earning line, quote, boon and price text all scale up by 35%–45%. On short screens it auto-shrinks proportionally (down to 78%) so it always fits.
- **Mastery text moved to the right of the quote line.** Right-aligned "Mastery: ..." turns gold at max level, freeing up vertical room per row.
- **Opening a panel locks all action input.** Jump, attack/use item, joystick movement, hook, quick heal, throw and mount are suppressed every frame while a panel is open, so a finger landing on an on-screen button does nothing; closing restores control instantly. The vault panel behaves the same way.

## 0.6.4 — 2026-12-16

This update re-assigns every seal's boon to its own channel, so nothing overlaps anymore.

- **Pride owns damage**: +1.5% damage per level stays the only global damage boon.
- **Wrath now owns attack speed**: +2% attack speed and +1% move speed per level (was damage + speed); while burning, +15% attack speed and +10% move speed.
- **Envy owns crit chance**: +1% crit per level; Lust no longer grants crit.
- **Lust now owns lifesteal**: heal 1% of damage dealt per level (capped at 50 per hit); at mastery, crits steal another 1% and apply 1.5s Slow. Its luck bonus is gone, so Greed alone controls drop rate.
- **Envy's drop penalty rescaled**: from -50% to -6% drop rate per level, matching Greed's +6% instead of wiping out all drops.

## 0.6.3 — 2026-12-16

This update turns Greed's boon into a real drop-rate boost and lists the boons separately on the panel.

- **Greed's boon is now +6% drop rate per level.** No more generic luck: it directly raises all drop chances (through the vanilla luck channel), so the more you hoard and pick up coins, the better your farming.
- **Lust's luck lowered to +0.05 per level** so it no longer duplicates Greed's drop boost; Lust keeps +0.5% crit per level.
- **Boons get their own line.** The "Boon" row on both panels shows only the seal's positive bonus, while the earning method moved into the level line (e.g. "Lv.3/5 · Pick up items and coins").

## 0.6.2 — 2026-12-16

This update turns Greed's price into something you actually feel.

- **Greed "Cannot Hold Wealth".** Each hit scatters 2% per level of every coin stack in your inventory (vault-scaled, up to 30%), with a golden "Scattered X gold" popup; you stack Greed by picking coins up and lose them when hit — greed and pain now feed each other.
- **The old armor-penetration price is gone.** No longer a flat stat tax: the fuller your vault, the worse you hold your wealth, directly opposing the armor-hoarding loop.
- **Panel and description updated.** The Price line on the Seven Sins panel and both description files now describe the coin loss.

## 0.6.1 — 2026-12-16

This update turns Pride, Envy, Sloth and Lust's prices into fitting mechanics too.

- **Pride "No Dodging".** -12% invincibility frames after being hit per level (vault-scaled, up to -60%) — too proud to step aside, you just eat the next hit.
- **Envy "Cannot Stand the Strong".** While an enemy with more max life than you is within 1200 pixels, your damage is -4% per level — their presence distracts you.
- **Sloth "Creeping Lethargy".** Each second standing still builds a lethargy stack (up to your level), -1.5% move speed each, vault-scaled; stacks fade as you move.
- **Lust "Comfort Breeds Desire".** Above 80% life your life regen drops by 2 per level — comfortable and distracted, healing crawls.
- All seven prices are now mechanic-based and distinct: no dodging, distracted by the strong, self-immolation, creeping lethargy, stingy gear, numbed by food, comfort-driven desire.

## 0.6.0 — 2026-12-16

This update rebuilds Wrath and Gluttony's prices into fitting mechanics, and turns the sins' boons into real buff icons.

- **Wrath is now "Wrath Flame".** Taking damage ignites the flame for 2 + level seconds; it burns a little life every half second with sparks, worse at higher levels. At mastery it also grants +15% damage and +10% move speed — the fire burns you first. The old "+1% damage taken per level" is gone.
- **Gluttony is now "reduced food and potion effectiveness".** Healing potions and food restore -5% per level (vault-scaled, up to -60%). In exchange, Gluttony's boon became +2% max life per level (+5% more at mastery) — bigger from eating, but numb to food and medicine.
- **Boons are real buff icons now.** Two custom buffs: a persistent "Seven Sins Resonance" (seven-gem ring) and a state "Wrath Flame" (flame); long-press the icon to see exactly what each seal is giving you and the burn per second.
- **All seven prices are distinct.** Pride -2 defense/level, Envy -0.5 luck/level, Wrath self-burn, Sloth -2% move speed/level, Greed -2 armor penetration/level, Gluttony -5% food/potion effectiveness/level, Lust -1 life regen/level.
- **Panel updated.** Both the Seven Sins panel and the vault tab now show the new Boon / Price text, with live numbers.

## 0.5.2 — 2026-12-16

This update splits the overlapping prices so all seven sins own a distinct one.

- **Greed now costs -2 armor penetration per level.** Too stingy to sharpen your gear, so armor breaks worse; each Greed stack costs another -2 (was +1% damage taken, which duplicated Wrath).
- **Gluttony now costs -2% max life per level.** Bloated and frail (was -1% move speed, which duplicated Sloth and fought Wrath's speed bonus); max life is floored at half, never down to 1.
- **All seven prices are now distinct.** Pride -2 defense/level, Envy -0.5 luck/level, Wrath +1% damage taken/level (+10% more during Rage), Sloth -2% move speed/level, Greed -2 armor penetration/level, Gluttony -2% max life/level, Lust -1 life regen/level.

## 0.5.1 — 2026-12-16

This update reworks the Seven Sins' prices so each punishment fits its sin.

- **Envy's price is now -0.5 luck per level.** Resenting others' fortune corrodes your own (was -1 life regen per level).
- **Lust's price is now -1 life regen per level.** Desire drains your vitality (was -1 defense per level), now distinct from Pride's "too proud to guard".
- **Other prices stay, with sin-flavored wording.** Pride -2 defense/level (too proud to guard), Wrath +1% damage taken/level and +10% more during Rage (blind fury), Sloth -2% move speed/level (sloth weighs you down), Greed +1% damage taken/level and +8% more while Greed stacks (distracted by gold), Gluttony -1% move speed/level (full belly, slow feet).
- Magnitudes and vault burden scaling are unchanged (capped at +50% for 100 armor pieces).

## 0.5.0 — 2026-12-16

This update gives the Seven Sins more of a "seven deadly sins" feel and adds a dedicated Seven Sins panel.

- **New standalone Seven Sins panel.** A new touch button "Seven Sins Panel" (with a seven-gem seal icon) opens a dedicated window for the Seven Sins instead of sharing a tab with the vault; it can be dragged by the title bar, closed with X, and rows toggle seals. The two panels are mutually exclusive so they never overlap.
- **Latin names and "sin quotes" for every seal.** Pride Superbia "I stand at the summit; I need no shield.", Envy Invidia "Another's light burns my eyes.", Wrath Ira "Rage burns the one who holds it first.", Sloth Acedia "Lie down. The world can wait.", Greed Avaritia "A little more, and I'll never lose again.", Gluttony Gula "It was never the stomach that stayed empty.", Lust Luxuria "One glance, and I fell willingly."; the quote is also announced in chat on first awakening and on mastery.
- **Panel reorganized as Boon / Price / Mastery.** Each seal row now shows level & progress, its quote, a blue "Boon" beside a red "Price", and the gold "Mastery" effect — fitting the "sweet temptation and its price" theme.
- **Prices reworded with sin flavor.** Pride "too proud to guard", Envy "envy eats you", Sloth "sloth weighs you down", Gluttony "full belly, slow feet", Lust "blinded by desire"; numbers and vault scaling are unchanged from 0.4.1.

## 0.4.1 — 2026-12-16

This update gives every sin a price and balances the Seven Sins against infinite armor devouring.

- **Every seal now has a price.** Pride and Lust lower defense per level, Envy lowers life regen, Sloth and Gluttony lower move speed, and Wrath and Greed increase damage taken — boons were also trimmed slightly, so power is no longer free.
- **Vault burden balances infinite devouring.** Every 2 armor pieces stored still gives +1% sin gain, but now also +1% to all prices (capped at 100 pieces, +50%): more armor means faster levels and a heavier price.
- **Mastery effects carry extra prices.** Rage and Greed stacks add +10% / +8% damage taken, and mastery numbers were toned down (Pride +15%, Envy +10%, Sloth +8% reduction, Greed +2% per stack, Gluttony +8%, Lust 1.5s Slow).
- **Seals can be toggled individually.** Tap a row on the Seven Sins tab to enable/disable that seal (boon and price together; disabled seals stop earning), saved with the character.
- **Panel shows the price line.** Each seal now has a red "Price" line, and the footer shows the current vault link multiplier.

## 0.4.0 — 2026-12-16

This update brings the Seven Deadly Sins into the mod: besides the vault, a set of sin seals now grows alongside the way you play.

- **New "Seven Sins" tab.** The panel title bar now has "Vault / Seven Sins" tabs. The Seven Sins tab shows the seven seals — Pride, Envy, Wrath, Sloth, Greed, Gluttony and Lust — each with a seal badge, level pips, progress bar, earning method and Lv.5 mastery effect.
- **Sin value and levels.** Each seal holds 0–100, earned by playing to that sin: Pride = kill enemies, Envy = kill enemies with more max life than you, Wrath = deal/take damage, Sloth = stand still, Greed = pick up items and coins, Gluttony = use healing potions or gain new buffs, Lust = land critical hits. Reaching 100 raises the seal by one level (max Lv.5); level-ups show floating text, a chat notice and a sound, and mastery states exactly what was unlocked.
- **Lv.5 mastery effects.** Pride: +20% damage to enemies with a lower health ratio than you; Envy: +15% damage to enemies with more max life than you; Wrath: 5s Rage after taking damage (+20% damage, +10% move speed); Sloth: extra defense and damage reduction while still, plus 10% more at mastery; Greed: coin pickups stack Greed (+3% damage per stack, up to 5 stacks for 8s); Gluttony: healing potions restore an extra 10% max life; Lust: crits apply 2s Slow.
- **Vault synergy.** Every 2 armor pieces stored grants +1% sin gain, up to +50% — the more you devour, the faster sin grows.
- **Crown of Sin.** Every 7 total seal levels grants a crown level (max 5): +2 defense and +1% damage each; mastering all seven shows a special notice when entering a world.
- **New "Seven Sins" toggle in the mod config**, on by default; when off, sins neither accumulate nor apply, and the vault and set bonuses work as usual.
- **Visual feedback.** Level-ups burst a ring of matching dust around the player; mastered seals occasionally shed matching motes nearby, and a Crown adds golden sparks.
- Seal levels and progress are saved with the character; old saves start all seven at zero.

## 0.3.8 — 2026-12-13

- **New "Only Set Effects" option in the mod config, off by default.** When on, per-piece defense, life regen, max mana, armor penetration, damage and crit bonuses no longer reach the character; only completed set effects and each set's own passive bonus (+2 defense / +1 regen / +2% damage) remain.
- It is independent of "Warehouse Defense": turn both off to get no defense at all, or enable only this one to test sets without single-piece stats.
- Panel and vault behavior are unchanged; the option applies immediately when toggled.

## 0.3.7 — 2026-12-11

- **"Warehouse Defense" moved from the panel to the mod config.** It now lives under "ShieldSin Settings", is client-side and defaults to on; the panel bottom goes back to Store All plus its hint.
- The option is stored with the mod config, independent of character saves.

## 0.3.6 — 2026-12-11

This update adds a defense toggle and puts the author's avatar inside the pack.

- **New "Warehouse Defense" toggle, on by default.** It sits at the bottom of the panel, above the Store All button. When on, stored armor keeps adding its defense to the character; when off, that defense is ignored entirely. Life regen, max mana, armor penetration, damage/crit bonuses and set effects are unaffected.
- **The toggle is saved with the character.** Turn it off and it stays off after relogging; old saves without the entry default to on.
- **Author avatar added.** The image lives at `authors/xiaolv.png`, so the credits row on the mod page shows the real avatar instead of the first letter of the name.

## 0.3.5 — 2026-12-11

- **Fixed the Spectre healing set not working.** The game does not expose `setSpectre` / `spectreHeal` / `spectreDamage`, so state flags cannot drive it. Magic hits now heal 20% of actual damage dealt (same ratio as the vanilla hood) and show green combat text.
- **Hood and mask are handled separately.** Storing the Spectre Hood enables healing; storing only the Spectre Mask does not; if both are stored, the hood wins.
- Probe now reports `SpectreHeal 0/1` so you can confirm the set is detected.

## 0.3.4 — 2026-12-11

- Vortex stealth now toggles on key press, with stealth value and mana fallbacks.
- Set toggles are restored from the save instead of all defaulting to on; old saves enable everything.
- Probe reads real projectile counts instead of estimates.
- Stardust guardian damage/removal now edits the projectile itself rather than a copy.
- Temporary Solar/guardian/Chlorophyte state resets when entering a world.

## 0.3.3 — 2026-12-11

- Solar shield shards orbit evenly using `miscCounter`, radius 26 px, with catch-up velocity.
- One shield recharges every 240 frames; counters reset when the set is turned off.

## 0.3.2 — 2026-12-11

- Stardust guardian no longer spawns every frame and buffs no longer stack into a row; it now scans existing guardians with a cooldown.
- Added missing set buff icons for Solar, Beetle, Nebula and Stardust.
- Panel shrunk to 620×452 with mouse/touch input blocked over it, so clicks no longer hit game buttons.

## 0.3.1 — 2026-12-11

- Set bonuses now call the game's own `ApplySetBonus_Stardust` / `ApplySetBonus_Solar` / `ApplySetBonus_Beetle*`.
- Stardust guardian gets its minion buff, follow speed and summon-damage-based attack.

## 0.3.0 — 2026-12-11

- Menu rebuilt as a 9×6 paged, unlimited-capacity vault.
- Store by tapping a row, dragging armor in, or storing everything at once; tap a cell to take an item back, duplicates merge as ×N.
- Multiple sets can be active at once; old devour records migrate automatically.

## 0.2.x — 2026-12-11

- Sets are grouped by name prefix instead of a fixed list.
- Virtual equipping triggers set bonuses without occupying armor slots; multiple sets coexist.
- Centered menu, touch hit-testing and set state flags.
