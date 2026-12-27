# ZombieShooter-NX
<img width="1280" height="720" alt="2026122611241400" src="https://github.com/user-attachments/assets/8939bf70-1df4-4f12-8b74-ec435a2ec486" />
Native **Nintendo Switch** port of **Zombie Shooter (2007/2008, Sigma Team)** powered by [OpenGromada](https://github.com/siohaza/OpenGromada) (`portable` branch, `GAME_ZS1`), [sdl3-switch](https://github.com/neomody77/sdl3-switch), and `libnx`.

> **Important Legal Notice:** This repository contains **only** the open-source engine port, Nintendo Switch fixes, and build scripts. **No copyrighted game assets, maps, music, sound effects, or Nintendo encryption keys are included.** You must supply the data files from your own legally owned PC/Steam copy of *Zombie Shooter*.
<img width="1280" height="720" alt="2026122611240800" src="https://github.com/user-attachments/assets/bb249dd0-fba0-4b89-8e00-11ca14b321db" />

## Highlights (v1.2.3)
- **Smooth Native 720p (`1280×720`) by Default:** Both menus and gameplay run at crisp native `1280×720` HD with zero resolution-switch snap between screens, backed by ARM64 NEON `-O3 -funroll-loops` hot rasterizers, zero-allocation `FlatPtrSet` sprite tracking, and fast 64-bit `ClearScreen()`. An optional `[960x540]` Smooth mode is also available live in the Switch Menu.
- **PC-Like Free-Aim & Dual Input:**
  - **Right Stick:** Smooth free-aim cursor behaving like a PC mouse, with camera-tracking compensation while moving.
  - **Touchscreen:** Full native `libnx` touchscreen support across menus, weapon/skill shop, and gameplay.
  - **Switch Prompts & Original Cursors:** Native `PRESS A TO RETURN` / `PRESS A TO CONTINUE` prompts alongside hardware-blended `arrow.ani` & `attack.ANI`.
- **Smooth Camera & Strict Map-Edge Clamping:** Sub-pixel camera scrolling glides cleanly into every corner room while clamping strictly to map boundaries (zero black void beyond map edges).
- **Crystal-Clear, Zero-Stutter Audio:**
  - Upgraded Switch `audout` backend to a 4-buffer queue (`NUM_AUDIO_BUFFERS = 4`) for zero crackling (`switch/patches/sdl3-switch/`).
  - Background-threaded predecoding of OGG music tracks to raw S16 PCM in RAM with a persistent `MIX_Track` for instant track transitions.
  - Clean looped SFX stop handling on level transitions and zero shop hover-SFX spam.
- **Hardened Stability Across All Modes:** Fixed upstream Level-Up dangling sprite crashes (`F1001_DESTROY`), Rocket Launcher / Support Drone blast UAFs, Level 2 room lighting bounds, and FAT32 SD card save persistence (`High Scores`, profiles, progress, and `ZombieShooter.cfg`).
- **Crisp Built-In Switch Overlay Menu (`L + R + (-)` or `L3 + R3`):** Rendered with a bold 8×8 IBM VGA bitmap font, offering live resolution switching and optional cheats.
- **Full Game Mode Support:** Campaign (`Level_01`–`Level_11`), Survive (`survive_01`–`survive_02`), Gun Stand, RPG skill upgrades, and 4-tier weapon upgrades.
- **Homebrew NRO & Installable NSP Support:** Runs from Homebrew Menu (`ZombieShooter.nro`) or Home Menu (`Title ID: 01005A5331424F00`).
<img width="1280" height="720" alt="2026122611265000" src="https://github.com/user-attachments/assets/e72bf828-b019-4fd5-8587-083eb35ed307" />

## Gameplay Resolution & Performance (Switch)
- **Menus / Title / Shop / High Scores:** Always rendered at crisp **1280×720** native HD.
- **Gameplay (Campaign & Survive):** Defaults to **1280×720 (Native HD)**, optimized for smooth Switch performance without overclocking. You can also toggle to **960×540 (Smooth)** anytime if you want extra headroom on intense Survive waves:
  1. Press **`L + R + (-)`** or **`L3 + R3`** to open the Switch Overlay Menu.
  2. Select **`Gameplay Res (Do phan giai)`** and press **`A`** to toggle between **`[1280x720]`** (Native HD, default) and **`[960x540]`** (Smooth).
  3. The change applies immediately and is saved automatically to `ZombieShooter.cfg` (`[display]` → `SwitchGameplayHD=1` for 1280×720, `SwitchGameplayHD=0` for 960×540).
<img width="1280" height="720" alt="2026122611240400" src="https://github.com/user-attachments/assets/32980ce9-0464-4b63-8dd7-fda465b502d2" />
## Controls

| Input | Action |
| --- | --- |
| **Left Stick / D-Pad** | Move (`W/A/S/D`) |
| **Right Stick** | Free-aim mouse cursor |
| **Touchscreen** | Tap menus, shop buttons, or aim & shoot |
| **ZR** | Fire (`Left Mouse Button`) |
| **ZL / X** | Move to cursor / Nuke (`Right Mouse Button`) |
| **L / R** | Previous / Next weapon (`Q` / `E`) |
| **A** | Confirm / Return / Continue / Exit Gun Stand (`Space`) |
| **Y** | Toggle flashlight (`F`) |
| **- (Minus)** | Toggle HUD / Stats (`Tab`) |
| **+ (Plus) / B** | Pause menu / Back (`Esc`) |
| **L + R + (-)** or **L3 + R3** | Open / Close Switch Overlay Menu |

## Built-In Switch Overlay Menu
- **Open / Close:** `L + R + (-)` or `L3 + R3`
- **Navigate:** `D-Pad Up / Down` or `Left Stick`
- **Activate / Toggle:** `A`
- **Close:** `B` or `+`

Included options: God Mode, Infinite Ammo, +50,000 Money, +1000 HP, All Weapons, +999 All Ammo, Kill All Zombies, Full Bright, Win Level, Unstuck Player, and Gameplay Resolution (`[1280x720]` / `[960x540]`).

## Quick Install (Nintendo Switch)
1. Download the latest `ZombieShooter_Switch_v1.2.3 english.zip` from the [Releases](../../releases) page and extract `ZombieShooter.nro` to your SD card:
   ```text
   sdmc:/switch/zombieshooter/ZombieShooter.nro
   ```
2. Copy the game data files from your legally owned PC/Steam copy of **Zombie Shooter** into:
   ```text
   sdmc:/switch/zombieshooter/data/
   ```
   Required files and folders:
   - `objects.res`, `ZombieShooter.cfg`, `strings.ini`
   - `Font/`, `Maps/`, `Music/`, `Text/`, `Wav/`, `cursores/`, `vid/`
3. Launch the Homebrew Menu via **Title Takeover** (hold **R** while launching any installed title for full RAM access) and start **Zombie Shooter**.

## Hướng dẫn cài đặt & sử dụng (Tiếng Việt)

> **Lưu ý bản quyền:** Kho mã nguồn này chỉ chứa engine port và file `.nro` cho Nintendo Switch, **không bao gồm** dữ liệu gốc của game. Bạn cần tự chép dữ liệu từ bản **Zombie Shooter** PC/Steam của mình.

### Cài đặt trên Nintendo Switch
1. Tải file `ZombieShooter_Switch_vietnamese.zip` ở mục [Releases](../../releases) và giải nén vào thẻ nhớ Switch sao cho đúng đường dẫn:
   ```text
   sdmc:/switch/zombieshooter/ZombieShooter.nro
   ```
2. Chép toàn bộ dữ liệu game từ thư mục cài đặt **Zombie Shooter** bản PC/Steam vào đúng đường dẫn:
   ```text
   sdmc:/switch/zombieshooter/data/
   ```
   Các file và thư mục bắt buộc phải có bên trong `data/`:
   - `objects.res`, `ZombieShooter.cfg`, `strings.ini`
   - `Font/`, `Maps/`, `Music/`, `Text/`, `Wav/`, `cursores/`, `vid/`
3. Mở Homebrew Menu bằng chế độ **Title Takeover** (giữ nút **R** khi mở một game bất kỳ đã cài trên máy để cấp đủ RAM) rồi chạy **Zombie Shooter**.

### Phím điều khiển cơ bản
- **Cần trái / D-Pad:** Di chuyển
- **Cần phải / Cảm ứng:** Ngắm tự do như chuột PC (hỗ trợ chạm trực tiếp màn hình ở Menu, Shop và khi bắn)
- **ZR:** Bắn
- **ZL / X:** Di chuyển theo tâm ngắm / Kích nổ Nuke
- **L / R:** Đổi súng trước / sau
- **A:** Xác nhận / Chơi lại / Tiếp tục / Thoát trụ súng (Gun Stand)
- **Y:** Bật / Tắt đèn pin
- **- (Trừ):** Bật / Tắt bảng thông số (HUD)
- **+ (Cộng) / B:** Tạm dừng / Quay lại

### Bảng Switch Menu (Cheat & Độ phân giải)
- **Mở / Đóng bảng:** Bấm tổ hợp **`L + R + (-)`** hoặc **`L3 + R3`** (nhấn cùng lúc 2 cần analog).
- **Điều khiển trong bảng:** `D-Pad Lên / Xuống` chọn mục, **`A`** bật/chạy, **`B`** hoặc **`+`** đóng bảng.
- **Đổi độ phân giải trực tiếp:** Game mặc định chạy mượt ở **`1280×720` (HD gốc)**. Nếu chơi chế độ Survive đông quái muốn thêm FPS, vào mục **`Gameplay Res (Do phan giai)`** bấm **`A`** để chuyển sang **`[960x540]`** (tự động lưu vào `ZombieShooter.cfg`).
- **Các tính năng hỗ trợ có sẵn:** Bất tử (God Mode), Vô hạn đạn, +50.000 Tiền, +1000 Máu, Mở tất cả súng, Full đạn, Diệt hết quái, Sáng bản đồ, Qua màn ngay, Gỡ kẹt góc.

## Building from Source

### Prerequisites
- `devkitPro` with `devkitA64`, `libnx`, `switch-mesa`, `switch-libdrm_nouveau`, and `switch-tools` (`elf2nro`, `elf2nso`, `nacptool`, `npdmtool`).
- Python 3 + Pillow (`PIL`).
- Prebuilt Switch static libraries in `deps-switch/` (`SDL3` built with the 4-buffer `switch/patches/sdl3-switch/SDL_switchaudio.{c,h}` patch, `SDL3_image`, `SDL3_mixer`).

### Build Commands
```bash
# Build Homebrew NRO (outputs to output/ZombieShooter.nro)
python3 switch/build_switch.py

# Optional: Package Home Menu NSP (requires your own prod.keys in repo root)
bash switch/build_nsp.sh
```
On Windows with `devkitPro` installed at `C:\devkitPro`, you can also run `switch\BUILD_ZOMBIESHOOTER_NX.bat`.

## Credits & Acknowledgments
- **Nintendo Switch Port & Optimizations:** Bonano
- **Open-Source Engine:** [siohaza/OpenGromada](https://github.com/siohaza/OpenGromada) (`portable` branch)
- **SDL3 Switch Backend:** [neomody77/sdl3-switch](https://github.com/neomody77/sdl3-switch)
- **Toolchain & Packaging:** devkitPro (`devkitA64`, `libnx`), `hacBrewPack`
- **Original Game:** *Zombie Shooter* © Sigma Team

*Prominent notice of modifications: This repository modifies OpenGromada and SDL3 (`SDL_switchaudio`) to add native Nintendo Switch support for Zombie Shooter (`GAME_ZS1`), native 720p rendering with `-O3` NEON hot rasterizers, zero-allocation sprite tracking, touchscreen and free-aim input, background PCM music predecoding, LUT-accelerated screen effects, crisp VGA Switch Overlay Menu, and batched FAT32 save flushing.*
