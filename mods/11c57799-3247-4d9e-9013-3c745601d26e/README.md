# HattoriKatana

柠版启动器 0.5.4.8 / 泰拉瑞亚手机 1.4.6 的 C# 模组源码。

- 入口：`HattoriKatana.cs`
- 物品：`Content/Items/Weapons/HattoriBlade.cs`
- 连段/蓄力状态：`Common/Players/HattoriPlayer.cs`
- 挥砍与居合控制器：`Content/Projectiles/KatanaSwing.cs`
- 斩击/居合特效：`Content/Projectiles/KatanaSlashEffect.cs`
- 官方刀光帧：`Content/Projectiles/KatanaSlash*.png`、`KatanaLoadB_*.png`、`KatanaHitSlash_*.png`
- 官方音效：`Assets/Sounds/Katana*.ogg`（1.6.7 起用 OGG Vorbis，1.2 MB → 116 KB）

## 打包规则（0.5.4.8）

- `manifest.json` 在包根，`blVersion: 3`，`entry` 指向 `HattoriKatana.cs`。
- 包内同时带 `HattoriKatana.dll`（包根预编译产物）和源码，启动器优先加载 DLL。
- 不再放 `bin/`：0.5.4.8 会把 `bin/` 当构建垃圾，`check_bl.py` 直接判失败。
- `Content/` 下每个 `.cs` 必须有同名 `.png`（`KatanaSwing.png`、`KatanaSlashEffect.png` 是占位图，实际贴图走 `Texture` 重定向）。

## 编译与自检

参考集来自柠版 APK 的 `assets/dotnet`（`BunnyLoader.dll` + 70 个程序集），脚本在上一级目录 `柠版编译检查/`：

```bash
../柠版编译检查/check_compile.sh ../服部的武士刀-1.7.0.bl
python3 ../check_bl.py ../服部的武士刀-1.7.0.bl
```
