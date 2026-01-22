import requests
import json

def fetch_tags():
    url = "https://gamma-api.polymarket.com/tags"
    try:
        response = requests.get(url)
        response.raise_for_status()
        tags = response.json()
        
        # Searching for substring matches for key categories
        search_terms = ["politic", "econom", "crypto", "science", "fed", "business"]
        
        found = []
        for tag in tags:
            label = str(tag.get('label')).lower()
            slug = str(tag.get('slug')).lower()
            if any(s in label for s in search_terms) or any(s in slug for s in search_terms):
                found.append(f"{tag.get('id')}: {tag.get('label')} ({tag.get('slug')})")
                
        print("\n".join(found[:50])) # Print top 50 matches

    except Exception as e:
        print(f"Error: {e}")

fetch_tags()
