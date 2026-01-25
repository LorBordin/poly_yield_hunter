import json
from datetime import datetime, timedelta, timezone
from utils.gamma_client import GammaClient
from utils.filters import analyze_opportunity
from utils.models import Opportunity
from utils.telegram_bot import send_notification
import config

def main():
    print("🏹 PolyYield Hunter - Scanning for Opportunities...")
    print(f"   > Min Price: ${config.MIN_PRICE}")
    print(f"   > Max Price: ${config.MAX_PRICE}")
    print(f"   > Max Spread: {config.MAX_SPREAD*100}%")
    print(f"   > Min Liquidity: ${config.MIN_LIQUIDITY_USDC}")
    print(f"   > Min APY: {config.MIN_APY}%")
    
    client = GammaClient()
    
    # 1. Setup Filters
    now = datetime.now(timezone.utc)
    end_date_limit = now + timedelta(days=config.MAX_DAYS_TO_EXPIRATION)
    end_date_max_iso = end_date_limit.strftime("%Y-%m-%dT%H:%M:%SZ")
    end_date_min_iso = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    
    print(f"Scanning markets ending between {end_date_min_iso} and {end_date_max_iso}")
    
    opportunities = []
    
    for tag_name, tag_id in config.ALLOWED_TAGS.items():
        print(f"\n--- Scanning Category: {tag_name} (ID: {tag_id}) ---")
        offset = 0
        limit = 50
        
        while True:
            print(f"Fetching {tag_name} batch offset={offset}...")
            markets = client.fetch_markets(
                limit=limit,
                offset=offset,
                volume_num_min=config.MIN_VOLUME_USDC, 
                end_date_max=end_date_max_iso,
                end_date_min=end_date_min_iso,
                closed=False,
                active=True,
                tag_id=tag_id
            )
            
            if not markets:
                break
                
            for market in markets:
                try:
                    # Keyword Filtering REMOVED (Allowlist strategy)

                    clob_token_ids = market.get("clobTokenIds", [])
                    outcomes = json.loads(market.get("outcomes", "[]")) if isinstance(market.get("outcomes"), str) else market.get("outcomes", [])
                    
                    if isinstance(clob_token_ids, str):
                        try:
                            clob_token_ids = json.loads(clob_token_ids)
                        except json.JSONDecodeError:
                            print(f"DEBUG: Failed to parse clobTokenIds for {market.get('id')}")
                            continue

                    if not clob_token_ids or not outcomes:
                        # print(f"DEBUG: Skipping {market.get('id')} - Missing tokens or outcomes")
                        continue
                    
                    if len(clob_token_ids) < len(outcomes):
                        # print(f"DEBUG: Skipping {market.get('id')} - Not enough tokens")
                        continue
                
                    # Use first N tokens matching outcomes
                    target_tokens = clob_token_ids[:len(outcomes)]
                
                    # Iterate outcomes
                    for i, token_id in enumerate(target_tokens):
                        outcome_label = outcomes[i]
                    
                        # OPTIMIZATION: 
                        # We could skip fetching order book if we knew price was bad, but we don't know price yet.
                        # In full production we might use a bulk price API if available, but here we fetch orderbook.
                    
                        order_book = client.fetch_order_book(token_id)
                    
                        opp = analyze_opportunity(market, order_book, outcome_label)
                    
                        if opp:
                            opportunities.append(opp)
                            print(f"Found Opportunity: {opp.question} | APY: {opp.apy}% | Price: {opp.best_ask}")
                        
                except Exception as e:
                    print(f"Error processing market {market.get('id')}: {e}")
                    continue

            # Prevent infinite loops/API spam if something is wrong
            # e.g. if we get stuck. But normal flow updates offset.
        
            offset += limit
            # Safety break to avoid scanning thousands if logic fails
            if offset > config.MAX_OFFSET: 
                print(f"Safety limit reached ({config.MAX_OFFSET} markets) for tag {tag_name}. Stopping.")
                break

    print("-" * 50)
    print(f"Scan Complete. Found {len(opportunities)} opportunities.")
    
    # Batch Notification
    if opportunities:
        report = f"📊 *PolyYield Hunter Report* 📊\nFound {len(opportunities)} opportunities:\n\n"
        for opp in opportunities:
            # Shorten question if too long
            q_short = (opp.question[:75] + '..') if len(opp.question) > 75 else opp.question
            
            # Format date (e.g. Apr 12)
            date_str = opp.end_date.strftime("%b %d")
            
            report += (
                f"🔹 *{q_short}*\n"
                f"   Outcome: {opp.outcome} | APY: {opp.apy:.0f}% | Price: ${opp.best_ask}\n"
                f"   📅 Exp: {date_str} | [Link]({opp.url})\n\n"
            )
            
            # Telegram message limit is 4096 chars. Split if needed.
            if len(report) > 3500:
                send_notification(report)
                report = ""
                
        if report:
             send_notification(report)
    
    for opp in opportunities:
        print(f"\n[ID: {opp.id}] {opp.question}")
        print(f"  > URL: {opp.url}")
        print(f"  > Price: ${opp.best_ask:.2f} | Liquidity: ${opp.liquidity_available:.2f}")
        print(f"  > APY: {opp.apy:.2f}% | Ends: {opp.end_date}")

if __name__ == "__main__":
    main()
