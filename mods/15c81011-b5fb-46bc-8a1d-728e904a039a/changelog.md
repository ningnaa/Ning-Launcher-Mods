## 异世界 RPG 系统 1.0.1-r.5（2026-12-01）

修复进入世界或操作展开式虚拟按键时可能闪退的问题，保留职业菜单的触控拦截。

本次修复适用于 Terraria 1.4.6 和柠版泰拉启动器 0.5.4.6（419）。

原作 Zayah，移动版维护 柠娜。原许可见包内 license.md。

## 异世界 RPG 系统 1.0.1-ningzh.4 · 2026-11-19

修复信仰加点后受击免疫反复延长的问题。每次有效受击只延长一次普通免疫计时，信仰对增益和减益持续时间的效果照常生效。

适用于柠版泰拉启动器 0.5.1 与 Terraria 运行库 301720。

作者：Zayah。维护者：柠娜。原许可见包内许可证。

## 1.0.1-ningzh.3 (2026-11-17)

Completed Simplified Chinese text for the title, attribute descriptions, cancel button, and class selection.

# Changelog

## 0.2.1-beta
- Adicionados `description.md` e `license.md` com descrição do projeto, aviso de beta e licença de uso restrito.
- Atualizados os metadados do mod para identificar o estado beta.

## 0.2.2-beta
- Hostile creatures scale by +10% maximum life and damage per unique main-progression boss defeated.
- Optional bosses do not increase the scaling count; The Twins count as one progression stage.

## 0.3.0-beta
- Added classes: Guerreiro, Atirador, Mago, Invocador, Necromante and Combatente (icons reuse the attribute icons), each with its own passive.
- Class selection screen opens the first time the menu is opened without a class (list of classes, then a detail screen with Back / Confirm). The chosen class is saved with the character.
- `/exp class <name|reset>` for testing. "Reset all" also clears the class.
- Fixed the attributes page not drawing (the back button used a palette before it was declared).
- Attribute description (name and text) is larger; the boxes keep their original size.
- Skill tree removed for now: its menu entry shows "Work In Progress".
- Defeating a progression boss for the first time shows "The creatures have grown stronger!" (several variations) with the new life/damage bonus.
- Eater of Worlds and The Destroyer now count when their last segment dies; The Twins count only after both are dead.
- Chat messages, the exp bar and the character menu are fully translated (pt-BR / en-US).

## 1.0.0
- First stable release: the mod is no longer in beta. Version, summary and description were updated for publishing.
- New level-up feedback: instead of a chat message, green particles burst out of the character and keep rising for a moment, together with a "Level up! Lv N" combat text and a sound. Falls back to the chat line only if the effect fails.
- `/exp add` now plays the same level-up effect, so it can be tested without killing enemies.
- Description rewritten: beta notice removed, features list now covers classes, enemy scaling and the level-up effect.
- `license.md` updated: beta notice replaced by a standard "as is" warranty section.

## 1.0.1
- Each character now has its own profile per world, identified by `Name_Seed` (character name + world seed). Level, exp, attribute points, attributes, class and boss kills are saved separately for each ID, so characters (and the same character in different worlds) no longer share stats.
- Loading other characters (character select, other players in multiplayer) no longer overwrites or applies your stats to them.
- Existing saves keep their progress: it is adopted by the first world the character enters after updating.
- `/exp id` shows the active profile ID.
- Fixed the level-up sound failing because of overloaded `PlaySound` signatures. If the sound still cannot play, the cause is written to the mod log and the rest of the effect keeps working.
