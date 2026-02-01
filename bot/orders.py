import logging
from typing import Optional

from bot.client import BinanceClient
from bot.validators import validate_order_inputs

logger = logging.getLogger(__name__)


class OrderService:
    """
    Handles order placement logic using BinanceClient.
    """

    def __init__(self, client: BinanceClient):
        self.client = client

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None,
    ) -> dict:
        """
        Validate inputs and place an order on Binance Futures Testnet.
        """

        logger.info(
            "Received order request | symbol=%s side=%s type=%s qty=%s price=%s",
            symbol,
            side,
            order_type,
            quantity,
            price,
        )

        # 1️⃣ Validate inputs
        try:
            validate_order_inputs(
                symbol=symbol,
                side=side,
                order_type=order_type,
                quantity=quantity,
                price=price,
            )
        except ValueError as e:
            logger.error("Input validation failed: %s", e)
            raise

        # 2️⃣ Place order via Binance client
        try:
            response = self.client.place_order(
                symbol=symbol,
                side=side,
                order_type=order_type,
                quantity=quantity,
                price=price,
            )

            logger.info(
                "Order placed successfully | orderId=%s status=%s",
                response.get("orderId"),
                response.get("status"),
            )

            return response

        except Exception as e:
            logger.error("Order placement failed: %s", e)
            raise
