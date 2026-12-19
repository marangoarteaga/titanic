import logging
from datetime import datetime
from titanic import config

def setup_logging(level: int = logging.INFO) -> None:
    """
    
    """
    config.LOG_DIR.mkdir(parents=True, exist_ok=True)
    log_file = config.LOG_DIR / f"{datetime.now():%Y%m%d_%H%M%S}.log"
    logging.basicConfig(
        level=level,
        format="[%(asctime)s] %(name)s:%(lineno)d %(levelname)s - %(message)s",
        handlers=[logging.StreamHandler(), logging.FileHandler(log_file)],
        force=True,
    )