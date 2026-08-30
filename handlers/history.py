import logging

logger = logging.getLogger(__name__)


def history(vk, user_id: int):
    logger.info(f"User {user_id} requested history")
    ...
