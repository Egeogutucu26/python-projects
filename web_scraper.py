import requests
from bs4 import BeautifulSoup

url = "https://news.ycombinator.com/"
r = requests.get(url, timeout=10)
r.raise_for_status()
soup = BeautifulSoup(r.text, "html.parser")

titles = soup.select(".titleline > a")
for t in titles[:10]:
    print("-", t.text)
