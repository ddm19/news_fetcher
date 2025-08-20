import os
import sys
import discord
import requests
from discord.ext import tasks, commands
from datetime import datetime
from scrapers import scrapers

# Insert current file directory into sys.path
sys.path.insert(0, os.path.dirname(__file__))

# === GLOBAL CONFIG ===
TOKEN = "DISCORD_TOKEN_HERE"
CHANNEL_ID = -1
CHECK_INTERVAL_MINUTES = 180
LAST_DIR = "last_notices"  # Directory to store last notices
os.makedirs(LAST_DIR, exist_ok=True)

intents = discord.Intents.default()
intents.message_content = True
client = commands.Bot(command_prefix="!", intents=intents)


def load_last_notice(scraper_name):
    path = os.path.join(LAST_DIR, f"{scraper_name}.txt")
    if os.path.exists(path):
        return open(path, encoding="utf-8").read().strip()
    return ""


def save_last_notice(scraper_name, title):
    path = os.path.join(LAST_DIR, f"{scraper_name}.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(title)


@tasks.loop(minutes=CHECK_INTERVAL_MINUTES)
async def check_news_periodically():
    print(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] Periodic check running...")
    channel = client.get_channel(CHANNEL_ID)
    if not channel:
        print(f"Invalid channel {CHANNEL_ID}, canceling task.")
        check_news_periodically.cancel()
        return

    for name, fn in scrapers:
        notice = fn()
        if notice:
            last = load_last_notice(name)
            if notice["title"] != last:
                save_last_notice(name, notice["title"])
                embed = discord.Embed(
                    title=f"New Notice from {name}",
                    description=f"**{notice['title']}**",
                    url=notice["url"],
                    color=discord.Color.red()
                )
                embed.add_field(name="Date", value=notice["date"], inline=True)
                embed.add_field(name="Link", value=f"[View here]({notice['url']})", inline=True)
                embed.set_footer(text="TCG Bot")
                await channel.send(embed=embed)
                print(f"Notice from {name} sent.")


@client.event
async def on_ready():
    print(f"Connected as {client.user}")
    check_news_periodically.start()


@client.command(name="notice", help="Force manual check of all websites.")
async def notice_command(ctx):
    await ctx.send("Looking for news...")
    for name, fn in scrapers:
        notice = fn()
        if notice:
            last = load_last_notice(name)
            if notice["title"] != last:
                save_last_notice(name, notice["title"])
                embed = discord.Embed(
                    title=f"New Notice from {name}",
                    description=f"**{notice['title']}**",
                    url=notice["url"],
                    color=discord.Color.green()
                )
                embed.add_field(name="Date", value=notice["date"], inline=True)
                await ctx.send(embed=embed)
            else:
                await ctx.send(f"{name}: No new notices.")
        else:
            await ctx.send(f"{name}: No news found right now.")


client.run(TOKEN)
