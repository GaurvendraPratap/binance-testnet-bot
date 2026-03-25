import argparse
import sys
from bot.validators import validate_inputs
from bot.orders import place_market_order, place_limit_order
from bot.logging_config import logger

def main():
    # Argparse setup user inputs lene ke liye
    parser = argparse.ArgumentParser(description="Simplified Binance Futures Trading Bot (Testnet)")
    
    parser.add_argument('--symbol', type=str, required=True, help="Trading pair symbol, e.g., BTCUSDT")
    parser.add_argument('--side', type=str, required=True, choices=['BUY', 'SELL', 'buy', 'sell'], help="Order side: BUY or SELL")
    parser.add_argument('--type', type=str, required=True, choices=['MARKET', 'LIMIT', 'market', 'limit'], dest='order_type', help="Order type: MARKET or LIMIT")
    parser.add_argument('--qty', type=float, required=True, help="Quantity to trade")
    parser.add_argument('--price', type=float, help="Price (Required if type is LIMIT)")

    args = parser.parse_args()

    # 1. Print Order Request Summary (Clean Output requirement)
    print("\n" + "="*40)
    print("📈 ORDER REQUEST SUMMARY")
    print("="*40)
    print(f"Symbol   : {args.symbol.upper()}")
    print(f"Side     : {args.side.upper()}")
    print(f"Type     : {args.order_type.upper()}")
    print(f"Quantity : {args.qty}")
    if args.order_type.upper() == 'LIMIT':
        print(f"Price    : {args.price}")
    print("="*40 + "\n")

    # 2. Validate Inputs
    is_valid, msg = validate_inputs(args.symbol, args.side, args.order_type, args.qty, args.price)
    if not is_valid:
        print(f"❌ VALIDATION ERROR: {msg}")
        logger.warning(f"Validation failed for inputs: {args}")
        sys.exit(1)

    # 3. Place Order
    print("⏳ Placing order on Binance Testnet...\n")
    
    if args.order_type.upper() == 'MARKET':
        response = place_market_order(args.symbol.upper(), args.side.upper(), args.qty)
    else: # LIMIT
        response = place_limit_order(args.symbol.upper(), args.side.upper(), args.qty, args.price)

    # 4. Print Response Details
    if "error" in response:
        print(f"❌ ORDER FAILED: {response['error']}")
    else:
        print("✅ ORDER SUCCESSFUL!\n")
        print("-" * 30)
        print(f"Order ID     : {response.get('orderId')}")
        print(f"Status       : {response.get('status')}")
        print(f"Executed Qty : {response.get('executedQty')}")
        
        avg_price = response.get('avgPrice')
        if avg_price and float(avg_price) > 0:
             print(f"Avg Price    : {avg_price}")
        elif args.order_type.upper() == 'LIMIT':
             print(f"Target Price : {response.get('price')}")
             
        print("-" * 30 + "\n")

if __name__ == "__main__":
    main()