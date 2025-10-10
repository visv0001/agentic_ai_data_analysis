import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class HuggingFaceLLM:
    def __init__(self):
        self.model_name = "openai/gpt-oss-20b:fireworks-ai"
        self.client = OpenAI(
            base_url="https://router.huggingface.co/v1",
            api_key=os.getenv("HF_TOKEN"),
        )

    def invoke(self, messages, temperature=0.3, max_tokens=1000):
        completion = self.client.chat.completions.create(
            model=self.model_name,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        return completion.choices[0].message

def get_huggingface_llm():
    """Return an object with an invoke method for Hugging Face LLM."""
    return HuggingFaceLLM()
