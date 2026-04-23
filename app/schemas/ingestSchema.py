from typing import Dict, List, Optional
from pydantic import BaseModel
from fastapi import UploadFile

class IngestSchema(BaseModel):
    company_name: str
    company_news: List[Dict]

class FinancialDataSchema(BaseModel):
    company_name: str
    company_news: List[Dict]
    income_statement: Optional[UploadFile] = None
    balance_sheet: Optional[UploadFile] = None
    cash_flow: Optional[UploadFile] = None


class metadata(BaseModel):
    company: str
    metric : str
    data_type : str
    year : int


class FinancialDocument(BaseModel):
    text: str
    metaData: metadata
