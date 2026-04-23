import langchain_core
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser, StrOutputParser
from app.langchainModel import model
from langchain_pinecone import PineconeVectorStore,PineconeEmbeddings
import datetime
from dotenv import load_dotenv
load_dotenv()

def extract_news_query(query):
    """
    Extracts date and company name from the query using the llm model.
    If not provided, sets them to null.
    """
    parser = StrOutputParser()
    prompt = PromptTemplate(
        input_variables=["query"],
        template="""
        You are a financial news query router. Your task is to extract date from the query.
        If not provided, set date to null.
        
        Query: {query}

        if date is available, return date in YYYY-MM-DD format
        if date is not available, return null

        strictly answer in one word 
        """,
    )
    chain = prompt | model | parser
    result = chain.invoke({"query": query})
    return result

# creating mmr retriever

def performNewsRetrieval(queryYear , queryQuarter , ticker, query):
    embeddings = PineconeEmbeddings(model = "llama-text-embed-v2")
    newsVectorStore = PineconeVectorStore(index_name="financial-rag-news", embedding=embeddings ,text_key="page_content")
    retriever = newsVectorStore.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k": 5,
        "fetch_k": 25,
        "filter": {
            "$and": [
                {"year": {"$eq": queryYear}},
                {"quarter": {"$eq": queryQuarter}},
                {"company": {"$eq": ticker}}
            ]
        }
    }

)
    result = retriever.invoke(query)
    print(result)
    return result

