import datetime
import logging

logger = logging.getLogger(__name__)

def parse_and_inspect_date(date_str: str) -> datetime.datetime:
    try:
        return datetime.datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        logger.error(f"ValueError - Invalid date format or value: {date_str}")
        raise ValueError()