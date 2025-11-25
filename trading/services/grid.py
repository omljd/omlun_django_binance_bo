import logging, time
from .binance_client import get_client

def start_grid(symbol, lower, upper, steps, qty, run_once=False):
    logging.info(f"Grid start {symbol} lower={lower} upper={upper} steps={steps} qty={qty}")
    client = get_client()
    prices = []
    step_size = (float(upper) - float(lower)) / max(1, steps)
    for i in range(steps+1):
        prices.append(float(lower) + step_size * i)
    logging.info(f"Grid prices: {prices}")
    # Place limit buy orders at decreasing prices and limit sells; simplified demo only
    for p in prices:
        logging.info(f"[SIM] place limit buy at {p} qty={qty}")
    logging.info("Grid setup complete")
