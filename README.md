# Python Price Tracker Bot

A web scraping project that tracks product prices and detects price changes automatically.

## Features
- Scrapes product titles and prices
- Saves data to CSV
- Compares old vs new prices
- Detects price increases/decreases
- Runs automatically using APScheduler

## System Architecture

The project is built using a clean separation of concerns:

```text
  | - main.py          # Application entry point
  | - scheduler.py     # Background worker configurations (APScheduler)
  | - scraper.py       # Web scraping & parsing engine (BeautifulSoup4)
  | - storage.py       # Data evaluation, edge-case safety, and CSV I/O
  | - .gitignore       # Prevents tracking cache data and local spreadsheets

## Installation
```bash
pip install -r requirements.txt
```

## Run
```bash
python main.py
```