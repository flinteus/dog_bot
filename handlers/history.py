import logging
from database.db import db

logger = logging.getLogger(__name__)

def get_history_hand(user_id: int, limit: int = 5):
    logger.info(f"User {user_id} requested history")
    return db.get_history(user_id=user_id, limit=limit)
