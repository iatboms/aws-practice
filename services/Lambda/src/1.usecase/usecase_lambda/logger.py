import logging

logger = logging.Logger(__file__)
logger.setLevel(logging.DEBUG)

console_handler = logging.StreamHandler()
# file_handler = logging.FileHandler(r".\services\Lambda\src\logger\app.log")
# file_handler.setLevel(logging.INFO)
formatter = logging.Formatter("[%(asctime)s] {%(filename)s:%(lineno)d} %(levelname)s - %(message)s", datefmt="%Y-%m-%d %H:%M:%S")
console_handler.setFormatter(formatter)
# file_handler.setFormatter(formatter)

logger.addHandler(console_handler)
# logger.addHandler(file_handler)

if __name__ == "__main__":
    logger.debug("This is a debug message")
    logger.info("This is an info message")
    logger.warning("This is a warning message")
    logger.error("This is an error message")
    logger.critical("This is a critical message")