from dotenv import load_dotenv
import os
from google import genai

# load variables from .env file
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise SystemExit("No GEMINI_API_KEY found in your .env file")

# initialize Gemini client (it picks up your API key automatically)
client = genai.Client()

# make a simple request
resp = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Hello Gemini! Write me one fun fact about AI."
)

print("---- MODEL OUTPUT ----")
print(resp.text)
