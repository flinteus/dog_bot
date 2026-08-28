import random
from keyboards.reply_kb import create_reply_keyboard

def about_bot_msg(vk, user_id: int):

    my_message = "Привет, я бот который поможет тебе найти как выглядит любая собака. Напиши породу или расскрасску!"

    vk.messages.send(
        user_id=user_id,
        message=my_message,
        keyboard=create_reply_keyboard(),
        random_id=random.randint(1, 2**31)
    )
