# 🤖 Poki Premium Bot

A ready-to-deploy Telegram bot using Python, FastAPI and python-telegram-bot.

## Features

- /start
- /help
- /menu
- /profile
- /status
- /info
- /about
- /ping
- /id
- /rules
- /owner
- /support
- /settings
- /cancel
- Automatic BotFather command registration
- HTTPS webhook endpoint
- Webhook secret verification
- Health-check endpoint
- Built-in privacy-policy page at `/privacy`

## Deploy without Termux

### Render

1. Create a GitHub repository and upload all files from this project.
2. Create a new Web Service on Render and connect the repository.
3. Render can use `render.yaml` automatically, or use:
   - Build command: `pip install -r requirements.txt`
   - Start command: `uvicorn bot:app --host 0.0.0.0 --port $PORT`
4. Add these environment variables:
   - `BOT_TOKEN` = your token from BotFather
   - `WEBHOOK_SECRET` = a random secret (letters/numbers/_/- only)
   - `PUBLIC_URL` = your Render HTTPS URL, e.g. `https://your-service.onrender.com`
   - `OWNER_USERNAME` = `@pokiXowner`
5. Deploy. The app automatically registers the commands and sets the Telegram webhook.

## Privacy Policy

After deployment, open:

`https://YOUR-RENDER-SERVICE.onrender.com/privacy`

Use that public HTTPS URL in BotFather when it asks for the Privacy Policy.

## Security

Never publish `BOT_TOKEN` in GitHub, screenshots, or chat. If the token is ever exposed, revoke it in BotFather and create a new one.

## Notes

This project intentionally does not include payment processing, financial-account access, or credential collection.
