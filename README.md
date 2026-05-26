# 📰 Daily Digest

> A personal automation project that curates sports scores, news, and content every morning — delivered directly to your daily journal in the Drafts app.

---

## 📖 Table of Contents

- [What Is Daily Digest?](#what-is-daily-digest)
- [How It Works](#how-it-works)
- [Project Structure](#project-structure)
- [Tech Stack](#tech-stack)
- [Module Details](#module-details)
- [Development Status](#development-status)
- [Known Bugs & Issues](#known-bugs--issues)
- [Possible Improvements](#possible-improvements)
- [Future Directions](#future-directions)
  - [Thermal Receipt Printer](#-thermal-receipt-printer)
  - [Arduino / Raspberry Pi](#-arduino--raspberry-pi)
  - [Backend Hosting (Heroku / Cloud)](#-backend-hosting-heroku--cloud)
- [Development Journey](#development-journey)
- [Setup & Installation](#setup--installation)
- [API Reference](#api-reference)

---

## What Is Daily Digest?

**Daily Digest** is a Python automation project built to deliver a personalized morning briefing each day. It fetches real-time sports scores, schedules, and (eventually) news and YouTube content, then formats and delivers the results as a clean, emoji-rich summary appended directly to a daily journal note in the **Drafts** app on macOS.

The project is a personal learning platform — a hands-on way to build real software skills in Python, REST APIs, macOS automation, git workflows, and eventually hardware integration. Each new module adds a new data source and a new set of engineering challenges to work through.

**Example daily output (Cardinals module):**

```
Hoy:
Chicago Cubs @ St. Louis Cardinals
@ 13:15 Fly High RedBirds🙌🏾

Ayer:
Seattle Mariners @ St. Louis Cardinals
Final: 9-11 That's A RedBird Winner!♥️🙌🏾

🔥Top Performances:
1: Nolan Arenado, RBI: 3, H: 2, AB: 4, R: 1, HR: 1, SO: 0, TB: 5
2: Paul Goldschmidt, RBI: 2, H: 3, AB: 5, R: 2, HR: 0, SO: 1, TB: 4
3: Tommy Edman, RBI: 1, H: 2, AB: 4, R: 1, HR: 0, SO: 0, TB: 2
SP: Miles Mikolas, IP: 7.0, H: 6, KO: 8, BB: 1, HR: 0, P: 102, S: 68, B: 34, W: 1, L: 0
```

---

## How It Works

The full automation pipeline:

```
                     ┌─────────────────────────┐
                     │   macOS Shortcut (0700)  │
                     └────────────┬────────────┘
                                  │
              ┌───────────────────┼───────────────────┐
              ▼                                       ▼
   ┌─────────────────────┐               ┌─────────────────────────┐
   │  Drafts Action      │               │     cron job (0700)     │
   │  (creates daily     │               │   runs main.py via      │
   │   journal note)     │               │   macOS Shortcut        │
   └────────────┬────────┘               └────────────┬────────────┘
                │                                     │
                ▼                                     ▼
   ┌─────────────────────┐               ┌─────────────────────────┐
   │  Drafts daily note  │◄──────────────│      main.py            │
   │  with UUID stored   │  appends via  │  orchestrates modules   │
   │  in uuid.txt        │  URL scheme   └────────────┬────────────┘
   └─────────────────────┘                            │
                                         ┌────────────▼────────────┐
                                         │   Data Fetch Modules    │
                                         │  ┌──────────────────┐   │
                                         │  │ Cardinals_fetch  │   │
                                         │  │ Arsenal_fetch    │   │
                                         │  │ youtube_fetch    │   │
                                         │  │ news_fetch       │   │
                                         │  │ live_update      │   │
                                         │  └──────────────────┘   │
                                         └─────────────────────────┘
```

1. At **7:00 AM**, a macOS cron job fires a Shortcut
2. The Shortcut runs a **Drafts JavaScript action** that creates (or finds) today's journal note
3. The Shortcut then runs **`main.py`**
4. `main.py` calls each fetch module in sequence, collecting formatted strings
5. The result is passed to `drafts_send.py`, which uses Drafts' **URL callback scheme** to append the content to today's journal note

---

## Project Structure

```
Daily-Digest/
│
├── main.py                    # Entry point — orchestrates all modules
│
├── modules/
│   ├── Cardinals_fetch.py     # ✅ Complete — MLB game results & box scores
│   ├── Arsenal_fetch.py       # 🔄 In Progress — Premier League fixture data
│   ├── drafts_send.py         # ✅ Complete — Sends output to Drafts app
│   ├── live_update.py         # 📋 Planned — Real-time score tracking
│   ├── news_fetch.py          # 📋 Planned — RSS/news aggregation
│   └── youtube_fetch.py       # 📋 Planned — YouTube channel/video fetching
│
├── docs/
│   ├── API Info.md            # API request patterns and endpoint examples
│   ├── Full_workflow_Notes.md # Complete walkthrough of first module build
│   ├── Computer_workings.md   # macOS architecture and terminal fundamentals
│   ├── Questions for Claude.md # Feature ideas and integration questions
│   └── info_cheat_sheet_git_zsh_.md # Git/Zsh command reference
│
├── requirements.txt           # Python dependencies
├── .gitignore                 # Excludes .env, .venv, __pycache__, etc.
├── .vscode/settings.json      # VS Code workspace settings
└── Daily-Digest.code-workspace # VS Code workspace config
```

---

## Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| Language | Python 3 | Core scripting language |
| HTTP Client | `requests` | API calls to MLB, football-data, etc. |
| Date/Time | `datetime`, `zoneinfo` | Date math and timezone conversion (UTC → EST) |
| URL Encoding | `urllib.parse` | Encode text for Drafts URL callback |
| System Call | `subprocess` | Open macOS URL scheme via shell |
| Automation | cron + macOS Shortcuts | Scheduled daily execution at 07:00 |
| Journal App | Drafts (macOS/iOS) | Destination for daily digest output |
| APIs | MLB StatsAPI, football-data.org | Sports data sources |
| Version Control | Git + GitHub | Source control, feature branches, PR workflow |
| IDE | VS Code | Development environment with AI assistance |

---

## Module Details

### ✅ `modules/Cardinals_fetch.py` — St. Louis Cardinals MLB Tracker

**Status:** Complete and in production.

Fetches yesterday's Cardinals game result and today's scheduled game using the free MLB StatsAPI.

**What it fetches:**
- Yesterday's final score, opponent, and win/loss result
- Top 3 Cardinals batters sorted by RBI, then hits (name, RBI, H, AB, R, HR, SO, TB)
- Starting pitcher line: IP, Hits, Strikeouts, Walks, Home Runs, Pitch Count, Strikes, Balls, W/L
- Today's game: opponent, game time (UTC → EST converted), current status

**Game states handled:**
- `Final` — shows final score with win/loss message
- `In Progress` — shows live score with custom message
- `Pre-Game` / `Scheduled` — shows game time with hype message
- `Postponed` — shows postponed status
- `Rained Out` — shows rain message

**APIs used:**
```
GET https://statsapi.mlb.com/api/v1/schedule?teamId=138&sportId=1&gameType=R&season={year}&date={date}
GET https://statsapi.mlb.com/api/v1/game/{gamePk}/boxscore
```

No API key required — MLB StatsAPI is publicly free.

---

### 🔄 `modules/Arsenal_fetch.py` — Arsenal FC Premier League Tracker

**Status:** Started but broken — has a typo bug (`date.tpday()` should be `date.today()`) and is missing most of its implementation. The API endpoint and function stub are in place but no parsing logic exists yet.

**Intended behavior:**
- Fetch Arsenal's last result and next fixture from `football-data.org` API
- Format similarly to Cardinals_fetch output

**API:**
```
GET https://api.football-data.org/v4/teams/57/matches?limit=5
```
This API requires a free API key (set via `.env`).

---

### ✅ `modules/drafts_send.py` — Drafts App Integration

**Status:** Complete and working.

Reads the UUID of the current daily Drafts note from a local file, then uses the Drafts URL callback scheme to append content to it.

```python
drafts5://x-callback-url/append?uuid={uuid}&text={encoded_content}
```

The UUID file is written by a Drafts JavaScript action that runs before `main.py`. This ties the Python output directly to the correct Drafts note.

---

### 📋 `modules/news_fetch.py` — News Aggregator

**Status:** Empty placeholder file.

**Planned behavior:**
- Fetch headlines from RSS feeds or a news API
- Filter by topic (e.g., tech, sports, world news)
- Format as a short bulleted list for the daily note

**Possible sources:** NewsAPI.org, RSS feeds (BBC, AP, etc.), Google News RSS

---

### 📋 `modules/youtube_fetch.py` — YouTube Content Tracker

**Status:** Empty placeholder file.

**Planned behavior:**
- Use YouTube Data API v3 to check subscribed channels for new videos posted since yesterday
- List new uploads from a curated set of channels
- Include video title, channel name, and URL

---

### 📋 `modules/live_update.py` — Live Score Updater

**Status:** Empty placeholder file.

**Planned behavior:**
- Poll MLB and/or other sports APIs during live games
- Could be triggered separately from the morning cron job
- Intended for real-time score tracking during a game (e.g., run every 15 minutes while a game is in progress)

---

### ✅ `main.py` — Orchestrator

**Status:** Working with Cardinals module. Other modules are commented out pending their completion.

```python
from modules.Cardinals_fetch import get_STL_Cardinals_update
# from modules.youtube_fetch import ...
# from modules.Arsenal_fetch import ...
# from modules.news_fetch import ...
from modules.drafts_send import get_draft_uuid, send_to_drafts

result = get_STL_Cardinals_update()
send_to_drafts(result)
```

The design: each module returns a formatted string → `main.py` concatenates them all → `send_to_drafts()` appends the full block to the daily note.

---

## Development Status

### ✅ Done

- [x] Project architecture and module structure
- [x] Git repository with feature branch workflow
- [x] Cardinals MLB game result fetching (yesterday's final score)
- [x] Cardinals box score parsing (top 3 batters + starting pitcher line)
- [x] Today's Cardinals game schedule and live score tracking
- [x] Timezone conversion (UTC → US/Eastern)
- [x] Game status detection (Final, In Progress, Scheduled, Postponed, Rained Out)
- [x] Emoji-enhanced output formatting
- [x] `drafts_send.py` — appending output to a Drafts note via URL scheme
- [x] Integration with Drafts daily note via UUID file
- [x] Automated daily execution at 07:00 via cron + macOS Shortcuts
- [x] `.gitignore` for secrets and virtual environments
- [x] Documentation files in `/docs` folder

### 🔄 In Progress

- [ ] `Arsenal_fetch.py` — fix typo bug, implement match parsing, format output
- [ ] Handling postponed games in yesterday's result (top performers shouldn't render for postponed games)

### 📋 Planned

- [ ] `news_fetch.py` — RSS or NewsAPI headline aggregation
- [ ] `youtube_fetch.py` — YouTube Data API v3 new video tracking
- [ ] `live_update.py` — polling loop for real-time score updates during games
- [ ] Consolidate all module outputs into a single clean daily digest block
- [ ] Add `.env` support for storing API keys securely (Arsenal, YouTube, News APIs)
- [ ] `requirements.txt` — properly pin all dependencies
- [ ] Error handling and graceful fallbacks across all modules
- [ ] Unit tests for each module

---

## Known Bugs & Issues

| File | Issue | Fix |
|---|---|---|
| `Arsenal_fetch.py:8` | `date.tpday()` — typo, method doesn't exist | Change to `date.today()` |
| `Arsenal_fetch.py` | `print(get_Arsenal_update)` prints function object, not output | Change to `print(get_Arsenal_update())` |
| `Arsenal_fetch.py` | No parsing or output logic implemented | Implement match data extraction |
| `Cardinals_fetch.py` | Postponed games still generate a top performers section | Add status check before generating batter stats |
| `Cardinals_fetch.py:191` | `print(get_STL_Cardinals_update())` left at module level | Remove — runs on import, breaks `main.py` |
| `drafts_send.py` | UUID file path is hardcoded to a specific macOS username | Make path configurable via `.env` or config file |

---

## Possible Improvements

### Code Quality
- **Environment variables**: Move hardcoded paths and API keys to a `.env` file loaded with `python-dotenv`
- **Logging**: Replace debug `print()` statements with Python's `logging` module (INFO/DEBUG/ERROR levels)
- **Error handling**: Wrap all API calls in `try/except` blocks with meaningful fallback messages so one failing module doesn't crash the whole digest
- **Config file**: A `config.json` or `config.py` for team IDs, timezone preferences, and channel lists — makes the project easy to adapt for any team or city
- **Type hints**: Add Python type annotations throughout for readability and IDE support
- **Unit tests**: Write `pytest` tests for each module using mocked API responses

### Features
- **Multiple teams**: The Cardinals module is a template — adding teams (Bears, Blues, City SC) is straightforward
- **Weather module**: Morning weather forecast using OpenWeatherMap API — fits naturally into a daily briefing
- **Wordle/puzzle streak tracker**: Fun addition — fetch today's Wordle word or check streak
- **Spotify "Now Trending"**: Fetch your top songs or a recommended playlist using Spotify API
- **Customizable sections**: A toggle system to enable/disable modules per day (e.g., skip Arsenal on non-match weeks)
- **Rich formatting**: Markdown tables for box scores, headers per section, horizontal rules between modules

### Automation
- **iOS delivery**: Route the digest to an iOS Drafts note via Shortcuts automation so it's readable on iPhone without opening a Mac
- **Push notification**: Trigger a macOS notification or iOS push when the digest is ready
- **Retry logic**: If the cron job fails (e.g., no internet at 07:00), have a fallback retry at 07:15

---

## Future Directions

### 🖨️ Thermal Receipt Printer

One of the most satisfying ways to receive a daily digest is as a **physical printout** — no screen, no notifications, just a slip of paper waiting for you in the morning.

**Hardware:** A thermal receipt printer (e.g., Adafruit Mini Thermal Printer, EPSON TM-T88, or any ESC/POS-compatible printer) connected via USB or serial.

**How it would work:**
1. After `main.py` builds the digest string, pass it to a `printer_send.py` module
2. Use a library like [`python-escpos`](https://github.com/python-escpos/python-escpos) to format and send to the printer
3. The printer spits out a receipt-style morning briefing

**Example additions:**
```python
# modules/printer_send.py
from escpos.printer import Usb

def print_digest(content: str):
    p = Usb(0x04b8, 0x0202)  # vendor/product IDs vary by printer
    p.set(align='center', bold=True)
    p.text("📰 DAILY DIGEST\n")
    p.set(align='left', bold=False)
    p.text(content)
    p.cut()
```

**Considerations:**
- Thermal paper has no color — emoji won't render, so a `--print` flag could strip emoji and apply ASCII formatting
- Paper width is typically 58mm or 80mm, so line wrapping logic is needed
- A Raspberry Pi (below) makes this fully standalone — no laptop needed

---

### 🔌 Arduino / Raspberry Pi

Taking the project **off the laptop entirely** and running it on dedicated hardware opens up exciting possibilities.

#### Raspberry Pi (recommended path)

A Raspberry Pi (Zero W, 3B+, or 4) can run this project 24/7 at very low power cost.

**Setup:**
1. Clone the repo onto the Pi
2. Install Python 3 and dependencies (`pip install requests python-escpos`)
3. Set up crontab on the Pi (`crontab -e`) to run `main.py` at 07:00 daily
4. Attach a thermal printer via USB or GPIO
5. Connect the Pi to your home Wi-Fi

**Benefits:**
- Always on — no need to leave a laptop running
- Can run the thermal printer directly
- Can host a tiny local web server to serve the digest as a web page on your home network
- `live_update.py` can poll every 15 minutes during game hours without draining a laptop battery

**Pi-specific additions:**
- **E-ink display**: Show today's digest on a small e-ink screen attached to the Pi — updates each morning, readable without power (like a Kindle)
- **Physical button**: Press a button to re-print the digest or fetch a live score update on demand
- **LED indicator**: A green LED means the digest ran successfully; red means an API failed

#### Arduino

Arduino is better suited for **hardware peripherals** than running the Python logic directly (Arduino doesn't run Python natively). The best role for an Arduino in this project:

- Control a buzzer or LED strip that signals "digest is ready" when triggered by the Pi via serial
- Drive a small LCD display (16x2 or 20x4) showing just the score line
- Act as a physical button controller that sends signals to the Pi

**Pi + Arduino combo:** Pi handles all the Python/API logic; Arduino handles physical I/O (lights, buzzer, buttons, small displays).

---

### ☁️ Backend Hosting (Heroku / Cloud)

Moving the digest from a local machine to a **hosted cloud environment** makes it:
- Accessible from anywhere (not just home Wi-Fi)
- More reliable (no dependency on a personal machine being on)
- Shareable — friends and family could subscribe to their own digest

#### Option 1: Heroku

Heroku's free tier (or Eco dynos) supports Python apps with scheduled tasks via the **Heroku Scheduler** add-on.

**Steps:**
1. Create a `Procfile`:
   ```
   worker: python main.py
   ```
2. Add a `runtime.txt`:
   ```
   python-3.12.x
   ```
3. Store API keys and config as **Heroku Config Vars** (environment variables) — never in the repo
4. Use **Heroku Scheduler** to run `python main.py` daily at 07:00 EST
5. Instead of appending to Drafts (macOS-only), output could be:
   - Sent via **email** (using SendGrid or Mailgun — both have free tiers)
   - Posted to a **Discord webhook** for a personal server
   - Pushed to a **Telegram bot**
   - Stored in a **database** (Heroku Postgres) for a web dashboard

**Delivery layer swap:** Replace `drafts_send.py` with a `notify.py` that supports multiple channels:
```python
# modules/notify.py
def send_email(content):      # via SendGrid
def send_discord(content):    # via webhook
def send_telegram(content):   # via bot API
def send_sms(content):        # via Twilio
```

#### Option 2: Other Cloud Platforms

| Platform | Approach | Cost |
|---|---|---|
| **Railway** | Deploy Python app, use cron schedule | Free tier available |
| **Render** | Cron jobs as a service, easy GitHub deploy | Free tier available |
| **AWS Lambda** | Trigger via EventBridge rule at 07:00 | Extremely cheap / free tier |
| **GitHub Actions** | Scheduled workflow (`schedule:` trigger) runs Python | Free for public repos |
| **PythonAnywhere** | Beginner-friendly, scheduled tasks built in | Free tier available |

#### GitHub Actions approach (simplest cloud option)

Add a `.github/workflows/daily_digest.yml`:

```yaml
name: Daily Digest

on:
  schedule:
    - cron: '0 12 * * *'  # 07:00 EST = 12:00 UTC

jobs:
  run-digest:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      - run: pip install -r requirements.txt
      - run: python main.py
        env:
          FOOTBALL_API_KEY: ${{ secrets.FOOTBALL_API_KEY }}
          YOUTUBE_API_KEY: ${{ secrets.YOUTUBE_API_KEY }}
```

This runs the digest daily in the cloud with zero infrastructure to manage. Output would need to be redirected (email, Discord, etc.) since Drafts is macOS-only.

---

## Development Journey

This project started as a way to learn Python, APIs, and macOS automation from scratch. Below is a summary of the development milestones:

| Commit | Milestone |
|---|---|
| Initial setup | Project structure, `.gitignore`, virtual environment |
| `a0f358d` | First API experiments — understanding JSON responses |
| `9995bab` | Live score tracking during games (ran it in the 7th and 9th inning) |
| `f7dbeb6` | Box score complete with pitcher data |
| `f67305e` | Copilot-assisted refinements to box score |
| `b81115e` | First working Drafts integration — game data flowing to the app |
| `d265118` | Full automation: cron job + Shortcut + Drafts action all working together |
| `65bc21b` | Postponed game handling and rain message |
| `3d442e7` | Feature branch structure established, YouTube branch opened |
| `1ad7751` | First commit from GitHub iOS app — `test.md` |

The `/docs` folder captures the full learning process — from understanding what an HTTP request is, to macOS terminal fundamentals, to git workflows. It's a living textbook built alongside the code.

---

## Setup & Installation

> **Note:** This project is currently designed for **macOS** due to its integration with the Drafts app and macOS URL schemes. Future versions will support cross-platform delivery.

### Prerequisites
- macOS (for Drafts integration)
- Python 3.10+
- [Drafts app](https://getdrafts.com/) installed
- A Drafts daily note action (see `docs/Questions for Claude.md` for the JavaScript)

### Installation

```bash
# Clone the repo
git clone https://github.com/shvzzvm/daily-digest.git
cd daily-digest

# Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Configuration

1. **Drafts UUID**: Set up the Drafts daily note action in the Drafts app. The action should write the note's UUID to:
   ```
   ~/Library/Containers/com.agiletortoise.Drafts-OSX/Data/Documents/uuid.txt
   ```

2. **API Keys** (for future modules): Create a `.env` file in the project root:
   ```
   FOOTBALL_API_KEY=your_key_here
   YOUTUBE_API_KEY=your_key_here
   NEWS_API_KEY=your_key_here
   ```

3. **Cron Job**: Schedule the digest to run daily:
   ```bash
   crontab -e
   # Add:
   0 7 * * * /path/to/.venv/bin/python /path/to/Daily-Digest/main.py
   ```

### Running Manually

```bash
python main.py
```

---

## API Reference

| API | Endpoint | Auth | Used For |
|---|---|---|---|
| MLB StatsAPI | `statsapi.mlb.com/api/v1/` | None (free/public) | Cardinals schedule, scores, box scores |
| MLB StatsAPI | `/api/v1/game/{id}/boxscore` | None | Player batting and pitching stats |
| football-data.org | `api.football-data.org/v4/` | Free API key | Arsenal fixtures (planned) |
| YouTube Data API v3 | `www.googleapis.com/youtube/v3/` | Google API key | New video tracking (planned) |
| NewsAPI | `newsapi.org/v2/` | Free API key | Headlines (planned) |

### Key Team/League IDs

| Entity | ID | API |
|---|---|---|
| St. Louis Cardinals | `teamId: 138` | MLB StatsAPI |
| Arsenal FC | `team: 57` | football-data.org |
| MLB Regular Season | `gameType: R`, `sportId: 1` | MLB StatsAPI |

---

*Built with curiosity, caffeine, and a lot of `print()` statements.*
