import os
from datetime import date
import datetime
import finnhub
finnhub_client = finnhub.Client(api_key=os.getenv("FINNHUB_API_KEY"))

def  getCompanyNews(ticker, year, quater):
    print("Fetching news for {ticker} ....")
    fromDate = f"{year}-{quater*3-2:02d}-01"
    toDate = f"{year}-{quater*3:02d}-31"
    print(f"From Date: {fromDate}, To Date: {toDate}")
    response =  finnhub_client.company_news(ticker, _from= fromDate, to=toDate)
    print("Fetched news for {ticker} successfully ✅")
    return response
