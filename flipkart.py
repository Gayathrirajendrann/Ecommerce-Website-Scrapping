import requests
from bs4 import BeautifulSoup
import pandas as pd
import re

# Keyword to search
query = "ghee"
url = f"https://www.flipkart.com/search?q={query.replace(' ', '+')}"

# Headers to mimic a real browser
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

# Each product is generally inside a div with attribute data-id
product_blocks = soup.find_all("div", attrs={"data-id": True})

data = []

for block in product_blocks:
    # 🏷️ Product Name / Description
    name_tag = block.find("a", class_="wjcEIp")  # Product link/title
    description = name_tag.get("title") if name_tag else "N/A"
    if description != "N/A":
    # Find index of first "|" and ","
     pipe_index = description.find("|") if "|" in description else len(description)
     comma_index = description.find(",") if "," in description else len(description)
     first_index = min(pipe_index, comma_index)
     product_name = description[:first_index].strip()
    else:
     product_name = "N/A"

    # 💰 Selling Price
    price_tag = block.find("div", class_="Nx9bqj")
    selling_price = price_tag.get_text(strip=True) if price_tag else "N/A"

    # 💸 MRP (original price)
    mrp_tag = block.find("div", class_="yRaY8j")
    mrp = mrp_tag.get_text(strip=True) if mrp_tag else "N/A"

    # 🎯 Discount
    discount_tag = block.find("div", class_="UkUFwK")
    discount = discount_tag.get_text(strip=True) if discount_tag else "N/A"

    # 🧴 Product Weight/Quantity (optional)
    qty_tag = block.find("div", class_="PkadOy")
    quantity = "N/A"
    if qty_tag:
        text = qty_tag.get_text(" ", strip=True)
        if "Quantity" in text:
            quantity = text.split("Quantity:")[-1].strip()

    # ⭐ Rating (optional)
    rating_tag = block.find("div", class_="XQDdHH")
    rating = rating_tag.get_text(strip=True) if rating_tag else "N/A"

    data.append({
        "Product_Name": product_name,
        "Description": description,
        "Selling_Price": selling_price,
        "MRP": mrp,
        "Discount": discount,
        "Quantity": quantity,
        "Rating": rating,
    })

# 🧾 Save to CSV
df = pd.DataFrame(data)
if not df.empty:
    df.to_csv("flipkart_ghee.csv", index=False, encoding="utf-8-sig")
    print(f"✅ Saved {len(df)} products to flipkart_ghee.csv")
else:
    print("⚠️ No products found.")

# Show a preview
print(df.head(10))
