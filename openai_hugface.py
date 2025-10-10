import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


def get_huggingface_llm():
    """
    Initialize and return a Hugging Face LLM client for GPT-OSS model
    
    Returns:
        OpenAI: Configured OpenAI client for Hugging Face
    """
    model = "openai/gpt-oss-20b:fireworks-ai"
    
    print(f"Initializing Hugging Face LLM with model: {model}")
    
    client = OpenAI(
        base_url="https://router.huggingface.co/v1",
        api_key=os.getenv("HF_TOKEN"),
    )
    
    return client, model


def call_huggingface_llm(messages, temperature=0.3, max_tokens=1000):
    """
    Call Hugging Face LLM with given messages
    
    Args:
        messages (list): List of message dictionaries with 'role' and 'content'
        temperature (float): Temperature for response generation (0.0 to 1.0)
        max_tokens (int): Maximum tokens in response
    
    Returns:
        str: The LLM response content
    """
    client, model = get_huggingface_llm()
    
    completion = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
    )
    
    return completion.choices[0].message.content


# Example usage
if __name__ == "__main__":
    # Test the function
    messages = [{"role": "user", "content": "What is the capital of France?"}]
    
    response = call_huggingface_llm(messages)
    print(f"Response: {response}")


