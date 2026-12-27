# ZombieShooter-NX 中文汉化：发布前检查清单

## 内容边界

- [x] 仓库不含原版完整游戏数据（`objects.res`、`.vid` 原版资产、地图/音频/模型等）
- [x] 不含 `prod.keys`、签名工具、签名补丁
- [x] `release/` 只放中文汉化 NRO / NSP（本项目按要求放进仓库）
- [x] `localized_game_files/` 只含汉化修改的 3 张 BMP 与 `Maps/MAINMENU.LGC`
- [x] `fontcn/`、`text_zh/`、`localized_game_files/`、`localized_source/` 来自最终发布包
- [x] 保留上游 `LICENSE.md`、`UPSTREAM_README.md`、`UPSTREAM_RELEASE_NOTES.md`
- [x] 三份最终说明在 `docs_from_release/`
- [x] 上游使用的 Sustainable Use License 1.0 已保留，不标为 MIT/OSI 许可
- [x] 署名区分：上游作者 Bonanno；中文适配/字库/贴图/二进制 一个没有人看的UP主
- [ ] 发布前确认 Source Han Sans 的 SIL OFL 1.1 许可原文一并给出（若附 TTF 原文件）
- [ ] 发布者在 GitHub 创建上游 fork，推送 `cn-localization` 分支

## 代码 / 素材核对

- [x] 源码改动 6 个：`text_encoding.h`、`gbk_font_glyphs.h`、`map_createvid.cpp`、`picture_font.cpp`、`stext.cpp`、`profile.cpp`
- [x] 构建脚本改动 2 个：`build_switch.py`、`build_nsp.sh`
- [x] 图标：`resources/ZombieShooter_icon.jpg`，256×256
- [x] `text_zh/Text/` = 78 个 GBK 中文文本
- [x] `text_zh/strings.ini` 含最新 Switch 按键提示：`按 A 继续`、`按 A 重生`、`按 ZL 或 Y 使用核弹`、`Help=活下去`
- [x] `fontcn/` = 3 套 960 帧字库，与最终包一致
- [x] 所有文件大小 / SHA-256 见 `LOCALIZED_GAME_FILES.md` 和 `BINARY_RELEASE.md`
- [x] 文档已按最新状态更新（僵尸射手命名、已知问题、按键提示等）

## 发布流程

1. 创建或进入上游 `ZombieShooter-NX` 的 GitHub fork；
2. 推送本仓库的 `cn-localization` 分支；
3. 按需创建 GitHub Release，附件可放 `release/ZombieShooter.nro`、`release/ZombieShooter.nsp`；
4. 发布前复核 README 与 Release 说明，不要把原版游戏数据上传到仓库。
