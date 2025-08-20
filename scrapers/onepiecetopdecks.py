# scrapers/onepiecetopdecks_prb02.py

import requests
from bs4 import BeautifulSoup
from datetime import datetime
import re

BASE_URL = "https://onepiecetopdecks.com"
HEADERS = {"User-Agent": "Mozilla/5.0"}

def get_latest_news():
  
    try:
        # 1) Descarga la home y encuentra el enlace dinámico
        res_main = requests.get(BASE_URL, headers=HEADERS)
        res_main.raise_for_status()
        soup_main = BeautifulSoup(res_main.text, "html.parser")

        # Localiza el <a> que apunta al leak de 
        enlace = soup_main.find("a", href=re.compile(r"leaks-"))
        if not enlace or not enlace.get("href"):
            print("⚠️ No encontré el enlace a PRB en la home.")
            return None

        leaks_url = enlace["href"]

        # 2) Descarga la página de leaks concreta
        res = requests.get(leaks_url, headers=HEADERS)
        res.raise_for_status()
        soup = BeautifulSoup(res.text, "html.parser")

        # 3) Mantén tu lógica original de búsqueda dentro de site-main
        content = soup.find("div", class_="site-main") or soup

        titulo = None
        # Busca el primer <strong> y lo devuelve como título
        strong = content.find("strong")
        if strong:
            titulo = strong.get_text(strip=True)
        

        if not titulo:
            print("⚠️ No encontré ninguna carta en esa página.")
            return None

        return {
            "title": titulo,
            "url": leaks_url,
            "date": datetime.now().strftime("%B %d, %Y")
        }

    except Exception as e:
        print(f"⚠️ [TopDecksPRB02Scraper] Error: {e}")
        return None
