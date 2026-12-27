# Monty

A modular Discord bot built with [discord.py](https://discordpy.readthedocs.io/en/stable/) (`2.x`), supporting both prefix (`$`) and slash (`/`) commands.

---

## Project Structure

```text
Monty/
├── assets/
│   └── monty-logo.svg   # Vector logo for the bot
├── ext/
│   ├── __init__.py
│   ├── embed.py         # Shared EmbedHandler helper
│   ├── general.py       # General utility commands (e.g. ping)
│   ├── misc.py          # Miscellaneous commands
│   └── mod.py           # Moderation commands (kick, ban, etc.)
├── main.py              # Bot entry point and cog loader
├── .env                 # Local bot token (not tracked by git)
├── .gitignore
├── LICENSE
└── README.md
```

---

## Setup Guide

### Prerequisites
- **Python 3.10+** (tested on Python 3.13)
- A Discord application & bot token from the [Discord Developer Portal](https://discord.com/developers/applications)

### 1. Enable Required Bot Intents
Because `main.py` uses `discord.Intents.all()`, enable the following **Privileged Gateway Intents** in the Discord Developer Portal under **Bot → Privileged Gateway Intents**:
- **Presence Intent**
- **Server Members Intent**
- **Message Content Intent**

### 2. Create & Activate a Virtual Environment
**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install discord.py python-dotenv
```

### 4. Configure Environment Variables
Create a `.env` file in the project root (next to `main.py`) and add your bot token:
```env
TOKEN=your_discord_bot_token_here
```

> **Note:** Never commit your `.env` file or share your bot token. `.gitignore` already excludes `.env` from version control.

### 5. Invite the Bot to Your Server
In the Discord Developer Portal under **OAuth2 → URL Generator**:
1. Select scopes: `bot` and `applications.commands`.
2. Select the permissions your bot needs (e.g. `Kick Members`, `Ban Members`, `Moderate Members`, `Send Messages`, `Embed Links`).
3. Open the generated URL to invite Monty to your server.

### 6. Run the Bot
```bash
python main.py
```
On startup, Monty loads the cogs listed in `main.py` (`ext.general`, `ext.misc`, `ext.mod`) and syncs slash commands globally.

---

## License

**All Rights Reserved.** See [LICENSE](LICENSE) for details. You may not copy, modify, distribute, or use this source code without explicit written permission from the author.
