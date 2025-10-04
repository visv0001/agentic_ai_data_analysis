import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2:7b"


def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,  # Set to True to stream tokens
    }
    response = requests.post(OLLAMA_URL, json=payload)
    response.raise_for_status()
    # For streamed responses, parse as they come in
    return response.json()["response"]


answer = query_ollama("Explain the meaning of life.")
print(answer)
