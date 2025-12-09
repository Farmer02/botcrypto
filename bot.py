import telebot
from telebot import types
from io import BytesIO
from config import BOT_TOKEN
bot = telebot.TeleBot(BOT_TOKEN)


# -----------------------------
# ФУНКЦИЯ ЗАГРУЗКИ ЛОКАЛЬНЫХ ФОТО
# -----------------------------
def load_image(path):
    with open(path, "rb") as f:
        file = BytesIO(f.read())
        file.name = path.split("/")[-1]
        return file


# -----------------------------
# ЗАГРУЖАЕМ ВСЕ КАРТИНКИ (все из images/)
# -----------------------------
PHOTO_MAIN      = load_image("images/photo_2025-12-06_20-01-49.jpg")
PHOTO_ABOUT     = load_image("images/photo_2025-12-06_19-21-40.jpg")
PHOTO_FUNCTIONS = load_image("images/photo_2025-12-06_19-27-36.jpg")
PHOTO_SUPPORT   = load_image("images/photo_2025-12-06_19-31-09.jpg")
PHOTO_PREMIUM   = load_image("images/photo_2025-12-06_19-37-03.jpg")
PHOTO_WEBSITE   = load_image("images/photo_2025-12-06_19-39-44.jpg")


# -----------------------------
# ГЛАВНОЕ МЕНЮ
# -----------------------------
def main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add("ℹ️ About us", "🛠 Tool functionality")
    markup.add("💬 Supports", "⭐ Premium")
    markup.add("🌐 Go to website")
    return markup


# -----------------------------
# START
# -----------------------------
@bot.message_handler(commands=['start'])
def start(message):
    text = """
🚀 Welcome to the future of airdrop hunting!  

💎 *Auto Airdrop Hunter 2025*  

😴 Works 24/7 while you sleep  
👥 589,000+ users already inside  
💰 $87M+ collected with our extension  

🔥 The biggest wave of drops is happening right now!
LayerZero S2, Berachain, Monad, Grass, Eclipse — already live

👇 Press *Show menu* to explore all features
"""

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("Show menu")

    PHOTO_MAIN.seek(0)
    bot.send_photo(message.chat.id, PHOTO_MAIN, caption=text, parse_mode='Markdown', reply_markup=markup)


# -----------------------------
# SHOW MENU
# -----------------------------
@bot.message_handler(func=lambda m: m.text == "Show menu")
def show_menu(message):
    text = "✨ *BitBlessing — Auto Airdrop Hunter 2025*\n\nChoose what you want to know:"
    PHOTO_WEBSITE.seek(0)
    bot.send_photo(message.chat.id, PHOTO_WEBSITE, caption=text, parse_mode='Markdown', reply_markup=main_menu())


# -----------------------------
# ОБРАБОТКА КНОПОК
# -----------------------------
@bot.message_handler(func=lambda m: True)
def handle_buttons(message):

    if message.text == "ℹ️ About us":
        caption = """
*👋 About BitBlessing Project*

We’re a European team of crypto developers working since 2023 🇪🇪  
95% of people miss airdrops because they hear too late.

Our system works nonstop:
• 🔎 Scans 300+ protocols/testnets  
• 🕵️‍♂️ Finds hidden airdrops 12–72h earlier  
• ✅ Wallet eligibility checker  
• 📲 Soon: auto-claim + Telegram alerts  

18,000+ people already farm smarter with BitBlessing 🌟
        """

        PHOTO_ABOUT.seek(0)
        bot.send_photo(message.chat.id, PHOTO_ABOUT, caption=caption, parse_mode='Markdown', reply_markup=main_menu())

    elif message.text == "🛠 Tool functionality":
        caption = """
*🛠 Tool Features — Live Now*

• 📅 Daily scan of 350+ protocols  
• 🔑 Instant EVM wallet eligibility  
• 🪂 LayerZero, zkSync, Starknet, Berachain, Monad, Eclipse, Grass +40  
• ⚡ Early alerts for hidden drops  
• 📊 Drop deadlines calendar  
• 🏆 Leaderboard + referrals  
• ⏳ Coming soon: Auto-claim + multi-account manager
        """

        PHOTO_FUNCTIONS.seek(0)
        bot.send_photo(message.chat.id, PHOTO_FUNCTIONS, caption=caption, parse_mode='Markdown', reply_markup=main_menu())

    elif message.text == "💬 Supports":
        caption = """
*💬 Support 24/7*

🗓 We work every day  
⏱ Average response: 3–7 minutes  

Contact us → @NathanColby  
Or create a ticket in the extension 📝
        """

        PHOTO_SUPPORT.seek(0)
        bot.send_photo(message.chat.id, PHOTO_SUPPORT, caption=caption, parse_mode='Markdown', reply_markup=main_menu())

    elif message.text == "⭐ Premium":
        caption = """
*⭐ Premium — Prices & Features*

💲 *Price:*  
• 1 month — $19.90  
• 3 months — $49  
• 6 months — $89  
• Lifetime — $299  

🚀 *Premium includes:*  
• ⏰ Early alerts 24–96h  
• 📲 Instant notifications  
• 🪂 Auto-claim  
• 👥 Multi-account manager  
• 📊 Analytics + drop simulator  
• 🏅 Priority support  
• 🎨 Exclusive theme, no ads
        """

        PHOTO_PREMIUM.seek(0)
        bot.send_photo(message.chat.id, PHOTO_PREMIUM, caption=caption, parse_mode='Markdown', reply_markup=main_menu())

    elif message.text == "🌐 Go to website":
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("Visit website 🌐", url="https://bbcrypto.cc/r/ref994670"))
        bot.send_message(message.chat.id, "BitBlessing Official Website \nJoin 18,000+ active users👉", reply_markup=markup)


print("🔥 BitBlessing Bot запущен!")
bot.infinity_polling()
