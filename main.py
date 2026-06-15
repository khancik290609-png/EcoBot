import telebot
from dotenv import load_dotenv
import os
import requests
from bs4 import BeautifulSoup

load_dotenv()

API_TOKEN=os.environ["TOKEN"]

bot=telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=["search"])
def search_eco(message):
    response = requests.get("https://google.com/search?q=ecology")
    bs = BeautifulSoup(response.text, "lxml")
    links = bs.find_all("a")
    urls = map(lambda a: a.get("href"), links)
    bot.send_message(message.chat.id,
                     "\n".join(urls))
    
print("bot is ready")
bot.infinity_polling()