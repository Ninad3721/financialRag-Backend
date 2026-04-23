from datetime import datetime
import uuid
from langchain_core.documents.base import Document
import numpy as np
from app.pineconeConfig import finances_index, news_index
from app.database import get_connection

def createNewsDocuments(news):
    documents = []
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("CREATE TABLE IF NOT EXISTS newsData (Id TEXT UNIQUE PRIMARY KEY)")
        for index, document in enumerate(news):
            if not document.get("summary") or not document.get("summary").strip():
                print(f"Skipping document with empty summary: {document}")
                continue
            try:
                cursor.execute(
                    "INSERT OR IGNORE INTO newsData (Id) VALUES (?)",
                    (str(document["id"]),)
                )
                documents.append(
                    {
                        "_id": str(document["id"]),
                        "page_content": document["summary"] if document["summary"] else "NA",
                        "type": "news",
                        "company": document["related"],
                        "source": document["source"],
                        "date": datetime.fromtimestamp(document["datetime"]).isoformat(),
                        "year": datetime.fromtimestamp(document["datetime"]).year,
                        "month": datetime.fromtimestamp(document["datetime"]).month,
                        "quarter": (datetime.fromtimestamp(document["datetime"]).month - 1) // 3 + 1,
                        "day": datetime.fromtimestamp(document["datetime"]).day
                    }
                )
                if(index % 50 == 0):
                    conn.commit()

            except Exception as e:
                print(f"Failed to create document {document.get('summary', 'unknown')}. Error: {e}")
                continue
        conn.commit()
    return documents

def createFinancialDocuments(financials):
    if financials is None:
        return []
    documents = []
    for document in financials:
        documents.append(
            {
                "_id": str(uuid.uuid4())[:6],
                "page_content": document.text,
                "company": document.metaData.company,
                "metric": document.metaData.metric,
                "data_type": document.metaData.data_type,
                "year": document.metaData.year,
            }
        )
    return documents


def batch_records(records, batch_size=96):
    for i in range(0, len(records), batch_size):
        yield records[i:i + batch_size]
    
def vectorizeNewsDocuments(documents):
    print("Starting news vectorization process...")
    if(len(documents) == 0):
        print("No documents to vectorize")
        return
    for part in batch_records(documents, 96):
        print(f"Processing batch of {len(part)} documents")
        news_index.upsert_records("__default__", part)

    print("News vectorization completed successfully! 📈")
    return news_index

def vectorizeFinancialDocuments(documents):
    print("Starting financials vectorization process...")
    for part in batch_records(documents, 96):
        print(f"Processing batch of {len(part)} documents")
        finances_index.upsert_records("__default__", part)
    print("Financials vectorization completed successfully! 💸")
    return finances_index

