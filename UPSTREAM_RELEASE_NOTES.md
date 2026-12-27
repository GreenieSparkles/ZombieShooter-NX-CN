# Zombie Shooter NX — Release Notes (v1.2.3)

## v1.2.3 (2026-12-26)
- **Major 1280×720 Switch Performance Boost:**
  - Replaced `std::unordered_set` in `src/sprite/sprite.cpp` with zero-allocation O(1) open-addressed flat hash sets (`FlatPtrSet<32768>` + `FlatPtrSet<4096>`) and scoped `Map->m_logic.DeletePointerToObject()` to sprites actually referenced by `LOGIC::PushObject()` (`src/logic/logic_pushvalue.cpp`), eliminating per-particle heap allocations and linear stack scans during heavy combat.
  - Optimized `GRAPH_CORE::ClearScreen()` (`src/gfx/graph_core.cpp`) with `std::memset` + 64-bit `uint64_t` Z-buffer fills and removed the redundant full-screen `SDL_RenderClear()` in `src/platform/render.cpp`.
  - Compiled all 15 hot software-rasterizer, sprite, and renderer translation units with `-O3 -funroll-loops` for ARM64 NEON auto-vectorization on Switch Cortex-A57.

## v1.2.2 (2026-12-26)
- **Strict Map-Edge Camera Clamp (Zero Black Void Beyond Map Borders):** Removed the temporary overscroll padding in `MAP::SetShiftCoor()` (`src/game/map.cpp`) so the camera stays strictly within `[0, m_w - viewW]` and `[0, m_h - viewH]` (never revealing black void outside the map), while keeping `TERRAIN_CAMERA` disabled and sub-pixel smooth scrolling active so corner rooms remain fully reachable.

## v1.2.1 (2026-12-26)
- **Fixed Corner-Room Camera Freeze & Smooth Sub-Pixel Scrolling:**
  - Disabled `TERRAIN_CAMERA` lock for `GAME_ZS1` on Switch (`src/game/map_terrain_camera.cpp`) so the camera smoothly follows the player into all top/bottom/left/right corner rooms instead of freezing early.
  - Added sub-pixel scroll accumulation in `MAP::ControlShiftCoor()` (`src/game/map.cpp`) so camera deceleration glides smoothly instead of stalling on `< 1px` steps.
- **Crisp Bold IBM VGA 8×8 Font for Switch Menu:** Replaced the incomplete upstream `kCp1251Font8` debug bitmap font in `src/ui/switch_cheats.cpp` with a complete, bold 8×8 IBM VGA ASCII font (`kSwitchVgaFont8`), fixing all missing strokes (`O`, `N`, `]`, `g`, `y`, etc.).

## v1.2.0 (2026-12-26)
- **Native 1280×720 Default Gameplay Resolution:** Restored native `1280×720` HD as the default resolution for both menus and gameplay (also eliminating the resolution-switch snap during menu-to-level transitions), while keeping the live `[1280x720]` / `[960x540]` toggle available in the Switch Menu (`L+R+(-)` or `L3+R3`).
- **Switch Controller Prompts:** Replaced PC keyboard prompts with Nintendo Switch button prompts (`PRESS A TO RETURN` on death/rebirth and `PRESS A TO CONTINUE` on game over / mission complete).

## v1.1.9 (2026-12-26)
- **Fixed Level-Up Crash (Level 1 Waves 2–3, Level 2 Rooms, & All Campaign/Survive Levels):**
  - Fixed an upstream event-callback registration bug in `src/game/map_load.cpp` where `slotLimit = 17` rejected `Fxxxx_DESTROY` (`17`), `Fxxxx_DAMAGE` (`18`), and `Fxxxx_COLLISION` (`19`). Because `F1001_DESTROY` (`util_exp.lgc`) was never registered, the level-up glow sprite (`giExpEffect`) was never cleared after its animation ended, leaving a dangling `SPRITE*` pointer that crashed `MAP::ExecFunc(79)` (`Action(giExpEffect, ACT_CHANGE_COOR, x, y, 80)`) with an Alignment Fault / Data Abort.
  - Hardened `SPRITE::~SPRITE()` (`src/sprite/sprite.cpp`) to always scrub destroyed `SPRITE*` pointers from `MAP::m_logic` even when `m_noRef <= 1`.
  - Added a live-sprite registry (`Sprite_IsAlive`) validated inside `LIST_LOGICSTACK::PopObject()` (`src/logic/list_logicstack.cpp`) so no script call can ever dereference a freed `SPRITE*`.
  - Restored `F009_DAMAGE` (player damage vignette) and monster `_DAMAGE` script hooks across the game.

