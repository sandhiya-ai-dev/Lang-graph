from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()

print("API Key Loaded:", os.getenv("OPENAI_API_KEY") is not None)
print("Base URL Loaded:", os.getenv("OPENAI_API_BASE") is not None)

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_API_BASE")
)

response = client.responses.create(
    model="gpt-5.4-mini",
    input="Say hello"
)

print(response.output_text)