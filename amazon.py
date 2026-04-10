import requests
from bs4 import BeautifulSoup
import pandas as pd
import re

# Search keyword
query = "ghee"
url = f"https://www.amazon.in/s?k={query.replace(' ', '+')}"

# Headers to mimic a browser
headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/127.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}

print(f"🔍 Scraping data for: {query}")
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

# Find all product blocks (each <div> with a product title h2)
product_blocks = soup.find_all("div", {"data-component-type": "s-search-result"})

data = []

for block in product_blocks:
    # 🏷️ Product Name and Description
    h2_tag = block.find("h2", class_="a-size-base-plus a-spacing-none a-color-base a-text-normal")
    if not h2_tag:
        continue

    span = h2_tag.find("span")
    description = span.get_text(strip=True) if span else "N/A"
    product_name = description.split("|")[0].strip() if "|" in description else description

    # 💰 Selling Price
    price_tag = block.find("span", class_="a-price-whole")
    selling_price = f"₹{price_tag.get_text(strip=True)}" if price_tag else "N/A"

    # 💸 MRP (original price)
    mrp_tag = block.find("span", class_="a-price a-text-price")
    mrp_price = "N/A"
    if mrp_tag:
        offscreen = mrp_tag.find("span", class_="a-offscreen")
        if offscreen:
            mrp_price = offscreen.get_text(strip=True)

    # 🎯 Discount (percentage off)
    discount_text = "N/A"
    discount_span = block.find("span", string=re.compile(r"% off"))
    if discount_span:
        discount_text = discount_span.get_text(strip=True)
    else:
        # Sometimes Amazon shows like (10% off) without <span>
        percent_match = re.search(r"(\d+%)\s*off", block.get_text())
        if percent_match:
            discount_text = percent_match.group(1)

    data.append({
        "Product_Name": product_name,
        "Description": description,
        "Selling_Price": selling_price,
        "MRP": mrp_price,
        "Discount": discount_text,
    })

# 🧾 Save to CSV
df = pd.DataFrame(data)
if not df.empty:
    df.to_csv("amazon_ghee.csv", index=False, encoding="utf-8-sig")
    print(f"✅ Saved {len(df)} products to amazon_ghee.csv")
else:
    print("⚠️ No products found.")

# Display sample
print(df.head(10))
