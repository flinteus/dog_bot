import random
import logging
from keyboards.reply_kb import create_reply_keyboard
from api.dog_provider import DogProvider

dog_provider = DogProvider()
logger = logging.getLogger(__name__)


def random_dog(vk, upload, user_id: int):
    result = dog_provider.get_random_dog()
    
    if not result['success']:
        logger.error(f"Failed to get random dog for user {user_id}: {result.get('error')}")
        vk.messages.send(
            user_id=user_id,
            message="Не удалось получить фото. Попробуй позже.",
            keyboard=create_reply_keyboard(),
            random_id=random.randint(1, 2**31)
        )
        return
    
    message = f"Порода: {result['breed']}\n\nВот фото случайной породы!\n\n{result['image_url']}"
    
    vk.messages.send(
        user_id=user_id,
        message=message,
        keyboard=create_reply_keyboard(),
        random_id=random.randint(1, 2**31)
    )
    
    logger.info(f"User {user_id} got random dog: {result['breed']}")


def search_dog(vk, user_id: int, query: str):
    breeds = {
        'хаски': 'husky',
        'овчарка': 'germanshepherd',
        'мопс': 'pug',
        'такса': 'dachshund',
        'бульдог': 'bulldog',
        'спаниель': 'spaniel',
        'доберман': 'doberman',
        'ротвейлер': 'rottweiler',
        'лабрадор': 'labrador',
        'корги': 'corgi',
        'пудель': 'poodle',
        'боксер': 'boxer',
        'чихуахуа': 'chihuahua',
        'сенбернар': 'stbernard',
        'шпиц': 'spitz',
    }
    
    breed_eng = breeds.get(query.lower(), query.lower())
    result = dog_provider.get_dog_by_breed(breed_eng)
    
    if not result['success']:
        if 'not found' in result.get('error', '').lower():
            vk.messages.send(
                user_id=user_id,
                message=f"Порода '{query}' не найдена. Попробуй другую.",
                keyboard=create_reply_keyboard(),
                random_id=random.randint(1, 2**31)
            )
        else:
            logger.error(f"Search failed for user {user_id}: {result.get('error')}")
            vk.messages.send(
                user_id=user_id,
                message="Произошла ошибка. Попробуй позже.",
                keyboard=create_reply_keyboard(),
                random_id=random.randint(1, 2**31)
            )
        return
    
    message = f"Порода: {result['breed']}\n\n{result['image_url']}"
    
    vk.messages.send(
        user_id=user_id,
        message=message,
        keyboard=create_reply_keyboard(),
        random_id=random.randint(1, 2**31)
    )
    
    logger.info(f"User {user_id} searched for '{query}', found: {result['breed']}")

