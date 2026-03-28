from binance.exceptions import BinanceAPIException, BinanceRequestException

# Import the initialized client wrapper and the logger
from bot.client import BinanceTestnetClient
from bot.logging_config import logger

# Initialize the Binance testing client at module level
try:
    binance_wrapper = BinanceTestnetClient()
    client = binance_wrapper.client
except Exception as e:
    logger.error(f"Order Module: Failed to initialize Binance Client. Error: {e}")
    client = None


def place_futures_order(symbol: str, side: str, order_type: str, quantity: float, price: float = None) -> dict:
    """
    Places an order (MARKET or LIMIT) on the Binance Futures Testnet.
    Returns a clean dictionary with success status and either data or error message.
    """
    if not client:
        return {
            "success": False, 
            "error": "Binance Client failed to initialize. Check your .env file or API keys."
        }

    # Prepare basic order params
    order_params = {
        'symbol': symbol,
        'side': side,
        'type': order_type,
        'quantity': quantity,
    }

    # For LIMIT orders, Binance Futures strictly requires the price and timeInForce
    if order_type == 'LIMIT':
        order_params['price'] = price
        order_params['timeInForce'] = 'GTC'  # Good Till Cancelled

    logger.debug(f"Preparing to send order request to Binance Futures: {order_params}")

    try:
        # Create order using python-binance library
        response = client.futures_create_order(**order_params)
        
        # Log successful response details
        order_id = response.get('orderId')
        status = response.get('status')
        executed_qty = response.get('executedQty')
        # Futures often returns 'avgPrice', fallback to '0.0' if not present temporarily
        avg_price = response.get('avgPrice', '0.0') 
        
        logger.info(
            f"Order successfully placed! "
            f"OrderID: {order_id}, Status: {status}, "
            f"ExecutedQty: {executed_qty}, AvgPrice: {avg_price}"
        )
        
        # Return a clean dictionary indicating success
        return {
            "success": True,
            "data": {
                "orderId": order_id,
                "status": status,
                "executedQty": executed_qty,
                "avgPrice": avg_price,
                "raw_response": response
            }
        }
        
    except BinanceAPIException as e:
        # Catch standard Binance API Error (e.g. Insufficient margin, invalid price)
        error_msg = f"BinanceAPIException: Code {e.status_code} - {e.message}"
        logger.error(f"Failed to place order | {error_msg}")
        return {"success": False, "error": error_msg}
        
    except BinanceRequestException as e:
        # Catch network/connection/timeout failures
        error_msg = f"BinanceRequestException (Network Issue): {str(e)}"
        logger.error(f"Failed to place order | {error_msg}")
        return {"success": False, "error": error_msg}
        
    except Exception as e:
        # Catch any unexpected exceptions
        error_msg = f"Unexpected Error during order placement: {str(e)}"
        logger.error(f"Failed to place order | {error_msg}")
        return {"success": False, "error": error_msg}
