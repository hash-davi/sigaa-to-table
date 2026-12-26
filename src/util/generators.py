import logging
import util.definitions


def terminal_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    logger.addHandler(util.definitions.terminal_handler)

    return logger
