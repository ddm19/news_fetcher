import requests
from bs4 import BeautifulSoup
from datetime import datetime

# Configuración específica de esta web
NEWS_URL = "https://www.pokemon-zone.com"
HEADERS = {"User-Agent": "Mozilla/5.0"}

def get_latest_news():
    
    try:
        res = requests.get(NEWS_URL, headers=HEADERS)
        res.raise_for_status()
        soup = BeautifulSoup(res.text, "html.parser")
        topics = soup.select(".featured-article-panel")
        if not topics:
            return None

        best, best_date = None, None
        for t in topics:
            title = t.select_one(".featured-article-preview__title").get_text(strip=True)
            href = t.select_one("a")["href"]
            link_url = href if href.startswith("http") else NEWS_URL + href
            # get <time> element
            date_str = t.select_one("time")["datetime"]
            try:
                fecha = datetime.fromisoformat(date_str.replace("Z", "+00:00"))
            except ValueError:
                print(f"⚠️ Fecha no válida: {date_str}")
                continue
            if not best_date or fecha > best_date:
                best_date, best = fecha, {
                    "title": title,
                    "url": link_url,
                    "date": date_str
                }
        if not best:
            print("⚠️ No encontré ninguna noticia válida.")
            return None
        return best
    except Exception as e:
        print(f"⚠️ [Scraper] Error: {e}")
        return None
