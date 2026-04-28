# spaghetti_subscription

Simple subscription management system built with spaghetti code for architectural comparison.

## Description
A basic CRUD application that mixes business logic, data persistence, and UI rendering in a single file to demonstrate poor architectural practices.

## Features
- Create, Read, Update, and Delete subscriptions.
- JSON file persistence.
- Automatic tax calculation (15%).
- Inline CSS styling.

## Tech Stack
- Python
- Flask

## How to Run
1. Install Flask: `pip install flask`
2. Run the app: `python app.py`
3. Open browser: `http://127.0.0.1:5000`

## Project Structure
- `app.py`: Contains 100% of the logic, styles, and HTML.
- `suscripciones.json`: Data storage.