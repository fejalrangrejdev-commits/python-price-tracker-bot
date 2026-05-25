from apscheduler.schedulers.blocking import BlockingScheduler
from scraper import scrape_products
from storage import compare_prices

scheduler = BlockingScheduler()

def scrape_job():
    print("\n[SCRAPING]")
    scrape_products()


def compare_job():
    print("\n[COMPARING]")
    compare_prices()


def start_scheduler():
    print("Tracker started... Press Ctrl + C to stop.")

    # scrape every 5 minutes
    scheduler.add_job(scrape_job, "interval", seconds=30)

    # compare every 5 minutes but slightly offset
    scheduler.add_job(compare_job, "interval", minutes=1, seconds=10)

    scheduler.start()