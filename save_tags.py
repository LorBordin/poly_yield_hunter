import requests
import json

def save_tags():
    url = "https://gamma-api.polymarket.com/tags?limit=1000"
    try:
        response = requests.get(url)
        response.raise_for_status()
        tags = response.json()
        
        with open("all_tags.json", "w") as f:
            json.dump(tags, f, indent=2)
            
        print(f"Saved {len(tags)} tags to all_tags.json")

    except Exception as e:
        print(f"Error: {e}")

save_tags()
