# discord-fantasy-basketball-bot

A Discord bot for a custom NBA fantasy league, with standings, team breakdowns, and projections. You can run it on your own computer.

## Before you start

- Install Python 3.13 and have a Discord account.
- Download this repository using **Code > Download ZIP** on GitHub and extract it, or clone it using the URL under **Code**.
- Open a terminal in the extracted/cloned folder containing `bot.py` and `requirements.txt`.
- Each person running an independent copy should create their own Discord application and token. Share the repository, not your token or `.env` file.

## 1. Create and install your Discord app

1. Open the [Discord Developer Portal](https://discord.com/developers/applications) and create an application.
2. On its **Bot** page, generate/copy the bot token. Use the bot token, not the application ID or client secret. This bot does not require privileged intents.
3. On **Installation**, enable **User Install**. Under the default settings for User Install, select the `applications.commands` scope.
4. Select the **Discord Provided Link**, open it, and install the app to your Discord account.

The commands in this repository are configured for user installation, with use in server channels and private channels with other users. DMs with the bot itself are disabled. Each person who wants to use a hosted copy should install that app to their account. See [Discord's setup guide](https://docs.discord.com/developers/quick-start/getting-started) for the portal settings.

## 2. Install dependencies

### Windows PowerShell

Run these commands from the repository folder:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Using the virtual environment's Python directly avoids PowerShell activation-policy issues. If `py` is unavailable, use `python -m venv .venv` after checking that `python --version` reports Python 3.13.

### macOS / Linux

```bash
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

## 3. Configure your token

Create a file named `.env` beside `bot.py` with this content, replacing the placeholder with your own bot token:

```dotenv
DISCORD_TOKEN=your_bot_token_here
```

Make sure the filename is `.env`, not `.env.txt`. It is already excluded by `.gitignore`. Never commit it, include it in a shared ZIP, or paste the token into chat. If a token is exposed, reset it in the Developer Portal and update your local file.

## 4. Run the bot

Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe .\bot.py
```

macOS / Linux:

```bash
.venv/bin/python bot.py
```

If you already activated `.venv`, you can use `python bot.py` on either platform.

Successful startup should print your bot's name and:

```text
Synced commands: ['ping', 'standings', 'breakdown', 'projected', 'projected_breakdown']
```

Try `/ping` in a server channel where you can use apps. It should reply `Pong!`. Startup and `/ping` do not confirm access to basketball data.

Keep the terminal open and the computer awake with an internet connection. Press **Ctrl+C** to stop. To start again, run the same command from the repository folder; you do not need to recreate the environment or reinstall dependencies each time. No public website, port forwarding, or inbound HTTP endpoint is needed: the bot connects to Discord's Gateway.

Run only one copy per bot token. If moving an existing bot from Railway to your computer, stop its Railway service before running the local copy. Other users can use your app while your process is running; sharing the code alone does not keep a bot online.

## Commands

| Command | Purpose |
| --- | --- |
| `/ping` | Check the Discord connection without fetching basketball data. |
| `/standings` | Show the fantasy leaderboard. |
| `/breakdown player:` | Select an owner and show their teams' scoring. |
| `/projected` | Show projected fantasy standings. |
| `/projected_breakdown player:` | Select an owner and show projected team scoring. |

The league owners and NBA team assignments are defined in `teams.py`; scoring rules are in `scoring.py`. The Cup lookup in `nba.py` uses a fixed date, so review it before using another season. Restart the bot after changing configuration in the Python files.

## Troubleshooting

- **Missing module:** install `requirements.txt` using the same virtual environment's Python that runs the bot.
- **Invalid or missing token:** check the `.env` filename/location and use the token from the app's Bot page. An existing `DISCORD_TOKEN` environment variable takes precedence over `.env`.
- **Commands missing:** check the printed command list, install the correct app to your account, and refresh Discord's command picker. Check that the channel permits app commands.
- **ESPN 403 / NBA data unavailable:** the data request was refused. Running locally is not a guaranteed fix or authorization to access the feed. Seek provider permission or use an authorized source; changing Discord settings will not fix that response.
- **Discord `10062: Unknown interaction`:** Discord could not accept the command acknowledgment, possibly because it arrived too late. Try a fresh command after startup and check for duplicate running copies or connection delays. This is separate from an ESPN 403.
