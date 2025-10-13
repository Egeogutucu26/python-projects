import requests
from bs4 import BeautifulSoup

url = "https://news.ycombinator.com/"
r = requests.get(url)
soup = BeautifulSoup(r.text, "html.parser")

titles = soup.find_all("a", class_="storylink")
for t in titles[:10]:
    print("-", t.text)
