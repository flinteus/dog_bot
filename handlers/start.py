import random
from keyboards.reply_kb import create_reply_keyboard 

def start_msg(vk, user_id: int):

    my_message = "Привет, Напиши породу или расскрасску собаки!"

    vk.messages.send(
        user_id=user_id,
        message=my_message,  
        keyboard=create_reply_keyboard(),
        random_id=random.randint(1, 2**31)
    )
