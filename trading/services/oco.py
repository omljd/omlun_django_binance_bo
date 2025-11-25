import logging, time
from .binance_client import get_client

def emulate_oco(symbol, side, qty, tp_price, stop_price):
    logging.info(f"OCO emulate {symbol} side={side} qty={qty} tp={tp_price} stop={stop_price}")
    client = get_client()
    if client is None:
        logging.info("[SIM] OCO placed (TP + STOP)")
        return {"status":"SIMULATED"}
    try:
        # Simplified: place TP limit and STOP_MARKET, then poll and cancel other on fill
        tp = client.futures_create_order(symbol=symbol, side=("SELL" if side=="BUY" else "BUY"), type="LIMIT", timeInForce="GTC", quantity=float(qty), price=str(tp_price), reduceOnly=True)
        stop = client.futures_create_order(symbol=symbol, side=("SELL" if side=="BUY" else "BUY"), type="STOP_MARKET", stopPrice=str(stop_price), quantity=float(qty), reduceOnly=True)
        logging.info({"tp":tp, "stop":stop})
        # Polling omitted for simplicity
        return {"tp":tp, "stop":stop}
    except Exception as e:
        logging.exception("OCO failed")
        return {"status":"ERROR", "error": str(e)}
