from langchain_community.chat_models import ChatOllama
import os
from dotenv import load_dotenv

load_dotenv()


# Start a local Ollama instance with a specific model (e.g. llama3)
def get_local_llm():
    llm = ChatOllama(
        model="llama3.1:8b-instruct-q8_0",
        base_url=os.getenv("OLLAMA_API_URL"),
        headers={
            "X-Api-Key": os.getenv("OLLAMA_API_KEY"),
        },
        temperature=1,
        seed=42,
    )
    return llm
