import telebot

# Telegram Bot Configuration
BOT_TOKEN = "6391306298:fFCCenAkigP0DB80Ic6iUhZhv5wRAXl1FEl"
CHAT_ID = "-1007698160441"

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Hello!")
