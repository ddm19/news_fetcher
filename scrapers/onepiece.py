import requests
from bs4 import BeautifulSoup
from datetime import datetime

# Configuración específica de esta web
NEWS_URL = "https://en.onepiece-cardgame.com/topics/"
HEADERS = {"User-Agent": "Mozilla/5.0"}

def get_latest_news():
    """
    Scraper for One Piece TCG.
    Returns a dict with 'title', 'url', 'date' or None.
    """
    try:
        res = requests.get(NEWS_URL, headers=HEADERS)
        res.raise_for_status()
        soup = BeautifulSoup(res.text, "html.parser")
        topics = soup.select(".topicsBox .topicDetail")
        if not topics:
            return None

        best, best_date = None, None
        for t in topics:
            title = t.select_one(".topicTit").get_text(strip=True)
            href = t.select_one("a")["href"]
            link_url = href if href.startswith("http") else NEWS_URL + href
            date_str = t.select_one(".topicDate").get_text(strip=True)
            try:
                date_obj = datetime.strptime(date_str, "%B %d, %Y")
            except ValueError:
                continue

            if not best_date or date_obj > best_date:
                best_date, best = date_obj, {
                    "title": title,
                    "url": link_url,
                    "date": date_str
                }
        return best
    except Exception as e:
        print(f"⚠️ [OnePieceScraper] Error: {e}")
        return None
