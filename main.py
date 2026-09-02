# main.py
import vk_api
import logging
import datetime
import random
from vk_api.longpoll import VkLongPoll, VkEventType
from vk_api.upload import VkUpload
from config import BOT_TOKEN
from keyboards.reply_kb import create_reply_keyboard
from handlers.start import start_msg
from handlers.about_bot import about_bot_msg
from handlers.dog import random_dog, search_dog
from handlers.history import get_history_hand
from database.db import db

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    handlers=[
        logging.FileHandler('bot.log', encoding='utf-8'),
        logging.StreamHandler() 
    ]
)

TOKEN = BOT_TOKEN

if not TOKEN:
    logging.error("Token not found!")
    exit(1)

logging.info("BOT STARTED")
logging.info(f"Start time: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


vk_session = vk_api.VkApi(token=TOKEN)
vk = vk_session.get_api()
upload = VkUpload(vk_session)
longpoll = VkLongPoll(vk_session)

def vk_bot(vk, longpoll):
    logging.info("Bot is ready. Waiting for messages...")
    
    for event in longpoll.listen():
        if event.type == VkEventType.MESSAGE_NEW and event.to_me:
            user_message = event.text.lower().strip()
            user_id = event.user_id
            
            logging.info(f"User {user_id}: {event.text}")
            
            db.save_message(user_id, event.text)
            
            if user_message in ["привет", "здравствуйте", "начать", "start", "/start", "hello"]:
                logging.info(f"User {user_id} command: /start")
                start_msg(vk=vk, user_id=user_id)
            
            elif user_message in ["о боте", "/about"]:
                logging.info(f"User {user_id} command: /about")
                about_bot_msg(vk=vk, user_id=user_id)
            
            elif user_message in ["фото случайной породы", "случайная собака", "/random", "рандом"]:
                logging.info(f"User {user_id} command: random_dog")
                random_dog(vk=vk, upload=upload, user_id=user_id)
            
            elif user_message.startswith("поиск ") or user_message.startswith("/search"):
                query = user_message.replace("поиск ", "").replace("/search ", "").strip()
                logging.info(f"User {user_id} search: '{query}'")
                search_dog(vk=vk, upload=upload, user_id=user_id, query=query)
            
            elif user_message in ["история", "/history"]:
                logging.info(f"User {user_id} command: history")
                
                history_messages = get_history_hand(user_id=user_id, limit=5)
                
                if not history_messages:
                    vk.messages.send(
                        user_id=user_id,
                        message="Ваша история сообщений пока пуста.",
                        keyboard=create_reply_keyboard(),
                        random_id=random.randint(1, 2**31)
                    )
                else:
                    history_text = "Ваши последние сообщения:\n\n" + "\n".join(
                        f"{i+1}. {msg}" for i, msg in enumerate(history_messages)
                    )
                    
                    vk.messages.send(
                        user_id=user_id,
                        message=history_text,
                        keyboard=create_reply_keyboard(),
                        random_id=random.randint(1, 2**31)
                    )
            
            elif user_message in ["избранное", "/favorites"]:
                logging.info(f"User {user_id} command: favorites")
                vk.messages.send(
                    user_id=user_id,
                    message="Избранное (в разработке)",
                    keyboard=create_reply_keyboard(),
                    random_id=random.randint(1, 2**31)
                )
            
            else:
                logging.info(f"User {user_id} text search: '{user_message}'")
                search_dog(vk=vk, user_id=user_id, query=user_message)

if __name__ == "__main__":
    try:
        vk_bot(vk, longpoll)
    except KeyboardInterrupt:
        logging.info("Bot stopped by user")
    except Exception as e:
        logging.error(f"Error: {e}")
        logging.exception("Error details:")
    finally:
        db.close()
        logging.info("Bot finished work")
