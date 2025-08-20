# scrapers/mtgrumors.py

import requests
from datetime import datetime

BASE_URL = "https://www.reddit.com"
ENDPOINT = f"{BASE_URL}/r/MTGRumors/new/.json?limit=1"
HEADERS = {"User-Agent": "Mozilla/5.0"}

def get_latest_news():
    """
    Scraper for r/MTGRumors:
      1) Requests the 'new' JSON endpoint with limit=1.
      2) Extracts title, URL, and UTC date of the latest post.
      3) Returns dict {'title','url','date'} or None.
    """
    try:
        res = requests.get(ENDPOINT, headers=HEADERS)
        res.raise_for_status()
        data = res.json()

        children = data.get("data", {}).get("children", [])
        if not children:
            return None
        print(f"🔍 [MTGRumorsScraper] Latest post found: {children[0]['data']['id']}")
        post = children[0]["data"]
        title = post.get("title", "").strip()
        permalink = post.get("permalink", "")
        url = BASE_URL + permalink

        # Convert UTC timestamp to datetime
        date_obj = datetime.utcfromtimestamp(post.get("created_utc", 0))
        date = date_obj.strftime("%B %d, %Y")

        return {"title": title, "url": url, "date": date}

    except Exception as e:
        print(f"⚠️ [MTGRumorsScraper] Error: {e}")
        return None
