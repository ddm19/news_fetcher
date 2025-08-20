import requests
from bs4 import BeautifulSoup
from datetime import datetime

# Config de esta web
NEWS_URL = "https://onepiece.gg/"
BASE_URL = "https://onepiece.gg"
HEADERS = {"User-Agent": "Mozilla/5.0"}

def get_latest_news():
    """
    Scraper for OnePiece.gg: returns the most recent news
    from https://onepiece.gg/, or None on failure.
    """
    try:
        res = requests.get(NEWS_URL, headers=HEADERS)
        res.raise_for_status()
        soup = BeautifulSoup(res.text, "html.parser")

        # Todos los <h2> donde están los títulos de noticia
        titulos = soup.find_all("h2")
        if not titulos:
            return None

        mejor_noticia = None
        fecha_mejor = None

        for h2 in titulos:
            a = h2.find("a")
            if not a:
                continue
            title = a.get_text(strip=True)
            href = a["href"]
            link_url = href if href.startswith("http") else BASE_URL + href

            # Find the date in the next <ul>
            date_str = None
            ul = h2.find_next_sibling("ul")
            if ul:
                for li in ul.find_all("li"):
                    if li.find("img"):
                        continue
                    text = li.get_text(strip=True)
                    if text:
                        date_str = text
                        break
            if not date_str:
                continue

            # Parse the date
            try:
                date_obj = datetime.strptime(date_str, "%B %d, %Y")
            except ValueError:
                try:
                    date_obj = datetime.strptime(date_str, "%b %d, %Y")
                except ValueError:
                    continue

            # Choose the most recent
            if fecha_mejor is None or date_obj > fecha_mejor:
                fecha_mejor = date_obj
                mejor_noticia = {"title": title, "url": link_url, "date": date_str}

        return mejor_noticia

    except Exception as e:
        print(f"⚠️ [OnePieceGGScraper] Error: {e}")
        return None
