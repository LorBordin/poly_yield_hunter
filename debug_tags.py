import json
from utils.gamma_client import GammaClient
import config

client = GammaClient()
# Try fetching with active=True to see if live markets have tags
markets = client.fetch_markets(limit=20, active=True) 
for m in markets:
    print(f"ID: {m.get('id')} | Question: {m.get('question')} | Tags: {m.get('tags')}")
