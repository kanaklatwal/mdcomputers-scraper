import requests
from bs4 import BeautifulSoup
import sys

def scrape(search_term):
    url = f"https://mdcomputers.in/?route=product/search&search={search_term}"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    products = soup.select(".product-layout")

    if not products:
        print("No products found.")
        return

    for i, product in enumerate(products, 1):
        name = product.select_one(".caption h4")

        price = product.select_one(".price")

        link = product.select_one(".caption h4 a")

        print(f"Product {i}")
        print("Name :", name.text.strip() if name else "N/A")
        print("Price:", price.text.strip() if price else "N/A")
        print("URL  :", link["href"] if link else "N/A")
        print("-" * 50)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scraper.py \"external harddrive\"")
    else:
        scrape(sys.argv[1])