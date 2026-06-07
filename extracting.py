import pandas as pd
import requests
from bs4 import BeautifulSoup

response = requests.get('https://sportscorner.qa/en/mens/footwear.html?cat=60&gender=80&brand=5662')
# print(response)

soup = BeautifulSoup(response.content,'html.parser')
# print(soup)

product_names = soup.find_all('a', class_='product-item-link')
# print(names)

empty_list = []
for i in product_names[1:13]:
    data = i.get_text(strip=True)
    empty_list.append(data)
# print(empty_list)

product_prices = soup.find_all('span',class_='price')
# print(product_prices)

prices_list = []
for i in product_prices[1:13]:
    d = i.get_text().replace('QR\xa0','').strip()
    prices_list.append(float(d)) # string to float converted.
# print(prices_list)

df = pd.DataFrame()
df['Product Names'] = empty_list
df['Product Prices'] = prices_list
print(df)
df.to_csv('sports_shoes.csv')