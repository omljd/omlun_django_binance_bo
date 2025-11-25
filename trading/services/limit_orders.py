import logging
from .binance_client import get_client

def place_limit_order(symbol, side, quantity, price, time_in_force="GTC"):
    logging.info(f"Service: placing limit order {symbol} {side} {quantity}@{price}")
    client = get_client()
    if client is None:
        return {"status":"SIMULATED", "symbol":symbol, "side":side, "quantity":quantity, "price":price}
    try:
        resp = client.futures_create_order(symbol=symbol, side=side, type="LIMIT", timeInForce=time_in_force, quantity=float(quantity), price=str(price))
        logging.info(resp)
        return resp
    except Exception as e:
        logging.exception("limit order failed")
        return {"status":"ERROR", "error": str(e)}
