from urllib.parse import quote

import requests

city = input("Şehir adı: ").strip()
url = "https://wttr.in/" + quote(city) + "?format=3"
weather = requests.get(url, timeout=10)
weather.raise_for_status()
print("Hava durumu:", weather.text)
