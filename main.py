import vk_api
import logging
import datetime
from vk_api.longpoll import VkLongPoll, VkEventType
from config import BOT_TOKEN
from keyboards.reply_kb import create_reply_keyboard
from handlers.start import start_msg
from handlers.about_bot import about_bot_msg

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
longpoll = VkLongPoll(vk_session)

def vk_bot(vk, longpoll):

    create_reply_keyboard()

    for event in longpoll.listen():

        if event.type == VkEventType.MESSAGE_NEW and event.to_me:
            user_massage = event.text.lower()
            user_id = event.user_id

            logging.info(f"user {user_id}: {event.text}")

            if user_massage in ["привет", "здравствуйте", "начать", "start", "/start", "hello"]:
                logging.info(f"user {user_id} command: /start")
                start_msg(vk=vk, user_id=user_id)

            elif user_massage == "о боте":
                logging.info(f"user {user_id} command: /help")
                about_bot_msg(vk=vk, user_id=user_id)
                
            elif user_massage == "Случайная собака":
                logging.info(f"user {user_id} command: /help")
                ...

            # elif user_message.startswith("поиск ") or user_message.startswith("/search"):
            #     # Например: "поиск хаски" или "/search хаски"
            #     query = user_message.replace("поиск ", "").replace("/search ", "").strip()
            #     search_dog(vk=vk, user_id=user_id, query=query)
            
            # elif user_message == "история" or user_message == "/history":
            #     history(vk=vk, user_id=user_id)
            
            # elif user_message == "избранное" or user_message == "/favorites":
            #     favorites(vk=vk, user_id=user_id)
            
            # elif user_message == "сменить api" or user_message == "/switch":
            #     # switch_api(vk=vk, user_id=user_id)
            
            # else:
            #     # search_dog(vk=vk, user_id=user_id, query=user_message)

if __name__ == "__main__":
    try:
        vk_bot(vk, longpoll)
    except KeyboardInterrupt:
        logging.info("user finish bot work")
    except Exception as e:
        logging.error(f"error: {e}")
    finally:
        logging.info("bot finish work")

