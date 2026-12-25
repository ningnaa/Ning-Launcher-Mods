# ShieldSin (C#) 0.7.12-r.1 (2026-12-25)

The menu is an **unlimited storage vault**: drop **helmets, breastplates and leggings** in, and the piece vanishes from your inventory while its stats apply to your character immediately. Collect all three pieces of a set and the game's own set-bonus logic runs — several sets can be active at once.

## How to use

1. Drag the "ShieldSin Menu" touch button onto the screen and tap it to open the vault; drag the title bar to move the panel.
2. Three ways to store:
   - **Tap a row**: the "Storable Armor" list on the right; tap a row to store that piece.
   - **Drag in**: hold a piece of armor in your inventory and drag it onto the panel; it is stored after a short dwell.
   - **Store All**: the bottom button stores every storable piece in your inventory at once.
3. The 9×6 grid on the left is the vault. Use `<` `>` to page through it — **capacity is unlimited**; identical pieces merge into one cell with an ×N badge. Tap a cell to take one piece back.
4. "Set Bonuses" on the right lists sets and progress (head/body/legs). A complete set enables itself; tap a row to toggle it. Gold = active.

## What can be stored

Only three armor categories: helmets (headSlot), breastplates (bodySlot), leggings (legSlot). Accessories, weapons, vanity, dyes, materials, consumables and mounts are never accepted.

## How effects apply

- **Per piece**: defense, life regen, max mana, armor penetration and the piece's damage/crit type bonuses, stacking with count. The "Warehouse Defense" option in the mod config is on by default; turning it off only removes the stored armor's defense, everything else stays. "Only Set Effects" on the same page is off by default; when on, all per-piece stats are skipped and only set effects remain.
- **Sets**: with all three pieces stored, the set is temporarily placed on the armor slots to run the game's own set calculation (including vanilla and modded set hooks), then the matching set state flags are lit and that set's per-frame maintenance runs — Solar dash, Stardust guardian, Solar shield shards, Beetle orbs, Chlorophyte crystal, Nebula stacks all really work, **without occupying your armor slots**.
- **Multiple sets**: every enabled set is computed, so several can be active together; storing a piece repeatedly keeps stacking stats and set pieces.

## Seven Sins

Switch the panel title bar to the "Seven Sins" tab to see the seven seals: Pride, Envy, Wrath, Sloth, Greed, Gluttony and Lust. **Every seal carries both a boon and a price**, and the price scales with your vault — balancing the infinite armor-devouring loop.

- **Dedicated Seven Sins panel**: a new touch button "Seven Sins Panel" shows all seven seals (Chinese/Latin name, sin quote, level, boon, price, mastery); tap a row to toggle a seal, and the two panels are mutually exclusive.
- **Latin names and sin quotes**: Pride Superbia, Envy Invidia, Wrath Ira, Sloth Acedia, Greed Avaritia, Gluttony Gula, Lust Luxuria each have a quote, announced in chat on first awakening and on mastery.
- **Sin value**: each seal holds 0–100, earned by playing to that sin; reaching 100 raises the seal by one level (max Lv.5), with floating text, a chat notice and a sound.
- **How to earn**: Pride = kill enemies; Envy = kill enemies with more max life than you; Wrath = deal or take damage; Sloth = stand still; Greed = pick up items and coins; Gluttony = use healing potions or gain new buffs; Lust = land critical hits.
- **Boons (per level)**: Pride +1.5% damage; Envy +1% crit; Wrath +2% attack speed and +1% move speed (+15% attack speed more while burning); Sloth +1 life regen (+2 defense and +2% reduction while still); Greed +6% drop rate; Gluttony +2% max life; Lust +1% life steal per level (crits steal another 1% at mastery).
- **Prices (per level, scaled by vault burden)**: Pride no dodging (-12% i-frames/level); Envy distracted by the strong (-4% damage and -6% drop rate/level while a stronger enemy is near); Wrath self-immolation each second; Sloth creeping lethargy (slower the longer you stand); Greed scatters 2%/level of your coins on every hit (worse with a full vault); Gluttony -5% food and potion effectiveness (numbed by excess); Lust -2 life regen/level while above 80% life.
- **Vault burden**: every 2 armor pieces stored gives +1% sin gain, and also +1% to all prices (capped at 100 pieces, i.e. +50%) — more armor means faster sin but a heavier price.
- **Crown of Sin**: every 7 total seal levels grants a crown level (max 5): +2 defense and +1% damage each.
- **Lv.5 mastery** (each also adds an extra price):
  - Pride: +15% damage to enemies with a lower health ratio than you
  - Envy: +10% damage to enemies with more max life than you
  - Wrath: after taking damage, 5s Rage: +15% attack speed, +10% move speed, +10% damage taken
  - Sloth: an extra 8% damage reduction while still
  - Greed: coin pickups stack Greed: +2% damage per stack (up to 5, 8s), +8% damage taken while stacked
  - Gluttony: healing potions restore an extra 8% max life
  - Lust: crits steal an extra 1% and charm the enemy with 1.5s Slow
- **Buff icons**: your seals show up as buffs — a persistent "Seven Sins Resonance" summarizing what each seal gives you, and a state "Wrath Flame" showing the burn and its bonus.
- **Seal toggles**: tap a row on the Seven Sins tab to enable/disable that seal (boon and price together); disabled seals stop earning value.
- **Feedback**: level-ups burst matching dust around the player; mastered seals shed matching motes nearby, and a Crown adds golden sparks.
- "Seven Sins" can be toggled in the mod config (on by default); seal levels, progress and toggles are saved with the character.

## Limits

- Mechanics that require exclusive ownership of the armor slots (parts of Spectre's internal state, modded logic that reads the armor slots directly) can only be approximated through public state flags.
- Random modifiers and special passives on armor are not transferred.
- The vault is saved with the character; 0.2.x devour records migrate automatically.

Original creator: 小绿 (visuals and integration). Mobile localization and maintenance by 柠版泰拉启动器.
