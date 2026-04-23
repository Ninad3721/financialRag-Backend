import os
from langchain_huggingface import HuggingFaceEndpoint
from langchain import chat_models
from langchain_huggingface.chat_models import ChatHuggingFace
print("Initializing HuggingFace model... ")
endpoint = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    temperature=0.1,
    max_new_tokens=512,
    do_sample=False,
    repetition_penalty=1.03,
    huggingfacehub_api_token=os.getenv("HUGGINGFACE_API_TOKEN")
)

print(f"HuggingFace API Token: {os.getenv('FINNHUB_API_KEY')}")
print("Creating ChatHuggingFace model...")
model = ChatHuggingFace(llm=endpoint)
print("Model initialized successfully! ")


