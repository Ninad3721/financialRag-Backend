from langchain_core.prompts.prompt import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community import chat_message_histories
from app.langchainModel import model

stringParser = StrOutputParser()
# shortTermMemory = chat_message_histories()
longTermSummary = ""
promptTemplate = PromptTemplate( template = """
You are a financial analyst AI.

Your task is to answer the user's question using ONLY the provided context.

The context contains two types of information:
1. Financial metrics across quarters
2. News articles related to the company

Your goal is to CONNECT the news events with the financial data and explain how the news may have influenced the financial metrics.

Guidelines:

1. Identify the relevant financial metric(s) mentioned in the financial context.
2. Extract the numeric values across quarters.
3. Calculate and describe the change between quarters (increase, decrease, percentage change if obvious).
4. Identify the news events that occurred around those time periods.
5. Explain how the news could have contributed to the observed financial changes.
6. Support every explanation with numbers from the financial data.

Important Rules:

- Use ONLY the provided context.
- If a connection between news and financial metrics is unclear, explicitly say so.
- Do NOT invent financial data or news events.
- Always reference the specific quarter/date when discussing financial changes.
- Always include numeric evidence.

Output Format:

Answer in the following structure:

Summary:
Brief answer to the user's question.

Financial Trend:
Describe the key financial metric and how it changed across quarters using numbers.

Relevant News:
Summarize the important news events and their timing.

Impact Analysis:
Explain the connection between the news and the financial change. Show how the numbers support the explanation.

Conclusion:
Final insight on how the news likely affected the financial metric.

----------------------------------------

User Question:
{query}

----------------------------------------

Financial Context:
{financial_context}

----------------------------------------

News Context:
{news_context}

----------------------------------------

Answer:
""", input_variables=["query", "news_context", "financial_context"])

def queryLLM(query, newsContextDocs , financialContextDocs):
    try:
        news_context = "\n".join([doc.page_content for doc in newsContextDocs])
        financial_context = "\n".join([doc.page_content for doc in financialContextDocs])
        
        chain = promptTemplate | model | stringParser

        result = chain.invoke({"query": query, "news_context": news_context, "financial_context": financial_context})
    
        return result
    except Exception as e:
        print(f"Error during queryLLM: {e}")
        return None
    
    
# def updateMemeroy():
#     global longTermSummary
#     if(len(shortTermMemory.messages) > 5):
#         prompt = PromptTemplate (prompt = """
#         You are a financial analyst assistant. Your task is to summarize the conversation history and update the long-term memory.
        
#         existing summary:
#         {longTermSummary}
        
#         New line:
#         {newLine}
        
#         Summary:
#         """ ,  input_variables=["longTermSummary", "newLine"])

#         chain = prompt | model | stringParser
#         result = chain.invoke({"longTermSummary": longTermSummary, "newLine": shortTermMemory.messages[-1].content})
#         longTermSummary = result
#         shortTermMemory.clear()
      