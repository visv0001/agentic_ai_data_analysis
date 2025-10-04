url = "https://ml-llm-api-gpu.use.eks.mcap.sip.prod.cloud.synchronoss.net/api/chat"
api_key = "mPt3X5N_dY9W"
headers = {"Content-Type": "application/json"}
import requests

headers["X-Api-Key"] = api_key


payload = {
    "model": "llama3.1:8b-instruct-q8_0",
    "stream": False,
    "options": {"temperature": 1.0},
    "messages": [
        {
            "role": "system",
            "content": "You are an AI assistant that follows instruction extremely well.",
        },
        {"role": "user", "content": "hi"},
    ],
}
response = requests.post(url, headers=headers, json=payload)
print(response)
