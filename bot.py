import telebot

# حط التوكن اللي أخدته من BotFather هنا
TOKEN = "7880899558:AAEU01SLiB9-2uZJ5wV-XIdGtEQslM6l0VM"
bot = telebot.TeleBot(TOKEN)

# الردود التلقائية
responses = {
    "السلام عليكم": "وعليكم السلام ورحمة الله وبركاته",
    "ازيك": "الحمد لله، وانت عامل ايه؟ ",
    "صباح الخير": "صباح النور ️",
    "NR": "نعم"
}

# دالة استقبال الرسائل
@bot.message_handler(func=lambda message: True)
def reply(message):
    text = message.text.strip()
    if text in responses:
        bot.reply_to(message, responses[text])
        
# تشغيل البوت
print("🤖 البوت شغال...")
bot.infinity_polling()
