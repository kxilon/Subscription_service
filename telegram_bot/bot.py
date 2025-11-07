import json
import os
import threading

import redis
import telebot

from db import Session
from models import CustomUser

BOT_TOKEN = os.getenv("TELEGRAM_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)
redis_host = os.getenv("REDIS_HOST")
redis_port = int(os.getenv("REDIS_PORT"))

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Напишите свой номер телефона в формате +79998887766")
    bot.register_next_step_handler(message, save_user)


def save_user(message):
    phone = message.text.strip()
    tg_id = message.chat.id

    session = Session()

    user = session.query(CustomUser).filter(CustomUser.phone == phone).first()

    if not user:
        bot.send_message(message.chat.id, "Пользователь с таким телефоном не найден")
        session.close()
        return

    user.telegram_id = tg_id
    session.commit()
    session.close()

    bot.send_message(message.chat.id, "✅ Вы успешно зарегистрированы!")



def redis_listener():
    r = redis.Redis(host=redis_host, port=redis_port, decode_responses=True)
    pubsub = r.pubsub()
    pubsub.subscribe("new_orders")

    for message in pubsub.listen():
        if message["type"] != "message":
            continue
        try:
            data = json.loads(message["data"])
            user_id = data.get("user_id")
            text = data.get("text")

            session = Session()
            user = session.query(CustomUser).filter(CustomUser.id == user_id).first()

            if not user or not user.telegram_id:
                continue

            bot.send_message(user.telegram_id, text)

        except Exception as e:
            print(f"⚠️ Ошибка при обработке сообщения из Redis: {e}")


if __name__ == "__main__":
    redis_thread = threading.Thread(target=redis_listener, daemon=True)
    redis_thread.start()

    bot.polling(none_stop=True)







