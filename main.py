import telebot
from dotenv import load_dotenv
import os
import requests
from bs4 import BeautifulSoup

load_dotenv()

API_TOKEN=os.environ["TOKEN"]

bot=telebot.TeleBot(API_TOKEN)

list = ["plastic", "metal", "organic"]
dict = {
    "plastic": "Made from plastic. Recycle",
    "metal": "Made from metal. Scrap",
    "organic": "Natural. May decompose on it's own"
}

@bot.message_handler(commands=["search"])
def search_eco(message):
    response = requests.get("https://google.com/search?q=ecology")
    bs = BeautifulSoup(response.text, "lxml")
    links = bs.find_all("a")
    urls = map(lambda a: a.get("href"), links)
    bot.send_message(message.chat.id,
                     "\n".join(urls))
    
@bot.message_handler(commands=["sort"])
def eco_sort(message):
    bot.reply_to(message, "Write in english. Check an important information twice!")
    item = message.text.split()[1]
    response = requests.get(f"https://google.com/search?q={item}")
    bs = BeautifulSoup(response.text, "html.parser")
    text = bs.get_text()

    for i in list:
        if i in text:
            bot.send_message(message.chat.id,
                             dict[i])
        else:
            bot.send_message(message.chat.id,
                             "Nothing found.")

    
print("bot is ready")
bot.infinity_polling()