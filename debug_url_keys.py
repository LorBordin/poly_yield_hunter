from utils.gamma_client import GammaClient
import json

client = GammaClient()
markets = client.fetch_markets(limit=1, active=True)

if markets:
    m = markets[0]
    print(f"ID: {m.get('id')}")
    print(f"Slug: {m.get('slug')}")
    
    # Recursively find keys with 'slug' or 'event'
    def find_keys(d, prefix=""):
        for k, v in d.items():
            if "slug" in k.lower() or "event" in k.lower():
                print(f"{prefix}{k}: {v}")
            if isinstance(v, dict):
                find_keys(v, prefix + k + ".")
            if isinstance(v, list) and len(v) > 0 and isinstance(v[0], dict):
                 # Check first item of list
                 find_keys(v[0], prefix + k + "[0].")

    find_keys(m)
