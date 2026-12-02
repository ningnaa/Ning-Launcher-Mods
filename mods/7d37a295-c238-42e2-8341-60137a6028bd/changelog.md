## 巨镰 0.4.0（2026-12-03）

联机时同步连段、刃色和暴击结果。震屏、命中镜头和挥砍减速只作用于出招者，队友仍可看到刀光和粒子。

适用运行库 301720 至 301763。小绿负责视觉与联调，真负责移植与程序。原许可署名 DSH，保留所有权利。《死亡细胞》衍生素材仅限个人、非商业模组用途。

# Changelog

## 0.4.0

- Multiplayer support, single-player feel unchanged:
  - Combo is decided once on the user's own client and synced through projectile ai, so everyone sees the same blade colour and crits
  - Screen punch and hit zoom only follow your own swings; teammates' hits no longer shake your camera
  - Swing slowdown only applies to the local player, never to other players' movement
  - Facing flips only change the local player; remote facing follows synced data
  - Arc, particles and hit-stop remain visible to everyone

## 0.3.9

- Swing slowing now caps horizontal speed (1.5 px/tick, normal walk is about 2.4-3) instead of decaying it every frame, so you can still walk
- Only applies while the Scythe itself is held; other weapons are unaffected

## 0.3.8

- Swings no longer root the player; movement is slowed instead (horizontal velocity decays to about 61% per tick, so you can still walk, just sluggishly)
- Movement inputs are no longer suppressed; grappling and mounts remain untouched

## 0.3.7

- Removed the 18-degree downward tilt; the swing is horizontal again
- Hit zoom: the camera dollies in on impact, +3.5% normally and +6.5% on crits, held for 3 frames then decaying by 0.72 each frame
- Zoom works together with the screen punch: punch for the shake, zoom for the closeness

## 0.3.6

- The swing is tilted 18 degrees, cutting from high to low instead of straight across (hit line unchanged; drawing angle only)
- Speed curve is now three-stage: 0-8% short wind-up -> 8-55% fast section (~3x speed) -> 55-100% hard deceleration
- Two afterimage layers behind the arc (30% / 14% alpha, 0.9 frame apart) so fast swings no longer look thin
- Tilt, curve and trail values are constants at the top and can be disabled individually

## 0.3.5

- Swing back to 42 ticks (0.7 s), the 0.1.6 pacing
- The arc runs only two thirds of that (about 28 ticks, 0.47 s) and then disappears, while the weapon keeps animating for the full swing
- The arc's ease-out and fades are compressed into that shorter window, so it reads cleaner
- Impact feedback, rooted swings, facing lock and frame cross-fading unchanged


## 0.3.3

- Arc easing pushed further: SweepEase 2.6, SweepEnd 0.74; the sweep finishes within 74% of the swing

## 0.3.1

- The character faces the swing direction for the whole swing instead of being pulled toward the cursor

## 0.3.0

- Rooted swings: horizontal movement locked, jumping and falling still work
- Attack direction locked to facing; hold left or right and it swings that way

## 0.2.9

- Arc eases out (fast start, slow finish), reading as a proper whip
- Extra mid-sweep sparks fill the wider gaps of the faster opening

## 0.2.8

- Arc back to six original frames with runtime cross-fading between neighbours; smoother, no over-exposure
- Body frames (12/16) get a light cross-fade so they no longer snap

## 0.2.7

- Impact feedback: hit-stop (1.5 ticks normal, 3 on crits), screen punch, impact ring, arc flash, weapon recoil
- All values exposed as constants

## 0.2.5

- Fixed the second blade never appearing: self-owned tick counter, first-frame decision, adaptive combo window
- Crit damage applied in the projectile's first frame so both spawn paths agree

## 0.2.3

- Ported the Scythe from the 0.1.6 JS build to C# (Bunny Loader format 3)
- Swing duration, hit line, damage, particles, arcs and sounds match the 0.1.6 originals
