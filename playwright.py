from playwright.sync_api import sync_playwright
import pandas as pd

url = "https://books.toscrape.com/"

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto(url)
    
    # Select all book title links using the same CSS selector
    books = page.query_selector_all("article.product_pod h3 a")
    
    # Extract title attribute from each book element
    data = {"titles": [book.get_attribute("title") for book in books]}
    
    # Create DataFrame and save to CSV
    df = pd.DataFrame(data)
    df.to_csv("books1.csv", index=False)
    
    browser.close()

