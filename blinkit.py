from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from bs4 import BeautifulSoup
from datetime import datetime
import pandas as pd
import time

# Blinkit search URL
url = "https://blinkit.com/s/?q=ghee"

# ChromeDriver path
chromedriver_path = r"D:\chromedriver-win64\chromedriver-win64\chromedriver.exe"
service = ChromeService(executable_path=chromedriver_path)
driver = webdriver.Chrome(service=service)

# Open page
driver.get(url)
time.sleep(5)  # wait for JS to load items

# Get page source
html_data = driver.page_source
driver.quit()

# Parse HTML
soup = BeautifulSoup(html_data, "html.parser")

# Select real product cards
cards = soup.find_all("div", class_=lambda c: c and "tw-relative tw-flex tw-h-full" in c)

# Containers
products, quantities, offered_prices, mrps, discounts, delivery_times = [], [], [], [], [], []

for card in cards:
    # Product Name
    name_tag = card.find("div", class_="tw-text-300 tw-font-semibold tw-line-clamp-2")
    product_name = name_tag.get_text(strip=True) if name_tag else "N/A"
    products.append(product_name)

    # Quantity (direct text only)
    qty_tag = card.find("div", class_="tw-text-200 tw-font-medium tw-line-clamp-1 tw-text-base-green")
    quantity = qty_tag.find(text=True, recursive=False).strip() if qty_tag else "N/A"
    quantities.append(quantity)

    # Offered Price
    offered_tag = card.find("div", class_="tw-text-200 tw-font-semibold")
    offered_price = offered_tag.get_text(strip=True) if offered_tag else "N/A"
    offered_prices.append(offered_price)

    # MRP
    mrp_tag = card.find("div", class_="tw-text-200 tw-font-regular tw-line-through")
    mrp = mrp_tag.get_text(strip=True) if mrp_tag else offered_price
    mrps.append(mrp)

    # Discount
    discount_tag = card.find("div", class_="tw-text-050 tw-absolute tw-z-20 tw-w-5 tw-text-center tw-text-[9px] tw-font-extrabold tw-text-white-900")
    discount_val = discount_tag.get_text(strip=True).replace("\n", "") if discount_tag else "0% OFF"
    discounts.append(discount_val)

    # Delivery Time
    delivery_tag = card.find("div", class_="tw-text-050 tw-font-bold tw-uppercase")
    delivery_time = delivery_tag.get_text(strip=True) if delivery_tag else "N/A"
    delivery_times.append(delivery_time)

# Build DataFrame
data = {
    "Scrap_Time": datetime.now(),
    "Product_Name": products,
    "Quantity": quantities,
    "Offered_Price": offered_prices,
    "MRP": mrps,
    "Discount": discounts,
    "Delivery_Time": delivery_times,
}

df = pd.DataFrame(data)
df.to_csv("blinkit_ghee_final.csv", index=False, encoding="utf-8-sig")

print(f"✅ Saved {len(df)} products to blinkit_ghee_final.csv")
print(df.head(10))
