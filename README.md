![僵尸射手（Zombie Shooter）Switch 中文汉化版](docs/cover.jpg)

# ZombieShooter-NX 中文汉化版（Nintendo Switch）

> 本仓库是 **[Bonanno1234/ZombieShooter-NX](https://github.com/Bonanno1234/ZombieShooter-NX)** 的**中文汉化 fork**，分支 `cn-localization`。  
> Switch 移植原项目 / 原作者：**Bonanno**。  
> 中文汉化、字库、中文贴图、NRO/NSP 制作与文档：**一个没有人看的UP主**（B站 UID 122607497，GitHub `GreenieSparkles`）。  
> 本仓库**不包含原版游戏数据**（关卡、音频、模型、原版贴图等），使用者需要自备合法的 Zombie Shooter PC 游戏拷贝。

版本：**1.2.3**

---

## Release 附件（NRO / NSP + 汉化文件）

Release 包含**中文版 NRO / NSP** 和**汉化改动过的游戏文件**（贴图 / 字库 / 文本），**不包含任何完整游戏数据**（不含关卡、音频、模型、原版贴图）。

- `ZombieShooter.nro` — 中文版 NRO（hbmenu 运行版）
- `ZombieShooter.nsp` — 中文版本体 NSP
- `ZombieShooter-NX-CN-localized-game-files.zip` — 汉化改动过的游戏文件（localized_game_files/、fontcn/、text_zh/ 等）
- 用法：
  1. 自备原版《僵尸射手》（Zombie Shooter）PC 游戏数据。
  2. 按原项目 [Bonanno1234/ZombieShooter-NX](https://github.com/Bonanno1234/ZombieShooter-NX) 的说明构建 Switch 移植版（或使用已有的 Switch 移植版包）。
  3. 把 `ZombieShooter-NX-CN-localized-game-files.zip` 里的文件按相对路径覆盖到移植版的数据目录（`switch\zombieshooter\data\`）。
  4. 用本 Release 的 `ZombieShooter.nro`（或 `ZombieShooter.nsp`）启动，即可得到与中文整合包相同的汉化效果。
- 完整清单（大小 / SHA-256）：[LOCALIZED_GAME_FILES.md](LOCALIZED_GAME_FILES.md)

---

## 仓库里有什么

```
ZombieShooter-NX-cn\
├─ release\
│  ├─ ZombieShooter.nro          中文版 NRO（hbmenu）
│  └─ ZombieShooter.nsp          中文版本体 NSP
├─ localized_source\             相对上游改动的源码 / 构建脚本
│  ├─ src\ui\text_encoding.h
│  ├─ src\ui\gbk_font_glyphs.h
│  ├─ src\game\map_createvid.cpp
│  ├─ src\gfx\picture_font.cpp
│  ├─ src\sprite\stext.cpp
│  ├─ src\util\profile.cpp
│  ├─ switch\build_switch.py
│  ├─ switch\build_nsp.sh
│  └─ resources\ZombieShooter_icon.jpg
├─ localized_game_files\         可直接覆盖到 SD 卡 data 的文件
│  ├─ Maps\MAINMENU.LGC
│  └─ vid\loading.bmp
│     vid\game_logo.bmp
│     vid\main_back.bmp
├─ fontcn\                       3 套 960 帧中文字库
├─ text_zh\                      strings.ini + Text\ 的 78 个中文文本
├─ docs_from_release\            发布用三份说明
├─ docs\cover.jpg                图标 / 封面
├─ UPSTREAM_README.md
├─ UPSTREAM_RELEASE_NOTES.md
└─ LICENSE.md                    上游 Sustainable Use License 1.0
```

`release/` 里的二进制、`localized_game_files/`、`fontcn/`、`text_zh/` 都是实际的汉化交付文件。  
完整大小与 SHA-256 见 [LOCALIZED_GAME_FILES.md](LOCALIZED_GAME_FILES.md) 和 [BINARY_RELEASE.md](BINARY_RELEASE.md)。

---

## 怎么用这个补丁

先自备原版《僵尸射手》（Zombie Shooter）PC 游戏数据，按原项目 [Bonanno1234/ZombieShooter-NX](https://github.com/Bonanno1234/ZombieShooter-NX) 的说明构建 **英文原版 ZombieShooter-NX** Switch 移植版（或使用已有的 Switch 移植版包），然后：

1. 把 `localized_game_files\` 里的 `Maps\`、`vid\` 按相对路径覆盖到 `SD:\switch\zombieshooter\data\`；
2. 把 `fontcn\` 复制到 `SD:\switch\zombieshooter\data\fontcn\`（新目录）；
3. 把 `text_zh\strings.ini` 覆盖到 `SD:\switch\zombieshooter\data\strings.ini`，把 `text_zh\Text\` 覆盖到 `data\Text\`；
4. 使用 `release\ZombieShooter.nro` 或用 `release\ZombieShooter.nsp` 安装，替换掉原英文版可执行文件。

也就是“**汉化补丁层直接盖到你已构建好的游戏数据包上**”。本仓库不包含原版数据，不能单独靠这个仓库启动游戏。

只有源码的同好：把 `localized_source\` 下的文件按相同路径覆盖到上游源码树后重新编译；构建脚本里的标题/作者已改为 `僵尸射手` / `Bonano 一个没有人看的UP主`。

---

## 这一版做了什么

### 中文文本

- `strings.ini` 112 条 + `Text\` 78 个文件全部替换为中文（GBK）
- 按原版宽度重新换行；`参数：`、`描述：`、`提示：` 独立成行，武器参数逐条换行
- `GunStand=炮台模式`，`GameName=僵尸射手 v1.2.3`，`Version=版本 1.2.3`
- 制作组名单恢复多行排版，加入 `汉化：一个没有人看的UP主`
- 原 PC 键鼠操作提示改为 Switch 手柄实际映射：
  - `SpaceBar` → `按 A 继续`
  - `AnyKeyForRebirth` → `按 A 重生`
  - `SurvExplReady` → `按 ZL 或 Y 使用核弹`
  - `Help` → `活下去`（F1 没有手柄映射，不再提示不存在的按键）

### 字库

- 基于当前全部中文文本生成 **544 个 GBK 双字节字形**
- **960 帧、64×15** 布局；ASCII 0–127，GBK 字形从 128 开始
- 字体：**思源黑体 Source Han Sans HW SC（SourceHanSansHWSC-VF）Bold**
- 尺寸：`001font` 16×22，`002font` 10×13，`003font` 10×12
- 源码优先加载 `data\fontcn\`，原版 `data\Font\` 保留

### 中文贴图

- `vid\loading.bmp` — 500×166
- `vid\game_logo.bmp` — 842×481
- `vid\main_back.bmp` — 1024×768
- `Maps\MAINMENU.LGC` — 选人界面状态适配（同时启用男女头像后再高亮当前选项）

### NRO / NSP

- 内部标题：`僵尸射手`
- 作者 / 发布者：`Bonano 一个没有人看的UP主`
- 版本：`1.2.3`
- 图标：**256×256** JPEG
- NSP 标题 ID：`01005A5331424F00`
- NSP 是游戏本体 NSP，不是转发器；NSP 与 NRO 共用 SD 上的 `switch\zombieshooter\data\`

---

## 已知问题

- BGM 仍有一定爆音现象
- 子弹贴图看起来极其雄壮
- 无法输入文本（上游限制）
- 选人界面的角色介绍为特殊贴图格式，不好搞，因此没翻译
- 未做完整通关测试

---

## 许可 / 来源

- 上游 **ZombieShooter-NX** 使用 **Sustainable Use License 1.0**（非商业 / 个人使用，不是 OSI 开源许可）。保留原 `LICENSE.md`，并按许可要求注明修改。
- 上游作者：**Bonanno**（<https://github.com/Bonanno1234/ZombieShooter-NX>）
- 中文字体：**思源黑体 Source Han Sans HW SC**，SIL OFL 1.1；字库为从该字体生成的位图图谱。
- 中文文本 / 字库 / 贴图 / 二进制 / 文档：**一个没有人看的UP主**。
- 本包是民间中文整合，非官方，免费分享，严禁倒卖。如果你付了钱买这个包，你被骗了。

发布交接请看 [README_FOR_PUBLISHER.md](README_FOR_PUBLISHER.md)。原始发布说明见 [docs_from_release/](docs_from_release/)。
