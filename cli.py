import argparse
import sys

from bot.logging_config import setup_logging, get_logger
from bot.orders import place_order
from bot.validators import ValidationError

def build_parser():
    parser = argparse.ArgumentParser(
        description="Simple Binance Futures Testnet Trading Bot"
    )
    parser.add_argument("--symbol", required=True, help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="BUY or SELL")
    parser.add_argument(
        "--type",
        dest="order_type",
        required=True,
        choices=["MARKET", "LIMIT"],
        help="Order type",
    )
    parser.add_argument("--quantity", required=True, help="Order quantity")
    parser.add_argument("--price", required=False, help="Price (required for LIMIT)")
    return parser

def main(argv=None):
    setup_logging()
    logger = get_logger(__name__)
    parser = build_parser()
    args = parser.parse_args(argv)

    print("----- Order Request -----")
    print(f"Symbol: {args.symbol}")
    print(f"Side: {args.side}")
    print(f"Type: {args.order_type}")
    print(f"Quantity: {args.quantity}")
    if args.order_type == "LIMIT":
        print(f"Price: {args.price}")
    print("-------------------------")

    try:
        summary = place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price,
        )
    except ValidationError as ve:
        logger.error("Validation error: %s", ve)
        print(f"Validation error: {ve}")
        return 1
    except Exception as e:
        logger.error("Failed to place order: %s", e, exc_info=True)
        print(f"Failed to place order: {e}")
        return 1

    print("----- Order Response -----")
    for k, v in summary.items():
        print(f"{k}: {v}")
    print("--------------------------")
    print("Order placed successfully.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
