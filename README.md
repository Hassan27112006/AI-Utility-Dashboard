# AI Utility Dashboard

A simple AI utility dashboard built with a Python backend and a lightweight front-end. This project demonstrates a modular Flask-style backend with controllers and services, along with a browser-based UI for fetching jokes, news, weather, recipes, stock data, vehicles, and NASA content.

## Project Structure

- `backend/`
  - `app.py` - main backend application entry point
  - `config.py` - configuration and settings
  - `controllers/` - request handling controllers for each feature
  - `services/` - service layer for API calls and business logic
- `frontend/`
  - `index.html` - dashboard UI markup
  - `app.js` - front-end behavior and API requests
  - `styles.css` - dashboard styling
  - `app.py` - optional front-end helper or local server script
- `requirements.txt` - Python package dependencies

## Features

- Jokes
- News
- Weather
- Recipes
- Stock quotes
- Vehicle data
- NASA content

## Getting Started

1. Create and activate a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the backend application:

```bash
python backend/app.py
```

4. Open `frontend/index.html` in a browser, or start any local server from the `frontend/` directory.

## Notes

- Add any API keys or custom settings to `.env` if the backend uses environment-based configuration.
- This repository is ideal for learning a simple full-stack Python + web UI dashboard architecture.
