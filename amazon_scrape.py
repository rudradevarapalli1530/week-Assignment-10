from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

# open chrome browser
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Amazon URL
url = "https://www.amazon.in/s?k=laptops"
driver.get(url)
time.sleep(3)

# store scraped data
titles = []
prices = []
ratings = []
links = []

# product cards
products = driver.find_elements(By.XPATH, "//div[@data-component-type='s-search-result']")

for product in products:
    # title
    try:
        title = product.find_element(By.XPATH, ".//span[@class='a-size-medium a-color-base a-text-normal']").text
    except:
        title = ""
    
    # price
    try:
        price = product.find_element(By.XPATH, ".//span[@class='a-price-whole']").text
    except:
        price = ""
    
    # rating
    try:
        rating = product.find_element(By.XPATH, ".//span[@class='a-icon-alt']").text
    except:
        rating = ""
    
    # link
    try:
        link = product.find_element(By.TAG_NAME, "a").get_attribute("href")
    except:
        link = ""

    # append values
    titles.append(title)
    prices.append(price)
    ratings.append(rating)
    links.append(link)

# close the browser
driver.quit()

# store to CSV
data = {
    "Product Title": titles,
    "Price": prices,
    "Rating": ratings,
    "Product Link": links
}

df = pd.DataFrame(data)
print(df)
df.to_csv("amazon_laptops.csv", index=False, encoding="utf-8")

print("Scraping Completed! CSV file saved as amazon_laptops.csv")

