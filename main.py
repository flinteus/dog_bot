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
from handlers.history import history
from database.db import save_message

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


logging.info("start bot")
logging.info(f"start time: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

vk_session = vk_api.VkApi(token=TOKEN)
vk = vk_session.get_api()
upload = VkUpload(vk_session)
longpoll = VkLongPoll(vk_session)

def vk_bot(vk, longpoll):

    create_reply_keyboard()

    for event in longpoll.listen():

        if event.type == VkEventType.MESSAGE_NEW and event.to_me:
            user_message = event.text.lower()
            user_id = event.user_id

            logging.info(f"user {user_id}: {event.text}")

            if user_message in ["привет", "здравствуйте", "начать", "start", "/start", "hello"]:
                logging.info(f"user {user_id} command: /start")
                start_msg(vk=vk, user_id=user_id)

            elif user_message == "о боте":
                logging.info(f"user {user_id} command: /help")
                about_bot_msg(vk=vk, user_id=user_id)
                
            elif user_message == "фото случайной породы":
                logging.info(f"user {user_id} command: /random")
                random_dog(vk=vk, upload=upload, user_id=user_id)

            elif user_message == "подбот породы":
                logging.info(f"user {user_id} command: /search")
                ...

            elif user_message.startswith("поиск ") or user_message.startswith("/search"):
                # "поиск хаски" или "/search хаски"
                query = user_message.replace("поиск ", "").replace("/search ", "").strip()
                logging.info(f"user {user_id} command: /search_for_user_query")
                search_dog(vk=vk, user_id=user_id, query=query)
            
            elif user_message == "история" or user_message == "/history":
                logging.info(f"user {user_id} command: /history")
                history = history(user_id, limit=5)

                if not history:
                    vk.messages.send(
                        user_id=user_id,
                        message="Ваша история сообщений пока пуста.",
                        keyboard=create_reply_keyboard(),
                        random_id=random.randint(1, 2**31)
                    )
                else:
                    # Собираем сообщения в красивый список
                    history_text = "Ваши последние сообщения:\n" + "\n".join(
                        f"- {msg}" for msg in history
                    )

                    vk.messages.send(
                        user_id=user_id,
                        message=history_text,
                        keyboard=create_reply_keyboard(),
                        random_id=random.randint(1, 2**31)
                    )
            
            # elif user_message == "избранное" or user_message == "/favorites":
            #     logging.info(f"user {user_id} command: /favorites")
            #     favorites(vk=vk, user_id=user_id)

            else:
                save_message(user_id=user_id, text=user_message)
                logging.info(f"user {user_id} command: /search_for_user_query")
                search_dog(vk=vk, user_id=user_id, query=user_message)

if __name__ == "__main__":
    try:
        vk_bot(vk, longpoll)
    except KeyboardInterrupt:
        logging.info("user finish bot work")
    except Exception as e:
        logging.error(f"error: {e}")
    finally:
        logging.info("bot finish work")

