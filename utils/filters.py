from datetime import datetime, timedelta, timezone
from dateutil import parser
from typing import List, Dict, Optional, Any
from .models import Opportunity
import config

def get_best_ask(order_book: Dict[str, Any]) -> Optional[Dict[str, str]]:
    """Returns the best ask (lowest price) from the order book."""
    asks = order_book.get("asks", [])
    if not asks:
        return None
    sorted_asks = sorted(asks, key=lambda x: float(x["price"]))
    return sorted_asks[0]

def get_best_bid(order_book: Dict[str, Any]) -> Optional[Dict[str, str]]:
    """Returns the best bid (highest price) from the order book."""
    bids = order_book.get("bids", [])
    if not bids:
        return None
    sorted_bids = sorted(bids, key=lambda x: float(x["price"]), reverse=True)
    return sorted_bids[0]

def calculate_depth(order_book: Dict[str, Any], best_ask_price: float, spread_tolerance: float = 0.02) -> float:
    """Calculates liquidity available within strict spread."""
    asks = order_book.get("asks", [])
    if not asks:
        return 0.0
    
    max_price = best_ask_price * (1 + spread_tolerance)
    
    # Simple sum of value within tolerance
    depth = sum(float(a["price"]) * float(a["size"]) for a in asks if float(a["price"]) <= max_price)
    return depth

def analyze_opportunity(market: Dict[str, Any], order_book: Dict[str, Any], outcome_label: str = "Yes") -> Optional[Opportunity]:
    """
    Analyzes a market outcome to see if it fits criteria.
    Returns Opportunity object if valid, None otherwise.
    """
    market_id = market.get("id")
    best_ask_data = get_best_ask(order_book)
    best_bid_data = get_best_bid(order_book)
    
    if not best_ask_data:
        return None
        
    best_ask = float(best_ask_data["price"])
    
    # High Probability check: Price must be >= MIN_PRICE
    if best_ask < config.MIN_PRICE:
        return None

    # Max Price Check
    if best_ask > config.MAX_PRICE:
        return None
        
    # BID-ASK SPREAD Check
    if best_bid_data:
        best_bid = float(best_bid_data["price"])
        spread = best_ask - best_bid
        if spread > config.MAX_SPREAD:
            return None
    else:
        # If no bids, spread is infinite (or market dead). Skip.
        return None
    
    target_depth = config.MIN_LIQUIDITY_USDC
    depth = calculate_depth(order_book, best_ask)
    
    if depth < target_depth:
        return None # Not enough liquidity
        
    # Calculate APY
    try:
        end_date_str = market.get("endDate") or market.get("end_date") # API consistency check
        if not end_date_str:
            return None
        end_date = parser.isoparse(end_date_str)
        if end_date.tzinfo is None:
            end_date = end_date.replace(tzinfo=timezone.utc)
            
        now = datetime.now(timezone.utc)
        
        time_diff = end_date - now
        days_remaining = time_diff.total_seconds() / 86400
        
        if days_remaining <= 0:
            return None # Expired
        
        # Yield Calculation
        # Raw Yield = (1 - p) / p
        raw_yield = (1.0 - best_ask) / best_ask
        
        try:
             apy = raw_yield * (365.0 / days_remaining) * 100
        except ZeroDivisionError:
            apy = 0.0

        if apy < config.MIN_APY:
            return None

        # Determine market title/question
        question = market.get("question", "Unknown Market")
        
        # Formatting question with outcome if needed
        full_question = f"{question} [{outcome_label}]"
        
        # Determine Rules
        description = market.get("description", "")
        
        # Determine URL
        # Prefer event slug if available, otherwise market slug
        event_slug = market.get("slug")
        events = market.get("events", [])
        if events and isinstance(events, list) and "slug" in events[0]:
             event_slug = events[0]["slug"]
        
        return Opportunity(
            id=str(market.get("id")) + "-" + outcome_label, # Unique ID
            question=full_question,
            outcome=outcome_label,
            rules=description,
            url=f"https://polymarket.com/event/{event_slug}",
            end_date=end_date,
            best_ask=best_ask,
            liquidity_available=depth,
            apy=round(apy, 2)
        )
        
    except Exception as e:
        print(f"Error analyzing market {market.get('id')}: {e}")
        return None
