import os, logging
from binance.client import Client as BinanceClient

def get_client():
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    if not api_key or not api_secret:
        logging.warning("BINANCE keys not set - running in simulation mode")
        return None
    return BinanceClient(api_key, api_secret, testnet=False)
