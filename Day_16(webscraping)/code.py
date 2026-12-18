
import requests
import pandas as pd
from bs4 import BeautifulSoup
import re

# 1. Sending HTTP Request

url = "https://books.toscrape.com/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    print("Website Connected Successfully")

except requests.exceptions.RequestException as e:
    print("Failed to fetch data:", e)
    exit()


# 2. Parsing HTML

soup = BeautifulSoup(response.text, "html.parser")

print("\nPage Title:")
print(soup.title.text)


# 3. Extracting All Links

links = []

for i in soup.find_all("a"):
    link = i.get("href")

    if link:
        links.append(link)

print("\nLinks:")
print(links[:5])


# 4. Extracting Book Names

names = []

for i in soup.find_all("article", class_="product_pod"):
    names.append(i.h3.a["title"])

print("\nBook Names:")
print(names)


# 5. Extracting Prices

prices = []

for i in soup.find_all("article", class_="product_pod"):
    price = i.find("p", class_="price_color").text

    price = re.sub(r"[^\d.]", "", price)

    prices.append(float(price))

print("\nPrices:")
print(prices)


# 6. Extracting Ratings

ratings = []

for i in soup.find_all("article", class_="product_pod"):
    rating = i.find("p", class_="star-rating")["class"][1]

    ratings.append(rating)

print("\nRatings:")
print(ratings)


# 7. Creating DataFrame

df = pd.DataFrame({
    "name": names,
    "price": prices,
    "rating": ratings
})

print("\nComplete Data:")
print(df)


# 8. Data Filtering

print("\nBooks with Price Greater Than 30:")
print(df[df["price"] > 30])


# 9. Sorting Data

print("\nBooks Sorted by Price:")
print(df.sort_values(by="price"))


# 10. Regex Example

text = "Python 100 Java 200 C++ 300"

numbers = re.findall(r"\d+", text)

print("\nExtracted Numbers:")
print(numbers)


# 11. Saving Data into CSV

df.to_csv("books.csv", index=False)

print("\nData Saved Successfully!")


# 12. Reading CSV File

new_df = pd.read_csv("books.csv")

print("\nData Read from CSV:")
print(new_df)


# 13. User-Based Filtering

while True:

    print("\n1. Price Filter")
    print("2. Name Filter")
    print("3. Rating Filter")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 4:
        break

    temp = df.copy()

    if choice == 1:

        least_price = float(input("Enter minimum price: "))
        highest_price = float(input("Enter maximum price: "))

        temp = temp[
            (temp["price"] >= least_price) &
            (temp["price"] <= highest_price)
        ]

    elif choice == 2:

        name = input("Enter book name: ")

        temp = temp[
            temp["name"].str.contains(name, case=False, na=False)
        ]

    elif choice == 3:

        rating = input("Enter rating: ")

        temp = temp[temp["rating"] == rating]

    else:
        print("Invalid Choice")
        continue

    if len(temp) == 0:
        print("\nNo Books Found!")

    else:
        temp = temp.reset_index(drop=True)
        temp.index += 1
        temp.index.name = "S.No"

        print("\nMatching Books:")
        print(temp)
