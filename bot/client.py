import os
from dotenv import load_dotenv
from binance.client import Client
from .logging_config import get_logger
load_dotenv()
logger = get_logger(__name__)

class BinanceFuturesClient:
    def __init__(self):
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")
        base_url = os.getenv("BINANCE_FUTURES_TESTNET_URL")

        if not api_key or not api_secret:
            raise RuntimeError("BINANCE_API_KEY and BINANCE_API_SECRET must be set")

        self.client = Client(api_key=api_key, api_secret=api_secret)

        if base_url:
            self.client.FUTURES_URL = base_url

        logger.info("Initialized BinanceFuturesClient with base_url=%s", base_url)

    def create_order(self, symbol, side, order_type, quantity, price=None):
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }
        if order_type == "LIMIT":
            params["timeInForce"] = "GTC"
            params["price"] = price

        logger.info("Creating order: %s", {k: v for k, v in params.items()})

        try:
            response = self.client.futures_create_order(**params)
            logger.info("Order response: %s", response)
            return response
        except Exception as e:
            logger.error("Error creating order: %s", e, exc_info=True)
            raise
