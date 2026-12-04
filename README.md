# BUAS55

BUAS55 is a Telegram utility bot for exploring table tennis history and knowledge.

## Features

- History and origins of table tennis
- Legendary player profiles
- Major championships
- Records and notable achievements
- Rules and general knowledge
- Random table tennis facts
- Inline-button navigation

## Requirements

- Python 3.10 or newer
- A Telegram bot token from BotFather

No external sports API, database, or additional API key is required. The bot's educational content is stored in `bot.py`.

## Run locally

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Set the bot token as an environment variable named `BOT_TOKEN`.

   Linux/macOS:

   ```bash
   export BOT_TOKEN="YOUR_TELEGRAM_BOT_TOKEN"
   python bot.py
   ```

   Windows PowerShell:

   ```powershell
   $env:BOT_TOKEN="YOUR_TELEGRAM_BOT_TOKEN"
   python bot.py
   ```

## Deploy on Render

Create a new **Background Worker** and connect this repository.

- Runtime: Python
- Build command: `pip install -r requirements.txt`
- Start command: `python bot.py`
- Environment variable: `BOT_TOKEN` = your Telegram bot token

Do not put the bot token in the source code or commit it to GitHub.

## Telegram commands

- `/start` — Open the main menu
- `/help` — Show usage instructions
