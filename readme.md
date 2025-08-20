# Generic News Fetcher Bot

## Overview
Generic News Fetcher Bot is a Discord bot that periodically fetches news from websites and Reddit subreddits and posts updates to a Discord channel. It tracks the last posted item to avoid duplicates and supports both scheduled tasks and manual commands.

The examples in this repo are based on a discord made to fetch TCG news, but you can use it for everything you need.

## Table of Contents
- [Features](#features)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [What is a Fetcher?](#what-is-a-fetcher)
- [Creating a New Fetcher](#creating-a-new-fetcher)
- [Basic Fetcher Function](#basic-fetcher-function)
- [Configuration](#configuration)
- [License](#license)

## Features
- Fetches news from websites and Reddit subreddits.
- Automatic periodic checks with customizable intervals.
- Manual `!news` command to trigger an immediate fetch.
- Posts updates as Discord embeds.
- Stores the last fetched title to prevent duplicates.

## Usage
1. Clone the repository:
	```powershell
	git clone <repo_url>
	```
2. Install dependencies:
	```powershell
	pip install -r requirements.txt
	```
3. Configure `bot.py`:
	- `TOKEN`: Your Discord bot token.
	- `CHANNEL_ID`: The Discord channel ID for posting updates.
	- `CHECK_INTERVAL_MINUTES`: Interval between automatic fetches (minutes).
4. Run the bot:
	```powershell
	python bot.py
	```

## How It Works
1. The bot connects to Discord and starts a background task on ready.
2. Every `CHECK_INTERVAL_MINUTES`, it calls each fetcher's `get_latest_news()` function.
3. Each fetcher returns a dict with `title`, `url`, and `date` of the latest item.
4. The bot loads the last stored `title` from the `last_notices` folder.
5. If the new `title` differs, it updates the record and posts an embed.
6. Users can trigger a manual fetch with the `!news` command.

## What is a Fetcher?
A fetcher is a script that retrieves data from a source (websites or Reddit APIs) and extracts specific information. In this project, fetchers parse HTML or JSON to return the latest news item.

## Creating a New Fetcher
1. Add a new Python file in `scrapers/` (e.g., `my_source.py`).
2. Define a function `get_latest_news()`:
	 - Fetch the page or API endpoint using `requests`.
	 - Parse HTML (e.g., with `BeautifulSoup`) or JSON.
	 - Return a dict:
		 ```python
		 {
			 "title": "News Title",
			 "url": "https://example.com/item-link",
			 "date": "YYYY-MM-DD"
		 }
		 ```
3. Fetchers are auto-discovered via `pkgutil` and added to the loop.

## Basic Fetcher Function
```python
def get_latest_news():
	import requests
	from bs4 import BeautifulSoup

	url = "https://example.com/news"
	resp = requests.get(url)
	soup = BeautifulSoup(resp.text, "html.parser")

	title = soup.select_one(".news-item .title").get_text(strip=True)
	link = soup.select_one(".news-item a")["href"]
	date = soup.select_one(".news-item .date").get_text(strip=True)

	return {"title": title, "url": link, "date": date}
```

## Configuration
- `TOKEN`: Discord bot token.
- `CHANNEL_ID`: Discord channel ID for posting.
- `CHECK_INTERVAL_MINUTES`: Minutes between fetches.

## License
MIT License
