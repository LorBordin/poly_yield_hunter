from utils.gamma_client import GammaClient
import json

client = GammaClient()
markets = client.fetch_markets(limit=1, active=True)

if markets:
    m = markets[0]
    print("Market Keys:", m.keys())
    print("\nSlug:", m.get("slug"))
    print("Question:", m.get("question"))
    print("Market Slug:", m.get("marketSlug")) # Checking potential alternate fields
    print("Event Slug:", m.get("eventSlug"))   # Checking potential alternate fields
    print("URL from API?:", m.get("url"))      # Sometimes APIs provide full URLs
