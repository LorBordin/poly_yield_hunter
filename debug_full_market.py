from utils.gamma_client import GammaClient
import json

client = GammaClient()
markets = client.fetch_markets(limit=1, active=True)

if markets:
    m = markets[0]
    print(json.dumps(m, indent=2))
