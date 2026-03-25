class ValidationError(Exception):
    pass

def validate_symbol(symbol: str) -> str:
    if not symbol or not symbol.strip():
        raise ValidationError("Symbol is required")
    return symbol.strip().upper()

def validate_side(side: str) -> str:
    side = side.upper()
    if side not in {"BUY", "SELL"}:
        raise ValidationError("Side must be BUY or SELL")
    return side

def validate_type(order_type: str) -> str:
    order_type = order_type.upper()
    if order_type not in {"MARKET", "LIMIT"}:
        raise ValidationError("Order type must be MARKET or LIMIT")
    return order_type

def validate_quantity(quantity: float) -> float:
    try:
        q = float(quantity)
    except ValueError:
        raise ValidationError("Quantity must be a number")
    if q <= 0:
        raise ValidationError("Quantity must be > 0")
    return q

def validate_price(price, order_type: str):
    order_type = order_type.upper()
    if order_type == "LIMIT":
        if price is None:
            raise ValidationError("Price is required for LIMIT orders")
        try:
            p = float(price)
        except ValueError:
            raise ValidationError("Price must be a number")
        if p <= 0:
            raise ValidationError("Price must be > 0")
        return p
    return None

