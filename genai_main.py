import os
from google import genai

client = genai.Client()

key = os.getenv("GEMINI_API_KEY")


response = client.models.generate_content(
    model="gemini-2.5-flash-lite", 
    contents="Explain the concept of an API key.",
    config = {"max_output_tokens" : 500,
    "temperature" : 0.7
    }
)

print(response.text)