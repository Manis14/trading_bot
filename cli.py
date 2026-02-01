import argparse
import sys
import logging

from bot.logging_config import setup_logging
from bot.client import BinanceClient
from bot.orders import OrderService

logger = logging.getLogger(__name__)


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Simple Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True, help="Trading symbol (e.g. BTCUSDT)")
    parser.add_argument(
        "--side",
        required=True,
        choices=["BUY", "SELL"],
        help="Order side",
    )
    parser.add_argument(
        "--type",
        required=True,
        choices=["MARKET", "LIMIT"],
        help="Order type",
    )
    parser.add_argument(
        "--quantity",
        required=True,
        type=float,
        help="Order quantity",
    )
    parser.add_argument(
        "--price",
        type=float,
        help="Order price (required for LIMIT orders)",
    )

    return parser.parse_args()


def main() -> None:
    setup_logging()

    try:
        args = parse_arguments()

        client = BinanceClient()
        order_service = OrderService(client)

        print("\n📤 Order Request")
        print("----------------")
        print(f"Symbol     : {args.symbol}")
        print(f"Side       : {args.side}")
        print(f"Type       : {args.type}")
        print(f"Quantity   : {args.quantity}")
        if args.type == "LIMIT":
            print(f"Price      : {args.price}")

        response = order_service.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price,
        )

        print("\n✅ Order Response")
        print("----------------")
        print(f"Order ID     : {response.get('orderId')}")
        print(f"Status       : {response.get('status')}")
        print(f"Executed Qty : {response.get('executedQty')}")
        print(f"Avg Price    : {response.get('avgPrice')}")

        print("\n🎉 Order placed successfully!")

    except Exception as e:
        logger.exception("CLI execution failed")
        print(f"\n❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
