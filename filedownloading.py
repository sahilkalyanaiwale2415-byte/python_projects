import requests
url = 'https://books.toscrape.com'
response = requests.get(url) # download web pages

#     print(response.text) # give full html code 


from bs4 import BeautifulSoup
soup = BeautifulSoup(response.text,"html.parser") #structured version of python and tellss python how to read
#print(soup)
#print(soup.title)

#print(soup.find("title"))
#print(soup.find("title").text)

paras = soup.find_all("p")
#for p in paras :
 #   print(p.text)
books = soup.select("h3 a")
for book in books:
    print(book.get("href "))