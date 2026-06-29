import os
import telebot
import google.generativeai as genai

BOT_TOKEN = os.getenv("BOT_TOKEN")
GEMINI_KEY = os.getenv("GEMINI_KEY")

bot = telebot.TeleBot(BOT_TOKEN)

genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel("gemini-pro")

@bot.message_handler(func=lambda message: True)
def chat(message):
    response = model.generate_content(message.text)
    bot.reply_to(message, response.text)

bot.polling()
