from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from bs4 import BeautifulSoup
from datetime import datetime
import pandas as pd
import time

# Meesho search URL for "ghee"
url = "https://www.meesho.com/search?q=ghee&searchType=manual&searchIdentifier=text_search"

# Path to ChromeDriver
chromedriver_path = r"D:\chromedriver-win64\chromedriver-win64\chromedriver.exe"
service = ChromeService(executable_path=chromedriver_path)
driver = webdriver.Chrome(service=service)

# Open URL
driver.get(url)
time.sleep(5)  # wait for dynamic content to load

# Get page source
html_data = driver.page_source
driver.quit()

# Parse HTML with BeautifulSoup
soup = BeautifulSoup(html_data, 'html.parser')

# Find all product cards
cards = soup.find_all("div", class_="ProductListItem__GridCol-sc-1baba2g-0")

# Containers for data
products = []
prod_price = []
prod_offered_price = []
discount = []
rating = []
reviews = []

for card in cards:
    # Product Name
    name_tag = card.find("p", class_="NewProductCardstyled__StyledDesktopProductTitle-sc-6y2tys-5")
    product_name = name_tag.text.strip() if name_tag else "N/A"
    products.append(product_name)
    
    # Price
    offered_price_tag = card.find("h5", class_="dwCrSh")
    offered_price = offered_price_tag.text.strip() if offered_price_tag else "N/A"
    prod_offered_price.append(offered_price)
    
    # Original / Offered Price
    price_tag = card.find("p", class_="drXXNP")
    price = price_tag.text.strip() if price_tag else price
    prod_price.append(price)
    
    # Discount
    discount_tag = card.find("span", class_="NewProductCardstyled__StyledDesktopSubtitle-sc-6y2tys-6")
    discount_val = discount_tag.text.strip() if discount_tag else "0% off"
    discount.append(discount_val)
    
    # Rating
    rating_tag = card.find("span", class_="laVOtN")
    rating_val = rating_tag.text.strip() if rating_tag else "N/A"
    rating.append(rating_val)
    
    # Reviews
    reviews_tag = card.find("span", class_="NewProductCardstyled__RatingCount-sc-6y2tys-22")
    review_val = reviews_tag.text.strip() if reviews_tag else "0"
    reviews.append(review_val)

# Create DataFrame
data = {
    "Scrap_Time": datetime.now(),
    "Product_Name": products,
    "Price": prod_price,
    "Offered_Price": prod_offered_price,
    "Discount": discount,
    "Rating": rating,
    "Reviews": reviews
}

df = pd.DataFrame(data)
df.to_csv("meesho_ghee_bsoup.csv", index=False, encoding="utf-8-sig")
print(f"✅ Saved {len(df)} products to meesho_ghee_bsoup.csv")

# Preview
print(df.head(10))
