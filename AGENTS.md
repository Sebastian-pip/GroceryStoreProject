# AGENTS.md - AbarrotesMía

## Project Overview
Web app to display and manage prices for a small family grocery store ("AbarrotesMía"). No barcode system — products are managed by name and category.

## Tech Stack
- **Backend**: Python 3.14 + Django 6.0 + PostgreSQL
- **Frontend**: (to be decided by user)
- **Environment**: `.venv` in `/backend`

## Project Structure
```
MyProyects/
├── backend/AbarrotesMia/   # Django project
│   └── core/               # Main app (models, views, admin)
├── db/
│   └── database.sql        # Reference schema
├── AGENTS.md
└── README.md
```

## Django Models (core/models/)
- `Category` — id, name (unique)
- `Product` — name, category (FK), sale_price, purchase_price, current_stock, min_stock, unit, is_active, updated_at
- `PriceHistory` — product (FK), old_price, new_price, changed_at
- `StockMovement` — product (FK), movement_type (in/out/adjustment), quantity, reason, created_at

## Conventions
- **Python**: 4-space indentation, no trailing whitespace
- **Django**: Follow Django's MTV pattern. Use `models.py` per model file in `core/models/`
- **Commits**: Write clear, concise commit messages in English or Spanish
- **DB**: Managed through Django migrations (reference schema in `db/database.sql` for context only)
- **Naming**: Spanish for business concepts (producto, categoría, precio), English for code
- **Do not** hardcode secrets — use `.env` (already configured)

## Commands
```bash
# Run server
cd backend/AbarrotesMia && ../.venv/bin/python manage.py runserver

# Make migrations
../.venv/bin/python manage.py makemigrations

# Apply migrations
../.venv/bin/python manage.py migrate
```
