Python 3.13.12 (tags/v3.13.12:1cbe481, Feb  3 2026, 18:22:25) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
import requests
from bs4 import BeautifulSoup
import pandas as pd

... # Example website for practice scraping
... # (This is a safe demo e-commerce practice site)
... URL = "http://books.toscrape.com/"
... 
... response = requests.get(URL)
... 
... if response.status_code == 200:
...     soup = BeautifulSoup(response.text, "html.parser")
... 
...     products = soup.find_all("article", class_="product_pod")
... 
...     product_list = []
... 
...     for product in products:
...         # Product Name
...         name = product.h3.a["title"]
... 
...         # Price
...         price = product.find("p", class_="price_color").text
... 
...         # Rating
...         rating_class = product.find("p", class_="star-rating")["class"]
...         rating = rating_class[1]  # Example: 'Three'
... 
...         product_list.append({
...             "Name": name,
...             "Price": price,
...             "Rating": rating
...         })
... 
...     # Convert to DataFrame
...     df = pd.DataFrame(product_list)
... 
...     # Save to CSV
...     df.to_csv("products.csv", index=False)
... 
...     print("✅ Data successfully saved to products.csv")
... 
... else:
