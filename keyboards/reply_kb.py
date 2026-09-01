from vk_api.keyboard import VkKeyboard, VkKeyboardColor

def create_reply_keyboard():
    keyboard = VkKeyboard(one_time=False)

    keyboard.add_button("Фото случайной породы", color=VkKeyboardColor.PRIMARY)
    keyboard.add_button("Подбот породы", color=VkKeyboardColor.PRIMARY)

    keyboard.add_line()

    keyboard.add_button("О боте", color=VkKeyboardColor.PRIMARY)
    keyboard.add_button("История", color=VkKeyboardColor.PRIMARY)

    return keyboard.get_keyboard()

