import requests
from bs4 import BeautifulSoup
from datetime import datetime
import re

BASE_URL = "https://www.pokeguardian.com"
NEWS_URL = f"{BASE_URL}/articles/news-archive"
HEADERS = {"User-Agent": "Mozilla/5.0"}

def get_latest_news():
    """
    Scraper for PokeGuardian News Archive:
      1) Download the news archive page.
      2) Select the first <h2> (the latest news).
      3) Extract title, link, and date.
      4) Returns dict {'title','url','date'} or None if it fails.
    """
    try:
        res = requests.get(NEWS_URL, headers=HEADERS)
        res.raise_for_status()
        soup = BeautifulSoup(res.text, "html.parser")

        # 1) First <h2> with link
        h2 = soup.find("h2")
        if not h2:
            print("⚠️ [PokeGuardianScraper] No <h2> found on the page.")
            return None

        a = h2.find("a")
        if not a or not a.get("href"):
            print("⚠️ [PokeGuardianScraper] <h2> without link.")
            return None

        title = a.get_text(strip=True)
        href = a["href"]
        url = href if href.startswith("http") else BASE_URL + href

        # 2) Date: looking for the next text that looks like "26 Jun 2025 19:33"
        date_txt = h2.find_next(string=re.compile(r"\d{1,2} \w{3} \d{4}"))
        if date_txt:
            date_clean = date_txt.strip()
            try:
                dt = datetime.strptime(date_clean, "%d %b %Y %H:%M")
                fecha = dt.strftime("%B %d, %Y %H:%M")
            except ValueError:
                # if it comes without time
                try:
                    dt = datetime.strptime(date_clean, "%d %b %Y")
                    fecha = dt.strftime("%B %d, %Y")
                except ValueError:
                    fecha = date_clean
        else:
            # fallback to current date
            fecha = datetime.now().strftime("%B %d, %Y")

        return {"title": title, "url": url, "date": fecha}

    except Exception as e:
        print(f"⚠️ [PokeGuardianScraper] Error: {e}")
        return None
