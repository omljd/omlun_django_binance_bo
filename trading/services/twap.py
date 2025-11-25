import logging, time
from .binance_client import get_client

def twap_execute(symbol, side, total_qty, slices, duration, simulate=True):
    logging.info(f"TWAP start {symbol} {side} total={total_qty} slices={slices} duration={duration}")
    qty_per = float(total_qty) / slices
    wait = duration / slices
    client = get_client()
    for i in range(slices):
        logging.info(f"TWAP slice {i+1}/{slices} qty={qty_per}")
        if client is None:
            logging.info(f"[SIM] slice {i+1}")
        else:
            try:
                client.futures_create_order(symbol=symbol, side=side, type="MARKET", quantity=qty_per)
            except Exception:
                logging.exception("slice failed")
        time.sleep(wait)
    logging.info("TWAP complete")
