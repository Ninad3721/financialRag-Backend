from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser, StrOutputParser
from langchainModel import model
from schemas.retrieverSchemas import routingResponse

def route_query(query: str):
    
    prompt = PromptTemplate(
        template="""
        You are a financial query router. Your task is to determine if the user's query is related to financial data or general knowledge.
        
        If the query is related to financial data, return "financial".
        If the query is related to news, return "news".
        If the query is related to both financial data and news, return "hybrid".
        
        Query: {query}

        strictly answer in one word only among the following: financial, news, hybrid
        """,
        input_variables=["query"]
    )
    #Hugging face models do not allow PydanticOutputParser
    # parser = PydanticOutputParser(pydantic_object=routingResponse)
    # chain = prompt | model | parser
    
    parser = StrOutputParser()
    chain = prompt | model | parser
    return chain.invoke({"query": query})


print(route_query("What is the stock price of Apple?"))

