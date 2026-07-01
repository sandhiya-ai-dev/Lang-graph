from dotenv import load_dotenv
import os
from openai import AzureOpenAI

load_dotenv()

print("API KEY LOADED :", bool(os.getenv("OPENAI_API_KEY")))
print("API BASE       :", os.getenv("OPENAI_API_BASE"))

try:

    client = AzureOpenAI(
        api_key=os.getenv("OPENAI_API_KEY"),
        azure_endpoint=os.getenv("OPENAI_API_BASE"),
        api_version="2024-12-01-preview"
    )

    response = client.chat.completions.create(
        model="gpt-4.1-mini-154031",
        messages=[
            {
                "role": "user",
                "content": "Say hello"
            }
        ]
    )

    print("\nSUCCESS:")
    print(response.choices[0].message.content)

except Exception as e:

    print("\nERROR:")
    print(type(e).__name__)
    print(str(e))