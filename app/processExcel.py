from datetime import date
import aiosqlite
import pandas as pd
import yfinance as yf
from langchain_core.prompts import PromptTemplate
from app.schemas.ingestSchema import FinancialDocument , metadata
from langchain_core.output_parsers import StrOutputParser
from app.database import get_connection

stringOutputParser = StrOutputParser()

def processBalanceSheet(ticker, year):
    try:
        print(f"Processing balance sheet for {ticker}... 📊")
        balance_sheet = yf.Ticker(ticker).quarterly_balance_sheet
        processedDataFrame = balance_sheet.loc[
            :, balance_sheet.columns.year == year
        ]

        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT quartersPresent FROM financesData WHERE company = ? AND year = ? AND document = ?",
                (ticker, year, "Balance Sheet")
            )
            result = cursor.fetchone()
        print(f"Result: {result}")
        quartersPresent = result[0] if result else 0
        newQuarters = len(processedDataFrame.columns) - quartersPresent

        if newQuarters > 0:
            processedDataFrame = processedDataFrame.iloc[:, -newQuarters:]
            print(processedDataFrame)
            documents = []
            for index, row in processedDataFrame.iterrows():
                documents.append(
                    FinancialDocument(
                        text=row_to_financial_text(row, ticker),
                        metaData=metadata(
                            company=ticker,
                            metric=index,
                            year=year,
                            data_type="Balance Sheet"
                        )
                    )
                )
            try:   
                if result is None:
                    with get_connection() as conn:
                        cursor = conn.cursor()
                        cursor.execute(
                            "INSERT INTO financesData (quartersPresent,company,year,document) VALUES (?, ? , ? , ? )",
                            (len(processedDataFrame.columns), ticker, year, "Balance Sheet")
                        )
                else:
                    with get_connection() as conn:
                        cursor = conn.cursor()
                        cursor.execute(
                            "UPDATE financesData SET quartersPresent = ? WHERE company = ? AND year = ? AND document = ?",
                            (len(processedDataFrame.columns), ticker, year, "Balance Sheet")
                        )

                print(f"Successfully processed {len(documents)} balance sheet documents! 💰")
                return documents
            except Exception as e:
                print(f"Error inserting/updating financesData for {ticker}: {e}")
                return []
            
    except Exception as e:
        print(f"Error processing balance sheet for {ticker}: {e}")
        return []
  

def processIncomeStatement(ticker, year):
    try:
        print(f"Processing income statement for {ticker}... 📈")
        incomeStatement = yf.Ticker(ticker).quarterly_income_stmt
        processedDataFrame = incomeStatement.loc[:, incomeStatement.columns.year == year]

        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT quartersPresent FROM financesData WHERE company = ? AND year = ? AND document = ?",
                (ticker, year, "Income Statement")
            )
            result = cursor.fetchone()

        print(f"Result: {result}")
        quartersPresent = result[0] if result else 0
        newQuarters = len(processedDataFrame.columns) - quartersPresent

        if newQuarters > 0:
            processedDataFrame = processedDataFrame.iloc[:, -newQuarters:]
            print(processedDataFrame)
            documents = []
            for index, row in processedDataFrame.iterrows():
                documents.append(
                    FinancialDocument(
                        text=row_to_financial_text(row, ticker),
                        metaData=metadata(
                            company=ticker,
                            metric=index,
                            year=year,
                            data_type="Income Statement"
                        )
                    )
                )
            try:
                if result is None:
                    with get_connection() as conn:
                        cursor = conn.cursor()
                        cursor.execute(
                            "INSERT INTO financesData (quartersPresent,company,year,document) VALUES (?, ? , ? , ? )",
                            (len(processedDataFrame.columns), ticker, year, "Income Statement")
                        )
                else:
                    with get_connection() as conn:
                        cursor = conn.cursor()
                        cursor.execute(
                            "UPDATE financesData SET quartersPresent = ? WHERE company = ? AND year = ? AND document = ?",
                            (len(processedDataFrame.columns), ticker, year, "Income Statement")
                        )

                print(f"Successfully processed {len(documents)} income statement documents! 📈")
                return documents
            except Exception as e:
                print(f"Error inserting/updating financesData for {ticker}: {e}")
                return []

    except Exception as e:
        print(f"Error processing income statement for {ticker}: {e}")
        return []

def processCashFlow(ticker, year):
    try:
        print(f"Processing cash flow for {ticker}... 💸")
        cashFlow = yf.Ticker(ticker).quarterly_cashflow
        processedDataFrame = cashFlow.loc[:, cashFlow.columns.year == year]

        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT quartersPresent FROM financesData WHERE company = ? AND year = ? AND document = ?",
                (ticker, year, "Cash Flow")
            )
            result = cursor.fetchone()

        print(f"Result: {result}")
        quartersPresent = result[0] if result else 0
        newQuarters = len(processedDataFrame.columns) - quartersPresent

        if newQuarters > 0:
            processedDataFrame = processedDataFrame.iloc[:, -newQuarters:]
            print(processedDataFrame)
            documents = []
            for index, row in processedDataFrame.iterrows():
                documents.append(
                    FinancialDocument(
                        text=row_to_financial_text(row, ticker),
                        metaData=metadata(
                            company=ticker,
                            metric=index,
                            year=year,
                            data_type="Cash Flow"
                        )
                    )
                )
            try:
                if result is None:
                    with get_connection() as conn:
                        cursor = conn.cursor()
                        cursor.execute(
                            "INSERT INTO financesData (quartersPresent,company,year,document) VALUES (?, ? , ? , ? )",
                            (len(processedDataFrame.columns), ticker, year, "Cash Flow")
                        )
                else:
                    with get_connection() as conn:
                        cursor = conn.cursor()
                        cursor.execute(
                            "UPDATE financesData SET quartersPresent = ? WHERE company = ? AND year = ? AND document = ?",
                            (len(processedDataFrame.columns), ticker, year, "Cash Flow")
                        )

                print(f"Successfully processed {len(documents)} cash flow documents! 💰")
                return documents
            except Exception as e:
                print(f"Error inserting/updating financesData for {ticker}: {e}")
                return []

    except Exception as e:
        print(f"Error processing cash flow for {ticker}: {e}")
        return []

def row_to_financial_text(row, ticker ):
    quarters = []
    
    for date, value in row.items():
        quarters.append(f"{date.date()}: {value}")

    quarter_text = ", ".join(quarters)

    return f"""
    {ticker} {row.name} across quarters:
    {quarter_text}.
    """

