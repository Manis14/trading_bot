from typing import Optional


VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}


def validate_symbol(symbol: str) -> None:
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Symbol must be a non-empty string (e.g., BTCUSDT)")


def validate_side(side: str) -> None:
    if side not in VALID_SIDES:
        raise ValueError("Side must be either BUY or SELL")


def validate_order_type(order_type: str) -> None:
    if order_type not in VALID_ORDER_TYPES:
        raise ValueError("Order type must be either MARKET or LIMIT")


def validate_quantity(quantity: float) -> None:
    try:
        qty = float(quantity)
    except (TypeError, ValueError):
        raise ValueError("Quantity must be a number")

    if qty <= 0:
        raise ValueError("Quantity must be greater than zero")


def validate_price(order_type: str, price: Optional[float]) -> None:
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders")

        try:
            pr = float(price)
        except (TypeError, ValueError):
            raise ValueError("Price must be a number")

        if pr <= 0:
            raise ValueError("Price must be greater than zero")


def validate_order_inputs(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
) -> None:
    """
    Validate all order inputs before placing an order.
    """
    validate_symbol(symbol)
    validate_side(side)
    validate_order_type(order_type)
    validate_quantity(quantity)
    validate_price(order_type, price)
