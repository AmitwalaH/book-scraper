import requests
from bs4 import BeautifulSoup
import pandas as pd
import json
import time

BASE_URL = "https://books.toscrape.com/catalogue/"
START_URL = "https://books.toscrape.com/catalogue/page-1.html"

def get_books_from_page(url):
    response = requests.get(url)
    response.encoding = 'utf-8'
    soup = BeautifulSoup(response.text, "html.parser")
    books = []

    for book in soup.select("article.product_pod"):
        title = book.h3.a["title"]

        raw_price = book.select_one("p.price_color").text.strip()
        price = float(raw_price.encode('ascii', 'ignore').decode().replace('£', '').strip())

        rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
        rating_word = book.p["class"][1]
        rating = rating_map.get(rating_word, 0)

        availability = book.select_one("p.availability").text.strip()

        books.append({
            "title": title,
            "price": price,
            "rating": rating,
            "availability": availability
        })

    return books

def get_next_page(url):
    response = requests.get(url)
    response.encoding = 'utf-8'
    soup = BeautifulSoup(response.text, "html.parser")
    next_btn = soup.select_one("li.next a")
    if next_btn:
        return BASE_URL + next_btn["href"]
    return None

def clean_and_validate(books):
    df = pd.DataFrame(books)

    # drop duplicates
    before = len(df)
    df.drop_duplicates(subset="title", inplace=True)
    after = len(df)
    if before != after:
        print(f"Removed {before - after} duplicate(s)")

    # drop rows with missing values
    df.dropna(inplace=True)

    # validate price range
    df = df[df["price"] > 0]

    # validate rating range
    df = df[df["rating"].between(1, 5)]

    # normalize availability text
    df["availability"] = df["availability"].str.strip().str.lower()

    # add price category
    df["price_category"] = pd.cut(
        df["price"],
        bins=[0, 20, 40, 60, float("inf")],
        labels=["budget", "mid-range", "expensive", "premium"]
    )

    print(f"Validated dataset: {len(df)} clean records")
    return df

def save_data(df):
    # Save as CSV
    df.to_csv("books.csv", index=False, encoding='utf-8-sig')
    print(f"Saved to books.csv")

    # Save as JSON (drop price_category for clean JSON)
    records = df.drop(columns=["price_category"]).to_dict(orient="records")
    with open("books.json", "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)
    print(f"Saved to books.json")

def scrape_all_books(max_pages=5):
    all_books = []
    url = START_URL
    page = 1

    while url and page <= max_pages:
        print(f"Scraping page {page}...")
        books = get_books_from_page(url)
        all_books.extend(books)
        url = get_next_page(url)
        page += 1
        time.sleep(1)

    print(f"Total books scraped: {len(all_books)}")
    return all_books

if __name__ == "__main__":
    books = scrape_all_books(max_pages=5)
    df = clean_and_validate(books)
    save_data(df)
    print("\nSample output:")
    print(df.head(5).to_string(index=False))
    print("\nDone!")