## v1.1.8
- **Fixed Rocket Launcher + Support Drone Combat Crash (Use-After-Free & Iterator Corruption):**
  - Added destructor-notified `SPRITE_LIFE_GUARD` and `SPRITE_LIST_GUARD` trackers in `SPRITE::~SPRITE()` (`src/sprite/sprite.h`, `src/sprite/sprite.cpp`).
  - Replaced refcount-only target holding in `SPRITE::Action(15)` (`src/sprite/sprite_action.cpp`) with `SPRITE_LIST_GUARD`, preventing use-after-free / double-free when damage or death scripts call `Destroy()` on a blast target mid-explosion.
  - Guarded `SPRITE::Tact()` (`src/sprite/sprite_tick.cpp`) across `MoveTact()`, `ScriptRun()`, `Action(130)`, and queued actions so self-destroying sprites exit cleanly without touching freed memory.
  - Snapshotted crush-damage targets in `SPRITE::CanPlaceWithCrush()` and guarded `this`/`blocker` across collision scripts in `SPRITE::CanPlaceWithCrushAndGlide()` (`src/sprite/sprite_movement.cpp`).
  - Hardened `HASH_MAP` cell coordinate clamping (`src/world/hash_map.cpp`) with `std::isfinite()` bounds checks.

## v1.1.7
- **Fixed Shop Weapon-Hover Continuous Sound:** Preserved the played-SFX state (`m_flag & 0x200`) when `SHOP.LGC` (`UpgradeBtnsTact`) re-applies `ANI_MENUSELECTDOWN` on an unmaxed weapon's Upgrade button in the same frame after `MENU::Control()` resets non-hovered buttons.
- **Fixed Rocket Launcher / Explosion Blast Crash (`SPRITE::Action(15)`):** Snapshotted `HASH_MAP::FirstInBox()` blast targets before applying `Action(85)` damage and guarded `this` across `Action(15)` in `SPRITE::Tact()`.
- **Hardened Explosion Rendering & Audio:** Added strict z-buffer and scratch-texture bounds checks in `VID_HARDWARE_Z::DrawFrame`, `VID_HARDWARE::Draw`, `MAN::Action(0x25)`, and `GRAPH::DrawLight`, plus clean `MIX_Track` teardown when stealing SFX voices under heavy load.

## v1.1.6
- **Fixed Shop Weapon-Hover Repeating Sound:** `MENU::Control()` triggers `FireAniEvent` for ZS1 buttons without hover animation frames only on cursor enter (`sprite != prevUnderCursor`).
- **Fixed Level 2 Room Crash in `GRAPH::DrawLight`:** Added `hw <= step || hh <= step` guard and strict integer bounds checks on `m_zbuffer` and lightmap dimensions.

## v1.1.5
- **Fixed Zoomed/Cropped Menus:** Switched all Zombie Shooter menu & fullscreen overlay frames to **1280×720**.
- **Fixed High Scores, Saves & Config Persistence on Switch:** Removed unsupported `fsync()` on libnx FAT32 SD card and added target-removal before `std::rename()` in `Platform_WriteSaveAtomic()`.
- **Fine-Tuned Main Menu Credit Centering:** Aligned `v1.2 - Port by Bonano` dead-center inside the right menu panel at 1280×720.

## v1.1.4
- **Fixed Player Death Crash/Exit:** Hardened `PLAYER_ARCADE::Control()`, `SwitchCheats_Tick()`, and `MAP_STEAM::Tact()` against dying/destroying `flagman` states.
- **In-Game Gameplay Resolution Toggle:** Added `Gameplay Res` (`[1280x720]` vs `[960x540]`) to the Switch Overlay Menu, saving to `ZombieShooter.cfg` (`SwitchGameplayHD`).
- **Fixed Repeating Movement Sound:** Widened looped SFX pan/volume channel reuse on Switch and increased `SfxLoopTimeoutMs()` to 500ms.

## v1.1.3
- **Fixed `+50,000 Money` Cheat:** Directly adds `+50,000` to Zombie Shooter's native `PlayerMoney` script variable via `LOGIC::AddIntVariable()`.
- **Resolution-Independent Main Menu Credit Centering:** Uses `Map->m_shiftX` in `STEXT::Draw()`.
- Includes cached `SDL_Texture` Switch Overlay Menu, fast `DrawLight`, diagonal wall-glide, and death safety guards.
