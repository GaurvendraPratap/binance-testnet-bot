import os
from dotenv import load_dotenv
from binance.client import Client
from bot.logging_config import logger

# load key from .env
load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

def get_binance_client():
    """
    Binance client initialize karta hai testnet ke liye.
    """
    if not API_KEY or not API_SECRET:
        logger.error("API Keys missing hain! Kripya .env file check karein.")
        raise ValueError("Missing API Keys")

    try:
        # testnet=True is compulsory 
        client = Client(API_KEY, API_SECRET, testnet=True)
        logger.info("Binance Client successfully initialize ho gaya.")
        return client
    except Exception as e:
        logger.error(f"Binance Client initialize karne mein error: {e}")
        raise

# only for test
# If we run File direct
if __name__ == "__main__":
    test_client = get_binance_client()
    try:
        # Ping, to check the connection is active or dead
        test_client.futures_ping()
        logger.info("Ping successful! Binance API se connection jud gaya hai.")
        
        # To check the account balance
        account_info = test_client.futures_account_balance()
        for asset in account_info:
            if asset['asset'] == 'USDT':
                logger.info(f"Aapka USDT Balance: {asset['balance']}")
                break
                
    except Exception as e:
        logger.error(f"Connection test fail ho gaya: {e}")