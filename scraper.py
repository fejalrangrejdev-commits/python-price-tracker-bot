import csv
import requests
from bs4 import BeautifulSoup


def scrape_products():
    target_url = "https://books.toscrape.com/"

    try:
        response = requests.get(target_url, timeout=10)
        response.raise_for_status()     # Check for HTTP errors (404, 500, etc.)
        response.encoding = "utf-8"  
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return

    soup = BeautifulSoup(response.text, "html.parser")
    products = soup.find_all("article", class_="product_pod")

    with open("products.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["title", "price"])

        for p in products:
            title_el = p.find("h3").find("a")
            price_el = p.find("p", class_="price_color")

            if title_el and price_el:
                title = title_el["title"]
                price = price_el.text.replace("Â", "").strip()
                writer.writerow([title, price])

    print("CSV file created successfully!")

scrape_products()