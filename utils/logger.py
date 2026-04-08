import logging
import os

def get_logger():
    log_dir = "reports"
    log_file = os.path.join(log_dir, "test.log")

    # Create folder if not exists
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    logger = logging.getLogger("test_logger")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        file_handler = logging.FileHandler(log_file, mode="a")
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger