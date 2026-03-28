def validate_symbol(symbol: str) -> str:
    """
    Validates the trading symbol.
    Must be a string and end with 'USDT'.
    """
    if not isinstance(symbol, str):
        raise ValueError(f"Symbol must be a string. Received type: {type(symbol).__name__}")
    
    symbol = symbol.upper().strip()
    if not symbol.endswith("USDT"):
        raise ValueError(f"Symbol must end with 'USDT' for this bot (e.g., BTCUSDT). Received: {symbol}")
        
    return symbol


def validate_side(side: str) -> str:
    """
    Validates the order side.
    Must be exactly 'BUY' or 'SELL'.
    """
    if not isinstance(side, str):
        raise ValueError(f"Side must be a string. Received type: {type(side).__name__}")
        
    side = side.upper().strip()
    if side not in ["BUY", "SELL"]:
        raise ValueError(f"Side must be exactly 'BUY' or 'SELL'. Received: {side}")
        
    return side


def validate_order_type(order_type: str) -> str:
    """
    Validates the order type.
    Must be exactly 'MARKET' or 'LIMIT'.
    """
    if not isinstance(order_type, str):
        raise ValueError(f"Order type must be a string. Received type: {type(order_type).__name__}")
        
    order_type = order_type.upper().strip()
    # Bonus/future proofing: 'STOP_LIMIT', 'OCO', etc. could be added here later if needed
    if order_type not in ["MARKET", "LIMIT"]:
         raise ValueError(f"Order type must be exactly 'MARKET' or 'LIMIT'. Received: {order_type}")
         
    return order_type


def validate_quantity(qty) -> float:
    """
    Validates the order quantity.
    Must be a positive float.
    """
    try:
        qty_float = float(qty)
    except (ValueError, TypeError):
        raise ValueError(f"Quantity must be a valid number. Received: {qty}")
        
    if qty_float <= 0:
        raise ValueError(f"Quantity must be a positive number. Received: {qty_float}")
        
    return qty_float


def validate_price(price, order_type: str):
    """
    Validates the order price based on the order type.
    Must be a positive float if LIMIT order; None/ignored for MARKET orders.
    """
    # Ensure order_type is formatted correctly first
    order_type = validate_order_type(order_type)
    
    if order_type == "MARKET":
        # Price is ignored for MARKET orders
        return None

    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is absolutely required for LIMIT orders.")
            
        try:
            price_float = float(price)
        except (ValueError, TypeError):
            raise ValueError(f"Price must be a valid number for LIMIT orders. Received: {price}")
            
        if price_float <= 0:
             raise ValueError(f"Price must be a positive number for LIMIT orders. Received: {price_float}")
             
        return price_float
