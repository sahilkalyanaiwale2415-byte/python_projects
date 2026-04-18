import requests
from bs4 import BeautifulSoup
import csv
with open("books.csv","w",newline="",encoding="utf-8") as file :
    writer = csv.writer(file)
    writer.writerow(["title","price","rating"])
    for page in range (1,4) :
        url = f"https://books.toscrape.com/catalogue/page-{page}.html"
        response = requests.get(url)
        soup = BeautifulSoup(response.text,"html.parser")

        books = soup.select(".product_pod")
        for book in books :
            price = (book.select_one(".price_color").text)
            title = (book.select_one("h3 a").get("title"))
            rating_class = book.select_one(".star-rating").get("class")
            rating = rating_class[1]
            writer.writerow([title,price,rating])