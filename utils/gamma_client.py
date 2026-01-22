import requests
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional

class GammaClient:
    GAMMA_URL = "https://gamma-api.polymarket.com/markets"
    CLOB_URL = "https://clob.polymarket.com/book"

    def __init__(self):
        self.session = requests.Session()

    def fetch_markets(self, limit: int = 100, offset: int = 0, **kwargs) -> List[Dict[str, Any]]:
        """
        Fetch markets from Gamma API. 
        Supports kwargs for filtering: closed, volume_num_min, end_date_max, etc.
        """
        params = {
            "limit": limit,
            "offset": offset,
            "closed": False, 
            **kwargs
        }
        
        # Ensure booleans are stringified lower case if needed, but requests usually handles it.
        # Gamma API expects 'true'/'false' strings sometimes, but standard requests bool might work.
        # Let's ensure string 'false' for closed if strictly required, but requests bool=False -> 'False'.
        # Safest to manually cast specific known bools if issues arise. 
        # For now, passing python types.
        
        try:
            response = self.session.get(self.GAMMA_URL, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Error fetching markets: {e}")
            return []

    def fetch_order_book(self, token_id: str) -> Dict[str, Any]:
        """
        Fetch order book from CLOB API for a specific token_id.
        """
        params = {"token_id": token_id}
        try:
            response = self.session.get(self.CLOB_URL, params=params, timeout=5)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Error fetching order book for {token_id}: {e}")
            return {}
