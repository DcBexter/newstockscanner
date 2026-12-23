# New Stock Scanner

[![Version](https://img.shields.io/github/v/release/DcBexter/newstockscanner?label=Version)](../../releases/latest)
[![Tests](https://img.shields.io/github/actions/workflow/status/DcBexter/newstockscanner/test-backend.yml?branch=master&label=Tests)](../../actions/workflows/test-backend.yml)
[![Security](https://img.shields.io/github/actions/workflow/status/DcBexter/newstockscanner/codeql.yml?branch=master&label=Security)](../../actions/workflows/codeql.yml)
[![Ko-fi](https://img.shields.io/badge/Ko--fi-support-FF5E5B?logo=kofi&logoColor=white)](https://ko-fi.com/DcBexter)

**Finds new stock listings in Frankfurt, Hong Kong and on NASDAQ and tells you on Telegram**

Runs on your own computer or server. You see all listings in the browser.

## Install

You need [Docker Desktop](https://www.docker.com/products/docker-desktop/), or Docker with Compose on Linux.

1. Download the source code (ZIP) of the [latest release](../../releases/latest) and extract it.
2. Copy the file `.env.example` and name the copy `.env`.
3. For messages on Telegram, create a bot with [@BotFather](https://t.me/BotFather). Enter its token as `TELEGRAM_BOT_TOKEN` and your chat ID as `TELEGRAM_CHAT_ID` in `.env`.
4. Open a terminal in the folder and start it:

   ```sh
   docker compose pull
   docker compose up -d
   ```

5. Open [localhost](http://localhost) in your browser.

**Updates:** Download the ZIP of the new release, extract it over the files in your existing folder and run the two commands again. Keep the folder name, otherwise Docker starts with an empty database. Your `.env` file and your data are kept.

**Stop:** `docker compose down`

## Good to know

- **How often it looks:** every 60 minutes. Change `SCRAPING_INTERVAL_MINUTES` in `.env`.
- **Port 80 is taken?** Set another one as `FRONTEND_PORT` in `.env`, for example `8080`, and open `localhost:8080`.
- **Access:** There is no login. Use it only in your own network and do not open its ports to the internet.
- **Token:** Never publish your `.env` file. Anyone with the token controls your bot.
- This is not investment advice.

---

[Report a problem](../../issues) · [For developers](CONTRIBUTING.md)
