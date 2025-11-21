from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd

url = "https://books.toscrape.com/"

# Initialize the WebDriver (using Chrome with automatic driver management)
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get(url)

# Select all book title links using the same CSS selector
books = driver.find_elements(By.CSS_SELECTOR, "article.product_pod h3 a")

# Extract title attribute from each book element
data = {"titles": [book.get_attribute("title") for book in books]}

# Create DataFrame and save to CSV
df = pd.DataFrame(data)
df.to_csv("books2.csv", index=False)

# Close the browser
try:
    driver.quit()
except Exception:
    pass  # Ignore errors during shutdown

