<h1 align="center">🌙 Shutdown Timer</h1>

<p align="center">
  <b>Pick a time. Hit Start. Walk away.</b><br>
  Your Windows PC shuts itself down — right on schedule.
</p>

<p align="center">
  <a href="https://github.com/abdelfattahaboud/shutdown-timer/releases"><img src="https://img.shields.io/github/v/release/abdelfattahaboud/shutdown-timer?color=8a64a6&label=download%20the%20app&logo=windows" alt="Latest release"></a>
  <img src="https://img.shields.io/github/downloads/abdelfattahaboud/shutdown-timer/total?color=ff8fb8" alt="Total downloads">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Platform-Windows%2010%20%2F%2011-0078D6?logo=windows&logoColor=white" alt="Windows 10/11">
  <img src="https://img.shields.io/badge/License-MIT-green" alt="MIT License">
</p>

<p align="center">
  <img src="screenshot.png" alt="Shutdown Timer app" width="330">
</p>

<p align="center"><i>A hand-drawn gradient interface with a live countdown ring — no boring default widgets.</i></p>

---

## 📖 Contents

- [✨ Features](#-features)
- [🚀 Get Started](#-get-started)
- [🎛️ How to Use](#️-how-to-use)
- [⚙️ How It Works](#️-how-it-works)
- [🛠️ Tech Stack](#️-tech-stack)
- [🗂️ Project Structure](#️-project-structure)
- [📝 Good to Know](#-good-to-know)

---

## ✨ Features

| | |
|---|---|
| ⏳ **Live countdown ring** | A gradient ring (cyan → pink) that drains smoothly as time passes |
| 🕑 **Exact shutdown clock** | Shows the precise time your PC will turn off — e.g. *“Shuts down at 11:30 PM”* |
| 🎚️ **Hours & minutes dials** | 0–99 hours, 0–59 minutes — tap `+`/`−` (hold to repeat) or scroll with the mouse wheel |
| ⚡ **One-tap presets** | `15 min` · `30 min` · `1 hour` · `2 hours` |
| 🔴 **Running indicator** | The status pill switches from *Idle* to a glowing *Running* |
| ↩️ **One-click cancel** | Changed your mind? Abort the scheduled shutdown instantly |
| ✨ **Crisp on any screen** | Fully custom-drawn, anti-aliased and HiDPI-aware interface |
| 💻 **Standalone app** | Ships as a single `ShutdownTimer.exe` — no Python needed to run it |

## 🚀 Get Started

### Option 1 — Just run it (recommended)

1. Download **`ShutdownTimer.exe`** from the [**latest release**](https://github.com/abdelfattahaboud/shutdown-timer/releases)
2. Double-click it — that's all. No installation, no dependencies.

> [!NOTE]
> Windows SmartScreen may warn on first launch because the app isn't code-signed. Click **More info → Run anyway**.

### Option 2 — Run from source

```bash
git clone https://github.com/abdelfattahaboud/shutdown-timer.git
cd shutdown-timer

pip install -r requirements.txt   # Pillow — the only dependency
python shutdown_timer.py
```

<details>
<summary><b>🔨 Build your own .exe</b></summary>

```bash
pip install pyinstaller
pyinstaller --noconfirm --onefile --windowed --icon=icon.ico --name ShutdownTimer shutdown_timer.py
```

The finished app lands in `dist\ShutdownTimer.exe`. An equivalent `ShutdownTimer.spec` is included in this repo.

</details>

## 🎛️ How to Use

1. **Set the time** — use the `+` / `−` buttons on the Hours and Minutes cards, scroll over a card, or tap a quick-preset chip.
2. **Press `Start timer`** — the pill flips to *Running*, the ring starts draining, and you'll see the exact clock time of the shutdown.
3. **Changed your mind?** Press `Cancel` — Windows confirms the shutdown was aborted.

> [!WARNING]
> When the countdown hits zero, Windows shuts down **immediately**. Save your work before starting a timer!

## ⚙️ How It Works

```mermaid
flowchart LR
    A[Pick a time] --> B[Start timer]
    B --> C["Windows: shutdown /s /t"]
    C --> D[Countdown ring drains]
    D --> E[PC shuts down]
    B -->|Cancel| F["Windows: shutdown /a"]
```

The app delegates the shutdown itself to Windows (`shutdown /s /t <seconds>` to schedule, `shutdown /a` to abort), and updates its own countdown display every 200 ms against the scheduled end time — so the ring and clock stay perfectly in sync.

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Language | 🐍 Python 3 |
| Interface | Tkinter `Canvas`, fully custom-drawn (no default widgets) |
| Rendering | Pillow — supersampled, anti-aliased graphics, HiDPI-aware |
| Shutdown control | Windows `shutdown.exe` via `subprocess` |
| Packaging | PyInstaller → single-file `.exe` |

## 🗂️ Project Structure

```text
shutdown-timer/
├── shutdown_timer.py    # The whole app — UI + timer logic
├── ShutdownTimer.spec   # PyInstaller build configuration
├── icon.ico             # App icon
├── screenshot.png       # Screenshot used in this README
├── requirements.txt     # Dependencies (Pillow)
└── README.md
```

## 📝 Good to Know

- **Closing the app does not cancel the shutdown.** Once started, Windows owns the countdown — press `Cancel` *inside the app* first if you want to abort.
- Starting a new timer while one is running automatically replaces the old one.
- Runs on Windows 10 and 11.

---

<p align="center">
  <b>Made with 🐍 Python, Tkinter & Pillow</b><br>
  <sub>Released under the <a href="LICENSE">MIT License</a> — use it, remix it, share it.</sub>
</p>
