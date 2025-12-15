import requests
import csv
from datetime import datetime
API_KEY = "2229b67c33f680eaa8fb3c0b5429c870"
def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    r = requests.get(url)
    return r.json() if r.status_code == 200 else None
city = input("City : ")
data = get_weather(city)
now = datetime.now().strftime("%Y-%m-%d %H:%M")
if data:
    temp = data['main']['temp']
    desc = data['weather'][0]['description']
    wind = data['wind']['speed']
    humid = data['main']['humidity']
    if temp <= 10: info = "Cold"
    elif temp <= 24: info = "Mild" 
    else: info = "Hot"
    print(f"{city}: {temp}°C - {info}")
else:
    temp = desc = wind = humid = info = "NO DATA"
    print("No data!")
with open('weather.csv', 'a', newline='') as f:
    csv.writer(f).writerow([now, city, temp, desc, wind, humid, info])
print("Saved to weather.csv!")
