import os
import time
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in .env file")

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.0-flash-lite")
def ask_agent(prompt, retries=3):
    for attempt in range(retries):
        try:
            response = model.generate_content(prompt)
            return response.text

        except Exception as e:
            error_msg = str(e)

            print(f"API Error: {error_msg}")

            if "429" in error_msg or "quota" in error_msg.lower():
                wait_time = 5 * (attempt + 1)
                time.sleep(wait_time)
                continue

            return f"⚠️ API Error:\n{error_msg}"

    return "⚠️ API quota/rate limit reached. Check your Gemini API key and billing."