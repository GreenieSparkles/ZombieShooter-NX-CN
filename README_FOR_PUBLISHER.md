# 开源发布交接：ZombieShooter-NX 中文汉化

这份交接给发布工作流用。仓库准备作为 **[Bonanno1234/ZombieShooter-NX](https://github.com/Bonanno1234/ZombieShooter-NX)** 的**中文汉化 fork 分支 `cn-localization`** 发布。

**只含汉化补丁层，不含原版游戏完整资源。** 用户需要自备合法的 Zombie Shooter PC 游戏数据，然后把这个仓库的修改文件覆盖到自己已经构建好的包里。

## 来源

- 原始项目：`Bonanno1234/ZombieShooter-NX`（官方 1.2.3 源码）
- 源码基线快照：`ZombieShooter-NX-main`（来自上述仓库下载包）
- 中文文本 / 字库 / 中文贴图 / 简体中文适配 / NRO、NSP / 文档：**一个没有人看的UP主**
- 对外称谓：`Bonano 一个没有人看的UP主`（NRO 作者 / NSP 发布者字段）
- 仓库署名：`GreenieSparkles`（B站 UID 122607497）

说明：中文文本是本次汉化自己的译稿；不是从别的汉化补丁复制。**不要把它写成“兰德里奥_HaoJun0823 汉化”**——那是另一款游戏 Alien Shooter 的来源，与 Zombie Shooter 无关。

## 与上游相比改了什么

`localized_source/` 保留相对仓库根目录的路径，共 **9 个文件**：

### 中文识别 / 字库（6 个源码文件）

- `src/ui/text_encoding.h`：直接识别 GBK / ASCII；`GBK_FONT` 映射
- `src/ui/gbk_font_glyphs.h`：新增 544 个 GBK 双字节字形索引表
- `src/game/map_createvid.cpp`：优先加载 `data/fontcn/`
- `src/gfx/picture_font.cpp`：960 帧，64×15 网格
- `src/sprite/stext.cpp`：16 位字形索引
- `src/util/profile.cpp`：移除 CP1251 -> UTF-8 转换，直接使用 GBK 解码

### 构建 / 资源（3 个）

- `switch/build_switch.py`：NACP 标题 `僵尸射手`、作者 `Bonano 一个没有人看的UP主`、版本 `1.2.3`；补 `-lpng -lz` 链接参数
- `switch/build_nsp.sh`：NSP 的 NACP 标题 / 作者 / 版本同样修改
- `resources/ZombieShooter_icon.jpg`：换成用户提供的 256×256 中文图标

`localized_source/` 里的文件路径是**仓库根相对路径**，可直接覆盖到相同版本的上游源码树后构建。其他上游源文件没有改。

## 汉化资源文件

- `fontcn/`：3 套 960 帧 TGA，生成自 Source Han Sans HW SC Bold
  - `001font.tga` 16×22
  - `002font.tga` 10×13
  - `003font.tga` 10×12
- `text_zh/strings.ini`：最终 GBK 字符串表（含 Switch 手柄操作提示）
- `text_zh/Text/`：78 个 GBK 中文文本文件
- `localized_game_files/`：可直接覆盖到 `data/` 的文件
  - `vid/loading.bmp`（500×166）
  - `vid/game_logo.bmp`（842×481）
  - `vid/main_back.bmp`（1024×768）
  - `Maps/MAINMENU.LGC`（选人界面男女头像状态适配）

`strings.ini` 中已改的按键提示：

| key | 最终文本 |
|---|---|
| `Help` | `活下去`（F1 无手柄映射，不再提示按键） |
| `SpaceBar` | `按 A 继续` |
| `AnyKeyForRebirth` | `按 A 重生` |
| `SurvExplReady` | `按 ZL 或 Y 使用核弹` |

实际手柄映射来自上游 `src/game/input_as.cpp`：
A=确认/空格，ZR=开火，ZL 或 Y=鼠标右键/副操作，B 或 +=返回/暂停，L/R=切武器，X=手电，−=HUD/统计，左摇杆/十字键移动，右摇杆瞄准。

## 二进制

`release/` 含已构建的中文 NRO / NSP，`BINARY_RELEASE.md` 有大小和 SHA-256。它们是不含原版数据的可执行文件，和发布包实际使用的是同一份。发布时可以直接把它们作为 GitHub Release 附件，也可以在仓库保留这两个文件。

NRO / NSP 的标题：`僵尸射手`；作者/发布者：`Bonano 一个没有人看的UP主`；版本 `1.2.3`；图标 256×256。
NSP Title ID：`01005A5331424F00`。NSP 是游戏本体，不是转发器，仍需读取 SD 上的 `switch/zombieshooter/data/`。

## 用法（中文补丁层）

给已经构建好英文版包的玩家：

1. 先用自己合法拥有的 PC 游戏数据组成 `SD:\switch\zombieshooter\data\`；
2. 把 `fontcn/` 复制到 `data/fontcn/`；
3. 把 `text_zh/strings.ini` 覆盖到 `data/strings.ini`，`text_zh/Text/` 覆盖到 `data/Text/`；
4. 把 `localized_game_files/` 下 `Maps/`、`vid/` 覆盖到 `data/`；
5. 用 `release/ZombieShooter.nro` 或 `release/ZombieShooter.nsp` 替换可执行文件。

**仅复制本仓库不会得到一个可启动的游戏**：本仓库刻意不含原版关卡、音频、模型、原始贴图等完整游戏资源。

## 许可注意

- 上游 ZombieShooter-NX 是 **Sustainable Use License 1.0**，是“源码可见、非商业/个人使用”，**不是 OSI 开源许可**。仓库已保留原 `LICENSE.md`。请不要把它标成 MIT / GPL / 标准开源；按上游许可保留版权和修改声明。
- 中文文本、字库整理、中文贴图与汉化修改由“一个没有人看的UP主”完成；上游作者是 **Bonanno**，不要把两者混为同一人。
- 中文字形由 **思源黑体 Source Han Sans HW SC** 生成（SIL OFL 1.1）。发布前如要附原字体，请一起附带 SIL OFL 1.1 原文；当前仓库未复制 TTF 原文件。
- 游戏本体、原版美术、音频、地图等资源来自 Sigma Team / 原权利人，不在本仓库中。

## 发布前简短确认

- [x] 仓库无 `data/` 完整资源、无 `objects.res`、无音频/地图资源、无 prod.keys
- [x] `release/` 只有汉化 NRO 和 NSP，不是原版 NRO/NSP
- [x] 源码改动只涉及 6 个 src 文件 + 2 个构建脚本 + 图标
- [x] `text_zh`、`fontcn`、`localized_game_files` 与最终发布包一致
- [x] 三份发布文档在 `docs_from_release/`
- [ ] 由发布者在 GitHub 创建上游 fork 并推送 `cn-localization` 分支；可把 `release/` 二进制另附到 Release
