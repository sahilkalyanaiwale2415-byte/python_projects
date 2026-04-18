import requests
url = "https://books.toscrape.com"
response = requests.get(url)
from bs4 import BeautifulSoup
soup = BeautifulSoup(response.text,'html.parser')
#restructured the html version
# print(soup.title)
# print(soup.find("title").text)
# print(soup.price)
books = soup.select(".product_pod")
for book in books:
   # print(book.select_one('h3 a').get("title"))
    price = price.replace("")
    print(book.select_one(".price_color").text)
    print(book.select_one(".star-rating").get("class"))
