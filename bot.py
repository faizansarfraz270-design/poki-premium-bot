import os
import logging
from datetime import datetime, timezone

from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from telegram import Update, BotCommand
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = os.environ.get("BOT_TOKEN", "").strip()
WEBHOOK_SECRET = os.environ.get("WEBHOOK_SECRET", "").strip()
OWNER_USERNAME = os.environ.get("OWNER_USERNAME", "@pokiXowner")
BOT_NAME = os.environ.get("BOT_NAME", "Poki Premium Bot")

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN environment variable is required.")

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger("poki-premium")

app = FastAPI(title=BOT_NAME)
telegram_app = Application.builder().token(BOT_TOKEN).build()

COMMANDS = [
    ("start", "Start the Poki Premium Bot"),
    ("help", "Show all available commands"),
    ("menu", "Open the main menu"),
    ("profile", "View your profile"),
    ("status", "Check bot status"),
    ("info", "View bot information"),
    ("about", "About Poki Premium Bot"),
    ("ping", "Check bot response"),
    ("id", "Get your Telegram ID"),
    ("rules", "View bot rules"),
    ("owner", "View bot owner"),
    ("support", "Contact support"),
    ("settings", "Open bot settings"),
    ("cancel", "Cancel current action"),
]

def menu_text() -> str:
    return (
        "🤖 <b>POKI PREMIUM BOT</b>\n\n"
        "🚀 <b>Commands</b>\n"
        "• /start — Start the bot\n"
        "• /help — Show commands\n"
        "• /menu — Open this menu\n"
        "• /profile — View your profile\n"
        "• /status — Bot status\n"
        "• /info — Bot information\n"
        "• /about — About the bot\n"
        "• /ping — Check response\n"
        "• /id — Get your Telegram ID\n"
        "• /rules — View rules\n"
        "• /owner — Owner information\n"
        "• /support — Support\n"
        "• /settings — Settings\n"
        "• /cancel — Cancel action"
    )

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    name = user.first_name if user else "there"
    await update.effective_message.reply_text(
        f"🌟 <b>Welcome, {name}!</b>\n\n"
        "🤖 Welcome to <b>Poki Premium Bot</b>.\n"
        "⚡ Fast • Smart • Premium\n\n"
        "Use /help or /menu to see what I can do.",
        parse_mode="HTML",
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(menu_text(), parse_mode="HTML")

async def menu_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(menu_text(), parse_mode="HTML")

async def profile(update: Update, context: ContextTypes.DEFAULT_TYPE):
    u = update.effective_user
    username = f"@{u.username}" if u and u.username else "Not set"
    await update.effective_message.reply_text(
        f"👤 <b>Your Profile</b>\n\n"
        f"🆔 ID: <code>{u.id}</code>\n"
        f"📛 Name: {u.full_name}\n"
        f"🔗 Username: {username}\n"
        f"💎 Bot: {BOT_NAME}",
        parse_mode="HTML",
    )

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "🟢 <b>BOT STATUS: ONLINE</b>\n\n"
        "⚡ System: Operational\n"
        "🤖 Bot engine: Active\n"
        "🔐 Webhook: Protected",
        parse_mode="HTML",
    )

async def info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        f"ℹ️ <b>{BOT_NAME}</b>\n\n"
        "A Telegram bot with a clean premium-style command system.\n"
        "Use /help to view available commands.",
        parse_mode="HTML",
    )

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        f"🤖 <b>{BOT_NAME}</b>\n"
        f"⚡ Powered by {OWNER_USERNAME} 👑\n"
        "💎 Fast • Smart • Premium\n"
        "🔥 Built for a premium experience.",
        parse_mode="HTML",
    )

async def ping(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text("🏓 <b>Pong!</b>\n🟢 Bot is online.", parse_mode="HTML")

async def user_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        f"🆔 Your Telegram ID:\n<code>{update.effective_user.id}</code>",
        parse_mode="HTML",
    )

async def rules(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "📜 <b>Bot Rules</b>\n\n"
        "1. Use the bot responsibly.\n"
        "2. Do not spam commands.\n"
        "3. Do not submit passwords, payment card details, or other sensitive information.\n"
        "4. Respect Telegram's rules and applicable laws.\n"
        "5. This bot does not provide financial advice.",
        parse_mode="HTML",
    )

async def owner(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        f"👑 <b>Bot Owner</b>\n\n{OWNER_USERNAME}",
        parse_mode="HTML",
    )

async def support(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        f"🛠️ <b>Support</b>\n\n"
        f"For help, contact the bot owner: {OWNER_USERNAME}",
        parse_mode="HTML",
    )

async def settings(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "⚙️ <b>Settings</b>\n\n"
        "There are currently no personal settings to configure.\n"
        "More options can be added later.",
        parse_mode="HTML",
    )

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.effective_message.reply_text("❌ Current action cancelled.")

async def setup_bot():
    for name, description in COMMANDS:
        # BotCommand descriptions are limited by Telegram; these are concise.
        pass
    await telegram_app.bot.set_my_commands(
        [BotCommand(name, desc[:256]) for name, desc in COMMANDS]
    )

for name, handler in [
    ("start", start), ("help", help_cmd), ("menu", menu_cmd),
    ("profile", profile), ("status", status), ("info", info),
    ("about", about), ("ping", ping), ("id", user_id),
    ("rules", rules), ("owner", owner), ("support", support),
    ("settings", settings), ("cancel", cancel),
]:
    telegram_app.add_handler(CommandHandler(name, handler))

@app.on_event("startup")
async def startup():
    await telegram_app.initialize()
    await telegram_app.start()
    await setup_bot()
    bot_info = await telegram_app.bot.get_me()
    logger.info("Bot connected as @%s", bot_info.username)

    public_url = os.environ.get("PUBLIC_URL", "").rstrip("/")
    if public_url:
        if not WEBHOOK_SECRET:
            raise RuntimeError("WEBHOOK_SECRET is required when PUBLIC_URL is set.")
        webhook_url = f"{public_url}/telegram/webhook/{WEBHOOK_SECRET}"
        await telegram_app.bot.set_webhook(
            url=webhook_url,
            secret_token=WEBHOOK_SECRET,
            drop_pending_updates=True,
            allowed_updates=Update.ALL_TYPES,
        )
        logger.info("Webhook configured: %s", webhook_url)
    else:
        logger.warning("PUBLIC_URL not set. The bot is online but no webhook was configured.")

@app.on_event("shutdown")
async def shutdown():
    await telegram_app.stop()
    await telegram_app.shutdown()

@app.get("/")
async def home():
    return {
        "name": BOT_NAME,
        "status": "online",
        "message": "Poki Premium Bot backend is running."
    }

@app.get("/health")
async def health():
    return {"ok": True, "service": "poki-premium-bot"}

@app.get("/privacy", response_class=HTMLResponse)
async def privacy():
    return Path("privacy.html").read_text(encoding="utf-8")

@app.post("/telegram/webhook/{secret}")
async def telegram_webhook(secret: str, request: Request):
    if not WEBHOOK_SECRET or secret != WEBHOOK_SECRET:
        raise HTTPException(status_code=403, detail="Forbidden")

    header_secret = request.headers.get("X-Telegram-Bot-Api-Secret-Token", "")
    if header_secret != WEBHOOK_SECRET:
        raise HTTPException(status_code=403, detail="Forbidden")

    data = await request.json()
    update = Update.de_json(data, telegram_app.bot)
    await telegram_app.process_update(update)
    return JSONResponse({"ok": True})
