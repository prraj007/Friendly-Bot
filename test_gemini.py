import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY)

print("Testing Gemini API...")

start = time.time()

try:
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents="Reply with only: Hello Praveen!"
    )

    print("\nGemini Response:")
    print(response.text)

    print("\nTime taken:", round(time.time() - start, 2), "seconds")

except Exception as e:
    print("\nAPI ERROR:")
    print(type(e).__name__, str(e))
