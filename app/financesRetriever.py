from dotenv import load_dotenv
load_dotenv()  
from langchain_pinecone import PineconeVectorStore
from langchain_pinecone.embeddings import PineconeEmbeddings

def performFinancialRetrieval(year , ticker, query):
    embeddings = PineconeEmbeddings(model = "llama-text-embed-v2")
    vectorStore = PineconeVectorStore(index_name="financial-rag-finances", embedding=embeddings , text_key="page_content")

    retriever = vectorStore.as_retriever(
        search_type="mmr",
       search_kwargs={
        "k": 5,
        "fetch_k": 25,
        "filter": {
            "$and": [
                {"year": {"$eq": year}},
                {"company": {"$eq": ticker}}
            ]
        }
    }
    )

    result = retriever.invoke(query)
    return result
