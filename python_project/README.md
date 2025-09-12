# Stock Portfolio and Prediction (StockoPorto)

A Django web app to manage a simple stock portfolio and view basic predictions using linear regression on historical closing prices via yfinance.

## Features
- Register/Login and basic session handling
- Search a stock by ticker and view current stats
- Add positions to a simple portfolio stored in SQLite
- Dashboard totals (investment, P/L change)
- Simple price prediction plot for a given date (educational only)

## Project structure
```
python_project/
  manage.py
  python_project/        # Django project settings
  StockOPorto/           # Django app
  templates/             # HTML templates
  static/                # Static files (optional)
```

## Setup
1. Create a virtual environment and install dependencies:
```cmd
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

2. Run migrations and start the dev server:
```cmd
py manage.py migrate
py manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Environment variables (optional)
Create a `.env` file at the project root to override defaults.
- `DJANGO_SECRET_KEY` — secret key for production
- `DJANGO_DEBUG` — True/False (default: True)
- `DJANGO_ALLOWED_HOSTS` — comma-separated hosts (default: *)

## Notes
- This app uses free yfinance endpoints. Network hiccups or symbol mistakes may cause temporary errors.
- Prediction uses a naive linear regression on closing prices; do not use for financial decisions.

## Collect static (prod)
```cmd
py manage.py collectstatic --noinput
```
Static files will be placed in `staticfiles/`.

## License
MIT
