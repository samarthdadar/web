# Import libraries
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import pandas as pd
import time

# Step 1: Set Chrome to run in the background
options = Options()
options.add_argument("--headless")  # Don't open browser window

# Step 2: Start Chrome browser
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# Step 3: Open the website
url = "https://quotes.toscrape.com/js/"
driver.get(url)

# Step 4: Wait for JavaScript to load (important)
time.sleep(2)  # Wait 2 seconds (can increase if site is slow)

# Step 5: Get page HTML
html = driver.page_source

# Step 6: Parse HTML with BeautifulSoup
soup = BeautifulSoup(html, "html.parser")

# Step 7: Extract quotes and authors
data = []
for quote in soup.find_all("div", class_="quote"):
    text = quote.find("span", class_="text").get_text(strip=True)
    author = quote.find("small", class_="author").get_text(strip=True)
    data.append({"Quote": text, "Author": author})

# Step 8: Save data to CSV
df = pd.DataFrame(data)
df.to_csv("quotes.csv", index=False)

# Step 9: Close browser
driver.quit()

print("✅ Scraping complete. Data saved to quotes.csv")
