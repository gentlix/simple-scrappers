from bs4 import BeautifulSoup
import requests
import pandas as pd

url = "https://books.toscrape.com/"
html = requests.get(url).text
soup = BeautifulSoup(html, "lxml")
books = soup.select("article.product_pod h3 a")

# for b in books:
#     print(b["title"])

data = {"titles": [b["title"] for b in books]}
df = pd.DataFrame(data)
df.to_csv("books.csv", index=False)

