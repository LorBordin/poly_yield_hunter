import requests
import json
import time

def find_all_tags():
    url = "https://gamma-api.polymarket.com/tags"
    limit = 100
    offset = 0
    
    targets = ["politics", "economics", "crypto", "science", "fed", "business"]
    found_map = {}
    
    while True:
        try:
            params = {"limit": limit, "offset": offset}
            response = requests.get(url, params=params)
            response.raise_for_status()
            tags = response.json()
            
            if not tags:
                break
                
            for tag in tags:
                label = str(tag.get('label') or '').lower()
                slug = str(tag.get('slug') or '').lower()
                tid = tag.get('id')
                
                for t in targets:
                    if t in label or t in slug:
                        # Store specific matches
                        if t not in found_map:
                             found_map[t] = []
                        found_map[t].append(f"{label} (ID: {tid})")

            offset += limit
            print(f"Scanned {offset} tags...")
            time.sleep(0.1)
            
            if offset > 5000: # Safety break
                break
                
        except Exception as e:
            print(f"Error: {e}")
            break
            
    print("\n--- RESULTS ---")
    print(json.dumps(found_map, indent=2))

find_all_tags()
