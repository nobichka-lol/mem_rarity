import telebot
import os
import random

bot = telebot.TeleBot(".")

mems= [
    "mem1.jpg" , "mem1.jpg", "mem1.jpg",   
    "mem2.jpg", "mem2.jpg",               
    "mem3.jpg"           
]

@bot.message_handler(commands=['mem'])
def send_mem(message):
    img = random.choice(os.listdir("images"))
    with open(f'images/{img}', 'rb') as f:  
        bot.send_photo(message.chat.id, f)  

@bot.message_handler(commands=['start'])
def send_mem(message):
    bot.send_message(message.chat.id, "напиши /mem")

bot.polling()
