import telebot
import math
import os

# Получаем токен из переменной окружения
TOKEN = os.getenv("8541729353:AAGq0S-IbpXJeTLOlBDJ1OzmixuZC3QxRtI")

# Проверка (очень помогает при ошибках)
if TOKEN is None:
    print("ОШИБКА: TOKEN не найден!")
    exit()

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "Привет! Я решаю квадратные уравнения.\nВведи коэффициенты a b c"
    )

@bot.message_handler(func=lambda message: True)
def solve(message):
    try:
        a, b, c = map(float, message.text.split())

        if a == 0:
            bot.send_message(message.chat.id, "Ошибка: a не может быть 0")
            return

        d = b**2 - 4*a*c

        if d > 0:
            x1 = (-b + math.sqrt(d)) / (2*a)
            x2 = (-b - math.sqrt(d)) / (2*a)
            bot.send_message(message.chat.id, f"x1 = {x1}, x2 = {x2}")
        elif d == 0:
            x = -b / (2*a)
            bot.send_message(message.chat.id, f"x = {x}")
        else:
            bot.send_message(message.chat.id, "Корней нет")

    except:
        bot.send_message(message.chat.id, "Ошибка. Введи 3 числа через пробел")

print("Бот запущен...")
bot.polling(none_stop=True)