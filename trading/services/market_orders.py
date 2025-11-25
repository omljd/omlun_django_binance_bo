import logging
from .binance_client import get_client

def place_market_order(symbol, side, quantity):
    logging.info(f"Service: placing market order {symbol} {side} {quantity}")
    client = get_client()
    if client is None:
        logging.info("[SIM] market order")
        return {"status":"SIMULATED", "symbol":symbol, "side":side, "quantity":quantity}
    try:
        resp = client.futures_create_order(symbol=symbol, side=side, type="MARKET", quantity=float(quantity))
        logging.info(resp)
        return resp
    except Exception as e:
        logging.exception("market order failed")
        return {"status":"ERROR", "error": str(e)}
