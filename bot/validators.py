def validate_inputs(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    """
    User ke inputs ko CLI par check karta hai order place karne se pehle.
    """
    symbol = symbol.upper()
    side = side.upper()
    order_type = order_type.upper()

    # Valid values check
    valid_sides = ['BUY', 'SELL']
    valid_types = ['MARKET', 'LIMIT']

    if side not in valid_sides:
        return False, f"Invalid side: '{side}'. Side 'BUY' ya 'SELL' hona chahiye."
    
    if order_type not in valid_types:
        return False, f"Invalid order type: '{order_type}'. Type 'MARKET' ya 'LIMIT' hona chahiye."

    if quantity <= 0:
        return False, "Quantity 0 se badi honi chahiye."

    if order_type == 'LIMIT':
        if price is None or price <= 0:
            return False, "LIMIT order ke liye ek valid positive price hona zaroori hai."

    return True, "Inputs valid hain."