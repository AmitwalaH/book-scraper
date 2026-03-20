# 📚 Book Scraper

A Python web scraping project that extracts book data from [books.toscrape.com](https://books.toscrape.com) — a sandbox site built for scraping practice. Scrapes multi-page listings, cleans and validates the data, and exports structured datasets in both CSV and JSON formats.

---

## 🚀 Features

- Scrapes multiple pages automatically with pagination handling
- Extracts title, price, star rating, and availability for each book
- Cleans and validates data (removes duplicates, normalizes text, validates ranges)
- Categorizes books by price (`budget`, `mid-range`, `expensive`, `premium`)
- Exports clean datasets to `books.csv` and `books.json`
- Polite scraping with 1-second delay between requests

---

## 🛠️ Tech Stack

- **Python 3.x**
- **Requests** — HTTP requests
- **BeautifulSoup4** — HTML parsing
- **Pandas** — data cleaning, validation, and export

---

## 📁 Project Structure

```
book-scraper/
│
├── scraper.py        # Main scraper script
├── books.csv         # Output: cleaned dataset (CSV)
├── books.json        # Output: cleaned dataset (JSON)
├── requirements.txt  # Dependencies
└── README.md
```

---

## ⚙️ Setup & Installation

**1. Clone the repository**
```bash
git clone https://github.com/AmitwalaH/book-scraper.git
cd book-scraper
```

**2. Create and activate a virtual environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

```bash
python scraper.py
```

By default it scrapes **5 pages** (100 books). To change the number of pages, edit this line in `scraper.py`:

```python
books = scrape_all_books(max_pages=5)  # change 5 to any number up to 50
```

---

## 📊 Sample Output

| title | price | rating | availability | price_category |
|---|---|---|---|---|
| A Light in the Attic | 51.77 | 3 | in stock | expensive |
| Sapiens | 54.23 | 5 | in stock | expensive |
| Set Me Free | 17.46 | 5 | in stock | budget |
| Sophie's World | 15.94 | 5 | in stock | budget |

---

## 🧹 Data Cleaning Pipeline

The `clean_and_validate()` function applies the following steps:

1. **Deduplication** — removes duplicate titles
2. **Null removal** — drops rows with missing values
3. **Price validation** — keeps only records where `price > 0`
4. **Rating validation** — keeps only ratings between 1 and 5
5. **Text normalization** — strips and lowercases availability field
6. **Price categorization** — labels each book as `budget / mid-range / expensive / premium`

---

## 📦 Requirements

```
requests
beautifulsoup4
pandas
```

Generate `requirements.txt` with:
```bash
pip freeze > requirements.txt
```

---

## 📌 Notes

- This project uses [books.toscrape.com](https://books.toscrape.com) — a site specifically built for scraping practice with no robots.txt restrictions.
- A 1-second delay is included between page requests to avoid overloading the server.

---

## 👤 Author

**Amit Wala**  
[GitHub](https://github.com/AmitwalaH)