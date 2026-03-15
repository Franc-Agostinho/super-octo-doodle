""" Web Scraping Module and its functions"""

import requests
from bs4 import BeautifulSoup

request = requests.get("https://www.pingodoce.pt/receitas/pao-pita/")
soup = BeautifulSoup(request.content, "html.parser")