import os
from pinecone import Pinecone

pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))

news_index = pc.Index(host = "https://financial-rag-news-tunuudp.svc.aped-4627-b74a.pinecone.io")
finances_index = pc.Index(host = "https://financial-rag-finances-tunuudp.svc.aped-4627-b74a.pinecone.io")

if not pc.has_index("financial-rag-news"):
    pc.create_index(
        name="financial-rag-news",
        dimension=1024,
        metric="cosine",
        spec=ServerlessSpec(cloud="aws", region="us-east-1"),
    )

if not pc.has_index("financial-rag-finances"):
    pc.create_index(
        name="financial-rag-finances",
        dimension=1024,
        metric="cosine",
        spec=ServerlessSpec(cloud="aws", region="us-east-1"),
    )