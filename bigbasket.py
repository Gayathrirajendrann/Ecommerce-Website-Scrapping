import requests
from bs4 import BeautifulSoup
import pandas as pd

# Target BigBasket search URL
url = "https://www.bigbasket.com/ps/?q=pure%20ghee"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/127.0.0.1 Safari/537.36"
}

# Fetch page
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

# Find all product cards
products = soup.find_all("li", class_="PaginateItems___StyledLi-sc-1yrbjdr-0")

data = []

for item in products:
    brand = item.find("span", class_="BrandName___StyledLabel2-sc-hssfrl-1")
    name = item.find("div", class_="break-words")
    discount = item.find("div", class_="Offers___StyledDiv-sc-118xvhp-0")
    price = item.find("span", class_="Pricing___StyledLabel-sc-pldi2d-1")
    old_price = item.find("span", class_="Pricing___StyledLabel2-sc-pldi2d-2")
    
    data.append({
        "Brand": brand.text.strip() if brand else "",
        "Product": name.text.strip() if name else "",
        "Current Price": price.text.strip() if price else "",
        "Old Price": old_price.text.strip() if old_price else "",
        "Discount": discount.text.strip() if discount else "",
        
    })

# Convert to DataFrame
df = pd.DataFrame(data)

print(df(5))
df.to_csv("ghee_products.csv", index=False)
print("✅ Data saved to ghee_products.csv")
