# AccSys — Django Accounting App (Starter)

A production-ready starter for a Turkish, LTR accounting web app built with **Django 5 + DRF + HTMX + Tailwind (CDN)**.

## Quick start (Docker)
```bash
cp .env.example .env
docker compose up --build
# in another terminal
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
```
Open http://localhost:8000

## Native (no Docker)
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Apps
- `core`: Users, Units, Products, Parties, Inventory transactions
- `billing`: Invoices, Payments/Receipts, Cheques, Journal entries, User action log
- `reports`: Summaries, ledgers, user activity

## Notes
- LTR & Turkish UI with Tailwind CDN, HTMX, Chart.js
- SQLite (default) or PostgreSQL + Redis (Celery-ready)
- Decimal-safe money fields
