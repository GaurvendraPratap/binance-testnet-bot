from bot.logging_config import logger
from bot.client import get_binance_client
from binance.exceptions import BinanceAPIException, BinanceOrderException

# Client ko initialize 
try:
    client = get_binance_client()
except Exception as e:
    logger.error(f"Client load nahi ho paya orders module mein: {e}")
    client = None

def place_market_order(symbol: str, side: str, quantity: float):
    """
    Market Order place karne ka function.
    """
    if not client:
        return {"error": "Binance Client connected nahi hai."}

    logger.info(f"MARKET Order Request -> Symbol: {symbol}, Side: {side}, Qty: {quantity}")
    
    try:
        # Binance API call
        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type='MARKET',
            quantity=quantity
        )
        logger.info(f"MARKET Order SUCCESS: OrderID={response.get('orderId')}, Status={response.get('status')}")
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error (Market Order): {e.status_code} - {e.message}")
        return {"error": e.message}
    except Exception as e:
        logger.error(f"Unexpected Error (Market Order): {e}")
        return {"error": str(e)}


def place_limit_order(symbol: str, side: str, quantity: float, price: float):
    """
    Limit Order place karne ka function.
    """
    if not client:
        return {"error": "Binance Client connected nahi hai."}

    logger.info(f"LIMIT Order Request -> Symbol: {symbol}, Side: {side}, Qty: {quantity}, Price: {price}")

    try:
        # Binance API call ( In Limit order )
        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type='LIMIT',
            timeInForce='GTC',
            quantity=quantity,
            price=price
        )
        logger.info(f"LIMIT Order SUCCESS: OrderID={response.get('orderId')}, Status={response.get('status')}")
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error (Limit Order): {e.status_code} - {e.message}")
        return {"error": e.message}
    except Exception as e:
        logger.error(f"Unexpected Error (Limit Order): {e}")
        return {"error": str(e)}