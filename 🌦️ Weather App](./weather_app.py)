import requests

city = input("Şehir adı: ")
api_key = "https://wttr.in/" + city + "?format=3"
weather = requests.get(api_key)
print("Hava durumu:", weather.text)
