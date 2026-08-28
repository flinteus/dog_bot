from vk_api.keyboard import VkKeyboard, VkKeyboardColor

def create_reply_keyboard():
    keyboard = VkKeyboard(one_time=False)

    keyboard.add_button("Случайная собака", color=VkKeyboardColor.PRIMARY)
    #keyboard.add_button("", color=VkKeyboardColor.PRIMARY)

    keyboard.add_line()

    keyboard.add_button("о боте", color=VkKeyboardColor.PRIMARY)
    keyboard.add_button("Закрыть меню", color=VkKeyboardColor.NEGATIVE)

    return keyboard.get_keyboard()
