import requests
import json

link = "https://api.weather.gov/alerts"
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
req = requests.get(link, headers=headers)

alerts = req.json()

with open("weatherjson.txt", 'w') as wj:
    for key in alerts:
        wj.write(str(key,' : ', alerts[key]))



