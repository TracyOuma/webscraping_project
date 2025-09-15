import requests
from bs4 import BeautifulSoup
import re
import pandas as pd
scraped_products = []
## our list to store the product dictionaries

url = "https://books.toscrape.com/"

try:
    page = requests.get(url, timeout = 10)
    page.raise_for_status()


    soup = BeautifulSoup(page.text, 'html.parser')


    my_books = soup.find_all('article', class_='product_pod')
    my_10_books = my_books[:10]


    for book in my_10_books:
        title = book.find('h3').find('a')['title'].strip()
        price_text = book.find('p', class_='price_color').text.strip()
# cleaning the price string
        price_match = re.search(r'\d+\.\d+',price_text)
        if price_match:
            price_value = float(price_match.group())


#creating the dictionary
            book_data = {
               "name": title,
               "price": price_value
}
#putting the dictionary to the list
            scraped_products.append(book_data)
        else:
            print(f"Could not find a valid price for the book:{title}")

except requests.exceptions.RequestException as e:
    print(f"An error occurred:{e}")  


API_KEY = "a1fe7f35971388500ce9928e"
url2 =  f"https://v6.exchangerate-api.com/v6/a1fe7f35971388500ce9928e/latest/GBP"

base_currency = "GBP"
target_currency = "USD"

try:
    response = requests.get(url2, timeout = 10)
    response.raise_for_status()
    data = response.json()
## we now extract conversion rates for the targret currency

    conversion_rate = data["conversion_rates"] [target_currency]
    print(F"The conversion rate from {base_currency} to {target_currency} is: {conversion_rate}")


except requests.exceptions.HTTPError as http_err:
    print(f"HTTP eror occurred:{http_err}")
except requests.exceptions.ConnectionError as conn_err:
    print(f"Connection error ocuurred:{conn_err}")
except requests.exceptions.Timeout as timeout_err:
    print(f"Timeout error occurred:{timeout_err}")
except requests.exceptions.RequestException as req_err:
    print(f"An unexpected error occurred:{req_err}")
except KeyError:
    print(f"Could not find the target currency in the API response")


# converting the prices
converted_products = []
for product in scraped_products:
    original_price = product["price"]
    converted_price = round(original_price*conversion_rate,2)

# creating a new dictionary with the converted price
    converted_products.append({
        "name": product["name"],
        "original_price_gpb": original_price, "converted_price_usd":converted_price

    })
print(converted_products)


# display data using pandas
df = pd.DataFrame(converted_products)
print(df.to_string(index=False))

# save as CSV
df.to_csv("converted_prices.csv", index=False)





    