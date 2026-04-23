import os
import finnhub
finnhub_client = finnhub.Client(api_key=os.getenv("FINNHUB_API_KEY"))

def findStockSymbolFromApi(query : str):
    response = finnhub_client.symbol_lookup(query)
    print(f"Successfully fetched {len(response)} stock symbols! 📈")
    return response["result"]