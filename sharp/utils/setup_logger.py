import logging
import sys

def setup_logger(level=logging.INFO):
    """
    Sets up a global stream logger for the application.
    All modules using `logging.getLogger(__name__)` will inherit this config.
    """
    # Create the root logger
    logger = logging.getLogger()
    logger.setLevel(level)

    # If a handler already exists, avoid adding duplicates
    if logger.handlers:
        return logger

    # Define log format
    formatter = logging.Formatter(
        fmt="[%(asctime)s] [%(levelname)s] %(name)s: %(message)s",
        datefmt="%H:%M:%S"
    )

    # Create a StreamHandler for console output
    stream_handler = logging.StreamHandler(sys.stdout)
    stream_handler.setLevel(level)
    stream_handler.setFormatter(formatter)

    # Attach the handler
    logger.addHandler(stream_handler)

    return logger
