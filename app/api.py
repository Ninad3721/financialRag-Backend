from dotenv import load_dotenv
load_dotenv()

from pydantic import BaseModel
from urllib3.exceptions import ResponseNotChunked
from app import newsRetriever
from app.fetchSymbols import findStockSymbolFromApi
from app.financesRetriever import performFinancialRetrieval
from app.processExcel import processBalanceSheet, processCashFlow, processIncomeStatement
from app.queryLLM import queryLLM
from app.schemas.apiResponseSchema import apiResponse
from app.vectorizeData import createFinancialDocuments, createNewsDocuments, vectorizeFinancialDocuments, vectorizeNewsDocuments
from fastapi import FastAPI
from app.fetchNews import getCompanyNews
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
class queryString(BaseModel):
    query : str

origins = [
    "http://localhost:5173",    # Common React dev port
]

# 2. Add the middleware to your app
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,       # Use ["*"] to allow all (not recommended for production)
    allow_credentials=True,      # Allow cookies and authentication headers
    allow_methods=["*"],         # Allow all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],         # Allow all request headers
)
@app.get("/symbols/{query}")
def findStockSymbol(query: str) -> apiResponse :
    try:
        matches =  findStockSymbolFromApi(query)
        print(matches)
        if matches:
            response = apiResponse(
                    body=matches,
                    status=200,
                    message="success"
            )
            return response
        else:
            response = apiResponse(
                    body=matches,
                    status=200,
                    message="No result found with that keyword"
            )
            return response 
    except Exception as e:
            response = apiResponse(
                    body= [],
                    status=400,
                    message="Failure"
                )
            return response

@app.post("/ingest/{ticker}/{year}/{quater}")
def ingestFunction(ticker: str , year: int , quater: int):
    try:
        # Parse company_news from JSON string
        news_data =  getCompanyNews(ticker, year, quater)
        news_documents =  createNewsDocuments(news_data)
        if len(news_documents) > 0:
            vectorizeNewsDocuments(news_documents)

        # Read Excel file contents if provided
        income_statement_data = processIncomeStatement(ticker,year)
        balance_sheet_data =  processBalanceSheet(ticker,year)
        cash_flow_data = processCashFlow(ticker,year)
        
        income_statement_documents = createFinancialDocuments(income_statement_data)
        balance_sheet_documents = createFinancialDocuments(balance_sheet_data)
        cash_flow_documents = createFinancialDocuments(cash_flow_data)
        
        finance_documents = income_statement_documents + balance_sheet_documents + cash_flow_documents
        if len(finance_documents) > 0:
            vectorizeFinancialDocuments(finance_documents)
        
        return apiResponse(
                    body={"news_documents": len(news_documents),
                          "finance_documents": len(finance_documents)},
                    status=200,
                    message="success"
                )
        
    except Exception as e:
        return apiResponse(
                    body={"error": str(e)},
                    status=400,
                    message="Failure"
                )


@app.post("/query/{ticker}/{year}")
def queryFunction(query : queryString, ticker : str, year : int):
    try:
        newsContextDocs = newsRetriever.performNewsRetrieval(year, 4 , ticker, query.query)
        financialContextDocs = performFinancialRetrieval(year, ticker, query.query)
        response = queryLLM(query.query, newsContextDocs, financialContextDocs)
        
        return apiResponse(
                    body=response,
                    status=200,
                    message="success"
                )
    except Exception as e:
        return apiResponse(
                    body={"error": str(e)},
                    status=400,
                    message="Failure"
                )
    

    