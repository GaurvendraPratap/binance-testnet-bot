import logging
import sys

def setup_logger():
    # To Create a new logger 
    logger = logging.getLogger("TradingBot")
    logger.setLevel(logging.INFO)

    # Console (Terminal) print 
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)

    # To save in log file (handler)
    file_handler = logging.FileHandler("trading_bot.log")
    file_handler.setLevel(logging.INFO)

    # Logs  format (Time - Level - Message)
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    console_handler.setFormatter(formatter)
    file_handler.setFormatter(formatter)

    # Agar handlers pehle se add nahi hain, tab (duplicate logs se bachne ke liye)
    if not logger.handlers:
        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

    return logger

# This logger object for other file
logger = setup_logger()