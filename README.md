# Adaptive Taskbar (Beta)

**Windows 11 x64 · Windhawk · v0.1.0 Beta · GPL-3.0-only**

> [!WARNING]
> **Beta · Development paused / 测试版 · 暂停开发**
>
> On Windows 11, the active window can resize noticeably later than the taskbar when maximizing or snapping. This can cause a second visible jump. Use a fixed taskbar height if you need stable window layouts.
>
> Windows 11 上最大化或分屏时，窗口可能在任务栏缩放后才调整大小，出现二次跳动。对布局稳定性要求较高时，建议停用本插件，使用固定高度。

Keep the taskbar visible while giving maximized and snapped windows more room.
Activate a floating window or return to the desktop to restore the regular size.

最大化、左右分屏或单侧贴靠时，任务栏变窄，图标和按钮一起变小。切回普通窗口或桌面时恢复。默认保留任务栏，不需要把鼠标移到屏幕底部。

| Foreground window / 前台窗口 | Height / 高度 | Icon / 图标 | Button width / 按钮宽度 |
| --- | ---: | ---: | ---: |
| Floating or desktop / 普通窗口或桌面 | 47 | 27 | 44 |
| Maximized or snapped / 最大化或分屏 | 32 | 18 | 32 |

Sizes use Windows logical pixels. Both triggers can be enabled independently.
The 150 ms delay coalesces events during a drag. The size changes in one step.

## Installation

1. Use [Windhawk](https://windhawk.net/) on Windows 11 x64 with the standard horizontal taskbar.
2. Disable **Taskbar height and icon size**, **Taskbar auto-hide when maximized** and Windows taskbar auto-hide. Keep their settings for rollback.
3. Open **Create a new mod** in Windhawk. Replace the template with the entire [source file](adaptive-taskbar.wh.cpp), save and compile. Allow time for Windhawk to resolve Explorer symbols.
4. Adjust both profiles under Settings. If a two-line clock clips, try a compact height of 36 or 38.
5. To undo, disable Adaptive Taskbar first, then re-enable your previous mods.

## 中文安装方法

1. 使用 Windows 11 x64 原生横向任务栏。先禁用原尺寸插件和自动隐藏插件，并关闭系统自动隐藏。
2. 在 Windhawk 里点「新建 Mod」，将模板替换为上方源码文件的全部内容，保存并编译。首次加载可能需要等待符号下载。
3. 进入设置调整两组尺寸。双行时钟显示不全时，可以将紧凑高度调到 36 或 38。
4. 恢复原状时先禁用本插件，再重新启用旧插件。

## How it works and limitations

- A WinEvent listener watches foreground changes, resizing and minimize events. There is no periodic window scan. Only profile transitions trigger a resize during normal use.
- All displays share the active window's profile. Native Snap uses IsWindowArranged when available. Third-party tiling and manually sized half-width windows may not report Snap.
- Exclusive fullscreen apps can still cover the taskbar. Windows small-icon mode may override regular icon sizing. Clock fonts and tray glyphs remain under Windows or other mods' control.
- Explorer internals vary by Windows build. This preview inherits the upstream symbol dependencies. Avoid other mods that change taskbar dimensions.
- No hover zoom or interpolated animation. The delay is configurable from 50 to 1000 ms.

## Testing

Run `python tests/policy.py` with clang++ on PATH, or set CXX to a C++17 compiler path. The portable checks compile the actual profile policy and size bounds. Build the full mod in Windhawk on Windows.

Local smoke test (Windows 11 build 26300, 150% scaling): measured taskbar heights of 47 → 32 → 47 logical pixels for a floating, maximized, then restored foreground window. A snapped foreground window also measured 32. Auto-hide remained off. Icon widths, clock clipping and other builds were not measured.

Manual checks: maximize, restore, snap left, snap right, switch between two snapped windows, then return to the desktop. Verify the bar stays visible and does not switch sizes repeatedly. Disable each trigger separately and repeat. Check multi-line clock readability at your display scaling.

## Credits and license

Derived from [Taskbar height and icon size 1.3.11 by m417z](https://github.com/ramensoftware/windhawk-mods/blob/3188655e208afff19e3cd85523aaeb949df54315/mods/taskbar-icon-size.wh.cpp).
This independent derivative adds foreground tracking, two profiles, bounds checks and event coalescing. Distributed under [GNU GPL v3](LICENSE).
