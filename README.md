<h1 align="center"><img src="assets/logo.png" alt="New Stock Scanner" width="800"></h1>

<p align="center">
<a href="../../releases/latest"><img src="https://img.shields.io/github/v/release/DcBexter/newstockscanner?label=Version" alt="Version"></a>
<a href="../../actions/workflows/test-backend.yml"><img src="https://img.shields.io/github/actions/workflow/status/DcBexter/newstockscanner/test-backend.yml?branch=master&amp;label=Tests" alt="Tests"></a>
<a href="../../actions/workflows/codeql.yml"><img src="https://img.shields.io/github/actions/workflow/status/DcBexter/newstockscanner/codeql.yml?branch=master&amp;label=Security" alt="Security"></a>
<a href="https://ko-fi.com/DcBexter"><img src="https://img.shields.io/badge/Ko--fi-support-FF5E5B?logo=kofi&amp;logoColor=white" alt="Ko-fi"></a>
</p>

<p align="center"><b>Finds new stock listings in Frankfurt, Hong Kong and on NASDAQ and tells you on Telegram</b><br>
Runs on your own computer or server</p>

You see all listings in the browser.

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

[Report a problem](../../issues) · [For developers](CONTRIBUTING.md) · [More software](https://dcbexter.github.io/en/)
