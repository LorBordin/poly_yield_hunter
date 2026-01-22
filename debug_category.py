import json
from utils.gamma_client import GammaClient
import config

client = GammaClient()
markets = client.fetch_markets(limit=20, active=True) 
for m in markets:
    # Print key fields that might contain sports info
    print(f"ID: {m.get('id')} | Question: {m.get('question')}")
    print(f"   > Category: {m.get('category')} | Group: {m.get('group')} | Sports: {m.get('sports')}")
