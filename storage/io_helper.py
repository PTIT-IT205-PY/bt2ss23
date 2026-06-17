import logging
import os

logger = logging.getLogger(__name__)

def safe_create_dir(path: str) -> None:
    try:
        os.makedirs(path, exist_ok=True)
    except Exception:
        logger.error(f"Không thể khởi tạo đường dẫn: {path}")