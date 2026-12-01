import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import errors

# 1. Load the API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: Could not find GEMINI_API_KEY in .env file.")
    exit()

# 2. Initialize the AI
client = genai.Client(api_key=api_key)

print("Sending a test message to Gemini...")

# 3. Try up to 3 times if the server is busy
max_retries = 3
for attempt in range(max_retries):
    try:
        response = client.models.generate_content(
            model='gemini-3.8-flash', # Using the model Google demands
            contents='Reply with exactly this text: "API connection successful!"'
        )
        
        # If it succeeds, print and break out of the loop
        print("\n--- AI Response ---")
        print(response.text)
        break
        
    except errors.ServerError as e:
        # If we get a 503 error, wait and try again
        if attempt < max_retries - 1:
            print(f"Server is busy (Attempt {attempt + 1}/{max_retries}). Waiting 5 seconds...")
            time.sleep(5)
        else:
            print("Failed after 3 attempts. Google's servers are very busy right now.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        break