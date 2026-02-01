import os
import logging
from dotenv import load_dotenv
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException

load_dotenv()

logger = logging.getLogger(__name__)


class BinanceClient:
    """
    Wrapper around Binance Futures Testnet client.
    """

    FUTURES_TESTNET_URL = "https://testnet.binancefuture.com/fapi"

    def __init__(self, api_key: str | None = None, api_secret: str | None = None):
        self.api_key = api_key or os.getenv("API_KEY")
        self.api_secret = api_secret or os.getenv("API_SECRET")

        if not self.api_key or not self.api_secret:
            raise ValueError("API_KEY and API_SECRET must be set")

        self.client = Client(
            self.api_key,
            self.api_secret,
            testnet=True,
        )

        # Set Futures Testnet URL
        self.client.FUTURES_URL = self.FUTURES_TESTNET_URL

        logger.info("Binance Futures Testnet client initialized")

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: float | None = None,
    ) -> dict:
        """
        Place a Futures order on Binance Testnet.
        """

        order_payload = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            order_payload["price"] = price
            order_payload["timeInForce"] = "GTC"

        logger.info("Placing order: %s", order_payload)

        try:
            response = self.client.futures_create_order(**order_payload)
            logger.info("Order successful: %s", response)
            return response

        except BinanceAPIException as e:
            logger.error(
                "Binance API error | status=%s | code=%s | message=%s",
                e.status_code,
                e.code,
                e.message,
            )
            raise

        except BinanceRequestException as e:
            logger.error("Network error while calling Binance: %s", e)
            raise

        except Exception as e:
            logger.exception("Unexpected error while placing order")
            raise
