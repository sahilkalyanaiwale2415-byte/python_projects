import requests
from bs4 import BeautifulSoup


url = "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
#ers = {
  #  "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"

#}
response = requests.get(url) #headers = header
soup = BeautifulSoup(response.content,"html.parser")
price = soup.find("p",class_ = "price_color").text # class_ ="price_color" find price
title = soup.find("h1").text
price = price.replace("£","")
price = float(price)


print("TITLE : ", title)
print("PRICE : ", price)

import csv

# step 2 read price from csv

with open("price.csv","r") as file :
    reader = csv.reader(file)
    next(reader) #skuip headwer
    for row in   reader :
        old_price = float(row[1]) #row 0 = title
                                  #row 1 = porice
if price < old_price:
    print("price dropped")
else:
    print("not dropped")

with open("price.csv","w",newline="") as file :
    writer = csv.writer(file)
    #let python write data in csv formatr
    writer.writerow(["TITLE","PRICE"]) #it takes only one argument at a time so [] is required 
    writer.writerow([title, price])