from celery import shared_task
import logging
from .services.twap import twap_execute
from .services.grid import start_grid

logger = logging.getLogger(__name__)

@shared_task
def twap_task(symbol, side, total_qty, slices, duration):
    logger.info(f"TWAP task received: {symbol} {side} total={total_qty}")
    twap_execute(symbol, side, total_qty, slices, duration)
    return {"status":"done"}

@shared_task
def start_grid_task(symbol, lower, upper, steps, qty):
    logger.info(f"Start grid task: {symbol}")
    start_grid(symbol, lower, upper, steps, qty)
    return {"status":"grid_started"}
