from .client import BinanceFuturesClient
from .validators import (
    validate_symbol,
    validate_side,
    validate_type,
    validate_quantity,
    validate_price,
    ValidationError,
)
from .logging_config import get_logger

logger = get_logger(__name__)

def place_order(symbol, side, order_type, quantity, price=None):
    # Validate inputs
    symbol = validate_symbol(symbol)
    side = validate_side(side)
    order_type = validate_type(order_type)
    quantity = validate_quantity(quantity)
    price = validate_price(price, order_type)

    # Create client
    client = BinanceFuturesClient()
    logger.info(
        "Placing order | symbol=%s side=%s type=%s qty=%s price=%s",
        symbol, side, order_type, quantity, price
    )

    # Call Binance
    response = client.create_order(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price,
    )

    # Build summary
    summary = {
        "symbol": response.get("symbol"),
        "orderId": response.get("orderId"),
        "status": response.get("status"),
        "type": response.get("type"),
        "side": response.get("side"),
        "executedQty": response.get("executedQty"),
        "avgPrice": response.get("avgPrice") or response.get("price"),
    }
    logger.info("Order summary: %s", summary)
    return summary

