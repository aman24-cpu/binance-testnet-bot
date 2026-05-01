from binance.exceptions import BinanceAPIException, BinanceRequestException
from .logging_config import setup_logger

logger = setup_logger()

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        order_params = {
            'symbol': symbol,
            'side': side,
            'type': order_type,
            'quantity': quantity,
        }

        if order_type == 'LIMIT':
            if price is None:
                logger.error("LIMIT order requires a price.")
                raise ValueError("LIMIT order requires a price.")
            order_params['price'] = price
            order_params['timeInForce'] = 'GTC' # Good Till Cancelled

        logger.info(f"Placing {order_type} {side} order for {quantity} {symbol}" + (f" at {price}" if price else ""))
        logger.debug(f"Order parameters: {order_params}")

        # Use the futures order method
        response = client.futures_create_order(**order_params)
        
        logger.info(f"Order successfully placed. Order ID: {response.get('orderId')}")
        logger.debug(f"Order response details: {response}")
        
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Exception: {e.message} (Code: {e.code})")
        raise
    except BinanceRequestException as e:
        logger.error(f"Binance Request Exception: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error occurred: {e}")
        raise
