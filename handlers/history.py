import logging
from database.db import get_history

logger = logging.getLogger(__name__)


def history(user_id: int):
    logger.info(f"User {user_id} requested history")
    get_history(user_id=user_id)
