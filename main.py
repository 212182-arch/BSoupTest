from bs4 import BeautifulSoup
import requests

link = "https://www.geeksforgeeks.org/python/with-statement-in-python/"
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
req = requests.get(link, headers=headers)

soup = BeautifulSoup(req.text)