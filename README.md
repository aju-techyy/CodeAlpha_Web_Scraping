# CodeAlpha Web Scraping

## Task 1 — Web Scraping | CodeAlpha Data Analytics Internship

A Python web scraper that collects book data from [books.toscrape.com](https://books.toscrape.com), a public site built specifically for scraping practice.

## What it does

- Scrapes all 50 pages of the catalogue (~1000 books)
- Collects: title, price (GBP), star rating (1–5), and availability
- Saves the result to a CSV file (books.csv)
- Prints a summary to the terminal (total books, price range, average rating)

## Tools used

- Python 3
- requests — HTTP requests
- BeautifulSoup4 — HTML parsing
- pandas — data handling and CSV export

## How to run

```bash
# clone the repo
git clone https://github.com/aju-techyy/CodeAlpha_Web_Scraping.git
cd CodeAlpha_Web_Scraping

# create and activate virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux

# install dependencies
pip install -r requirements.txt

# run the scraper
python scraper.py
```

## Output

A file named `books.csv` is created with columns:
- `title` — book title
- `price_gbp` — price in GBP
- `rating` — star rating as a number (1–5)
- `availability` — stock status

## Project structure

```
Web_Scraping/
    ├── scraper.py
    ├── requirements.txt
    ├── README.md
    └── books.csv       (generated after running the script)
```