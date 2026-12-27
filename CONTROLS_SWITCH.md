# ZombieShooter 中文版：Switch 按键映射（按键提示适配）

源码实际映射（`src/game/input_as.cpp` 的 `__SWITCH__` 分支）与 `strings.ini` 改写：

| 操作 | Switch 按键 | 原 PC 提示 | 中文提示文本 |
|---|---|---|---|
| 确认 / 继续 / 重生 | **A** | Space | `按 A 继续`、`按 A 重生` |
| 开火 / 主操作 | **ZR**（或 A 确认） | 鼠标左键 | — |
| 副操作 / 鼠标右键 / 核弹 | **ZL 或 Y** | 鼠标右键 | `按 ZL 或 Y 使用核弹` |
| 返回 / 暂停 | **B 或 +** | Esc | — |
| 切换武器 | **L / R** | 鼠标滚轮 | — |
| 手电筒 | **X** | F | — |
| HUD / 统计 | **−** | Tab | — |
| 移动 | 左摇杆 / 十字键 | WASD | — |
| 瞄准 | 右摇杆 | 鼠标指针 | — |
| 菜单 / 触屏 | 触屏 | 鼠标左键 | — |

- `SpaceBar=按 A 继续`
- `AnyKeyForRebirth=按 A 重生`
- `SurvExplReady=按 ZL 或 Y 使用核弹`
- `Help=活下去`（F1 没有手柄映射，不再提示 F1）
- 实际源码里 `SDL_GAMEPAD_BUTTON_NORTH` = Y，`WEST` = X；所以鼠标右键是 ZL/Y，不是 X。官方 README 的表格把 X/Y 写反了，以 `input_as.cpp` 为准。
