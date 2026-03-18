import nest_asyncio
nest_asyncio.apply()

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes, ConversationHandler

BOT_TOKEN = "8771069220:AAGWtUiYNNCl62_G6hccUdWtPO0q3jIhcwU"
ADMIN_ID = 5523976168  # ← your Telegram user ID

# مراحل إدخال الإشارة
PAIR, DIRECTION, ENTRY, SL, TP1, TP2, TP3 = range(7)

# ===== START COMMAND =====
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📊 Free Signals", url="https://t.me/D_Trading_Signals")],
        [InlineKeyboardButton("💎 Join VIP", callback_data="vip")],
        [InlineKeyboardButton("📞 Contact Admin", callback_data="contact")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "🚀 Welcome to Trade Vanta Signals\n\nChoose an option below:",
        reply_markup=reply_markup
    )

# ===== BUTTON HANDLER =====
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "vip":
        await query.message.reply_text(
            "💎 VIP Access\n\n"
            "Get premium signals daily.\n\n"
            "Payment: USDT (TRC20)\n"
            "Address: TVankQfjMifD6m5v3N4vwjhaivMLe3McQQ\n\n"
            "After payment, send proof to admin."
        )

    elif query.data == "contact":
        await query.message.reply_text(
            "📞 Contact Admin:\n@yourusername"
        )

# ===== SIGNAL FLOW (ADMIN ONLY) =====
async def signal_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.from_user.id != ADMIN_ID:
        return

    await update.message.reply_text("Enter Pair (e.g BTC/USDT):")
    return PAIR

async def pair(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["pair"] = update.message.text
    await update.message.reply_text("LONG or SHORT?")
    return DIRECTION

async def direction(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["direction"] = update.message.text
    await update.message.reply_text("Entry price:")
    return ENTRY

async def entry(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["entry"] = update.message.text
    await update.message.reply_text("Stop Loss:")
    return SL

async def sl(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["sl"] = update.message.text
    await update.message.reply_text("TP1:")
    return TP1

async def tp1(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["tp1"] = update.message.text
    await update.message.reply_text("TP2:")
    return TP2

async def tp2(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["tp2"] = update.message.text
    await update.message.reply_text("TP3:")
    return TP3

async def tp3(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["tp3"] = update.message.text

    data = context.user_data

    message = f"""
🚨 TRADE SIGNAL

Pair: {data['pair']}
Type: {data['direction']}

Entry: {data['entry']}
Stop Loss: {data['sl']}

🎯 Take Profit:
TP1: {data['tp1']}
TP2: {data['tp2']}
TP3: {data['tp3']}

⚡ Trade Smart. Manage Risk.
"""

    await update.message.reply_text("✅ Signal Sent!")

    # SEND TO CHANNEL
    await context.bot.send_message(
        chat_id="@D_Trading_Signals",  # ← your channel username
        text=message
    )

    return ConversationHandler.END

# ===== MAIN =====
app = ApplicationBuilder().token(BOT_TOKEN).build()

conv_handler = ConversationHandler(
    entry_points=[CommandHandler("signal", signal_start)],
    states={
        PAIR: [MessageHandler(filters.TEXT & ~filters.COMMAND, pair)],
        DIRECTION: [MessageHandler(filters.TEXT & ~filters.COMMAND, direction)],
        ENTRY: [MessageHandler(filters.TEXT & ~filters.COMMAND, entry)],
        SL: [MessageHandler(filters.TEXT & ~filters.COMMAND, sl)],
        TP1: [MessageHandler(filters.TEXT & ~filters.COMMAND, tp1)],
        TP2: [MessageHandler(filters.TEXT & ~filters.COMMAND, tp2)],
        TP3: [MessageHandler(filters.TEXT & ~filters.COMMAND, tp3)],
    },
    fallbacks=[]
)

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button_handler))
app.add_handler(conv_handler)

print("Bot is running...")
app.run_polling()
