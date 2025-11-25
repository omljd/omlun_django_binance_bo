# Django Binance Futures Bot (Scaffold)

This project is a scaffold to run a Binance USDT-M Futures bot inside a Django web app.
Features:
- Market & Limit orders (services)
- OCO emulation
- TWAP using Celery background tasks
- Grid strategy scaffold
- Bootstrap dashboard UI
- Logging and OrderLog model
- Celery configured (requires Redis)

## Quickstart (development)

1. Create virtualenv and install:
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2. Set environment variables for Binance and Celery/Redis (optional):
```bash
export BINANCE_API_KEY="your_key"
export BINANCE_API_SECRET="your_secret"
export CELERY_BROKER_URL="redis://localhost:6379/0"
```

3. Run migrations and start Django:
```bash
python manage.py migrate
python manage.py runserver
```

4. Start Redis and Celery worker to use TWAP/Grid tasks:
```bash
celery -A binance_bot worker -l info
```

## Notes
- The services simulate orders if API keys are not set or if keys lack permissions.
- Replace `SECRET_KEY` in production and secure env vars.
- Add tests, websockets, and user authentication for production use.
