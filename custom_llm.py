from langchain_community.chat_models import ChatOllama
import os
from dotenv import load_dotenv

load_dotenv()
print(os.getenv("OLLAMA_API_URL"))
model_name = "gss"
if model_name == "llama":
    model = "llama3.1:8b-instruct-q8_0"
    base_url = os.getenv("OLLAMA_API_URL")
    headers = {
        "X-Api-Key": os.getenv("OLLAMA_API_KEY"),
    }
if model_name == "phi":
    model = "phi3.5:latest"
    base_url = os.getenv("LOCAL_API_URL")
    headers = {}
if model_name == "qwen":
    model = "qwen2:7b"
    base_url = os.getenv("LOCAL_API_URL")
    headers = {}
if model_name == "deepseek":
    model = "deepseek-r1:7b"
    base_url = os.getenv("LOCAL_API_URL")
    headers = {}
if model_name == "gss":
    model = "gpt-oss:20b"
    base_url = os.getenv("LOCAL_API_URL")
    headers = {}


# Start a local Ollama instance with a specific model (e.g. llama3)
def get_local_llm():
    print(f"{model=}")
    llm = ChatOllama(
        model=model,
        base_url=base_url,
        headers=headers,
        temperature=0.3,
        seed=42,
    )
    return llm
