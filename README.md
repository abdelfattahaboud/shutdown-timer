# ⏱️ Shutdown Timer

<p align="center">
  <img src="screenshot.png" alt="Shutdown Timer app" width="340">
</p>

<p align="center">
  <strong>A beautiful, lightweight countdown timer that shuts down your Windows PC automatically.</strong><br>
  Pick a time, hit <em>Start</em>, and walk away — your computer takes care of the rest.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Platform-Windows-0078D6?logo=windows&logoColor=white" alt="Windows">
  <img src="https://img.shields.io/badge/GUI-Tkinter%20%2B%20Pillow-8a64a6" alt="Tkinter + Pillow">
  <img src="https://img.shields.io/badge/License-MIT-green" alt="MIT License">
</p>

---

## ✨ Features

- **Visual countdown** — a live timer ring that drains smoothly as time passes, with the exact shutdown time shown (`Shuts down at 11:30 PM`)
- **Hours & minutes controls** — set anywhere from 1 minute to 99 hours 59 minutes with the `+` / `−` buttons (hold to repeat), or scroll with the mouse wheel
- **Quick presets** — one click for `15 min`, `30 min`, `1 hour`, or `2 hours`
- **One-click cancel** — abort a scheduled shutdown instantly
- **Custom-drawn interface** — gradient background, anti-aliased shapes, and crisp rendering on high-DPI (HiDPI) displays; no clunky default widgets
- **Runs silently** — schedules the shutdown through Windows itself, with no console window popping up
- **Standalone executable** — buildable into a single `ShutdownTimer.exe` that needs no Python installation

## 🚀 Quick Start

### Option A — Run from source

**Requirements:** Python 3.10 or newer on Windows.

```bash
git clone https://github.com/abdelfattahaboud/shutdown-timer.git
cd shutdown-timer

# Install the only dependency (Pillow)
pip install -r requirements.txt

# Run it
python shutdown_timer.py
```

> **Tip:** You can also just double-click the prebuilt `ShutdownTimer.exe` if one is available in the [Releases](https://github.com/abdelfattahaboud/shutdown-timer/releases) section — no installation needed.

### Option B — Build your own `.exe`

```bash
pip install pyinstaller
pyinstaller --noconfirm --onefile --windowed --icon=icon.ico --name ShutdownTimer shutdown_timer.py
```

The executable will be created in the `dist\` folder. (An equivalent `ShutdownTimer.spec` file is included in this repo.)

## 🎛️ How to Use

1. **Set the time** — use the `+` / `−` buttons on the Hours and Minutes cards, scroll over a card, or tap a quick preset chip (15 min / 30 min / 1 hour / 2 hours).
2. **Press `Start timer`** — the status changes to *Running*, the ring starts draining, and you'll see the exact clock time your PC will shut down.
3. **Changed your mind?** Press `Cancel` to abort — Windows will confirm the shutdown was cancelled.

> ⚠️ **Warning:** When the timer reaches zero, Windows shuts down immediately. Save your work before starting a timer!

## ⚙️ How It Works

The app delegates the actual shutdown to Windows' built-in `shutdown` command:

| Action | Command |
| --- | --- |
| Schedule shutdown | `shutdown /s /t <seconds>` |
| Cancel shutdown | `shutdown /a` |

The countdown ring, clock display, and status pill are updated by the app itself every 200&nbsp;ms using `time.time()` against the scheduled end time, so the display stays accurate even if the window is idle.

## 🗂️ Project Structure

```
shutdown-timer/
├── shutdown_timer.py    # The entire app (UI + timer logic)
├── icon.ico             # App icon used for the executable
├── ShutdownTimer.spec   # PyInstaller build configuration
├── screenshot.png       # Screenshot shown above
├── requirements.txt     # Python dependencies
└── README.md
```

## 🛠️ Tech Stack

| Component | Technology |
| --- | --- |
| Language | Python 3 |
| GUI | Tkinter (built-in) with a fully custom-drawn `Canvas` interface |
| Rendering | Pillow (PIL) — supersampled, anti-aliased graphics |
| Shutdown control | Windows `shutdown.exe` via `subprocess` |
| Packaging | PyInstaller |

## 📝 Notes

- **Closing the app does not cancel the shutdown.** Once started, Windows itself owns the countdown. Press `Cancel` *inside the app* before closing it if you want to abort.
- Starting a new timer while one is running automatically replaces the previous one.
- Works on Windows 10 and 11. The shutdown command itself is part of every modern Windows version.

## 📄 License

Released under the [MIT License](LICENSE) — feel free to use, modify, and share.
