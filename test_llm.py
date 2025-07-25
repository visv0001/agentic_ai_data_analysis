# Send a user message (prompt) and print the model's response
from custom_llama import get_local_llm

llm = get_local_llm()
response = llm.invoke("What is the capital of France?")
print(response.content)
