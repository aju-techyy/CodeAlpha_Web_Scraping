import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

base_url = "https://books.toscrape.com/catalogue/"
start_url = "https://books.toscrape.com/catalogue/page-1.html"

# maps word ratings to numbers
rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

def get_books_from_page(url):
    response = requests.get(url, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")

    books = []
    articles = soup.find_all("article", class_="product_pod")

    for article in articles:
        # title is in the <a> tag's 'title' attribute inside <h3>
        title = article.h3.a["title"]

        # price text includes a pound sign, strip it
        price_text = article.find("p", class_="price_color").text.strip()
        price = float(price_text.replace("Â£", "").replace("£", ""))

        # rating is a word stored as a css class on a <p> tag
        rating_word = article.find("p", class_="star-rating")["class"][1]
        rating = rating_map.get(rating_word, 0)

        # availability
        availability = article.find("p", class_="instock").text.strip()

        books.append({
            "title": title,
            "price_gbp": price,
            "rating": rating,
            "availability": availability
        })

    return books, soup

def get_next_page_url(soup):
    next_btn = soup.find("li", class_="next")
    if next_btn:
        return base_url + next_btn.a["href"]
    return None

def scrape_all_books():
    all_books = []
    url = start_url
    page = 1

    while url:
        print(f"scraping page {page}...")
        books, soup = get_books_from_page(url)
        all_books.extend(books)
        url = get_next_page_url(soup)
        page += 1
        time.sleep(0.5)  # be polite, small delay between requests

    return all_books

if __name__ == "__main__":
    print("starting scrape of books.toscrape.com")
    data = scrape_all_books()

    df = pd.DataFrame(data)
    print(f"\ntotal books scraped: {len(df)}")
    print(f"price range: £{df['price_gbp'].min()} - £{df['price_gbp'].max()}")
    print(f"average rating: {df['rating'].mean():.2f}")
    print(f"\nsample data:")
    print(df.head(10).to_string(index=False))

    df.to_csv("books.csv", index=False)
    print("\ndata saved to books.csv")