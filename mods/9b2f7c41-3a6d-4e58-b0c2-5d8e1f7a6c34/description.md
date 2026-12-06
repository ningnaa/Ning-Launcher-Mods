# Apex Minion AI 2.3.5

**AI only. No new weapons, no new minions, no reskins.** Vanilla sprites, stats, buffs and native attacks are untouched.

## Ground walkers stay grounded

Pygmy, Spider, Pirate, Baby Slime, Vampire Frog, Baby Bird and Flinx walk, jump and leap on the ground again; they no longer float. Targeting/guard and arc attacks are unchanged.

## Ground precision + no damage scamming

Ground walkers now detect the floor within 2 px (no hovering above floors or platforms). Every minion/projectile still using the enemy global immunity timer gets a per-type static timer instead, so Twins lasers, Imp fireballs, Pygmy spears, Spider/Dragon hits etc. no longer make your other weapons miss.

## Two layers

1. **Shared by every combat minion**
   - Auto target acquisition (manual right-click focus still wins).
   - Auto-guard: for 150 ticks after you lose life (and while under 35% HP) minions prioritise enemies chasing or hugging you.
   - Ranged soft-lock: cursor-first focus and gentle homing on minion shots.
2. **Movement replacement only for the summons the community criticises**. Strong native movers keep their own AI.

## Targeted fixes

| Minion | Complaint | Change |
|---|---|---|
| Deadly Sphere | Stuck behind blocks; slow | Phases through tiles, no wall-bounce trap, +20% speed |
| Pygmy | Spears miss even stationary targets | Stays grounded; spears gain soft-lock homing; ~170 px stand-off |
| Spider | Ground AI cannot reach flyers, stuck | Stays grounded; jumps/leaps over terrain, +30% speed |
| Pirate | Ground AI, slow | Stays grounded; jumps/leaps, +28% speed, high hops vs flyers |
| Optic Staff | Slow / occasionally stuck | +15% speed, closer firing position |
| Hornet / Imp | Hover too far, shots miss | Closer positions (150/160 px), homing stingers/fireballs |
| Vampire Frog | Short tongue, static i-frames | Closer (120 px); i-frames are a damage-system issue |
| Raven | Slow, one hit per pass | +15% speed, arc dives |
| Slime / Finch / Flinx | Slow | +25% / +20% / +30% speed |

## Kept native

Sanguine Bat, Blade Staff, Stardust Cell, Desert Tiger, UFO, Forbidden, Barnacle, plus Stardust Dragon / Terraprisma / Stardust Guardian / sentries (untouched).
