import pandas as pd
import requests
from bs4 import BeautifulSoup

# Define URL and Headers
URL = "http://books.toscrape.com/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}


def scrape_data(url):
  response = requests.get(url, headers=HEADERS)
  if response.status_code != 200:
    print(f"Failed to fetch page. Status code: {response.status_code}")
    return None

  soup = BeautifulSoup(response.content, "html.parser")
  products = []

  # Parse HTML elements
  for article in soup.find_all("article", class_="product_pod"):
    title = article.h3.a["title"]
    price = article.find("p", class_="price_color").text
    availability = article.find("p", class_="instock availability").text.strip()

    products.append({
        "Title": title,
        "Price": price,
        "Availability": availability,
    })

  return pd.DataFrame(products)


# Run Scraper and Save Dataset
if __name__ == "__main__":
  df_scraped = scrape_data(URL)
  if df_scraped is not None:
    df_scraped.to_csv("scraped_products.csv", index=False)
    print("Web Scraping completed. Saved to 'scraped_products.csv'.")
    
