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

# 3. Read the files
with open("auth.py", "r") as f:
    code_content = f.read()

with open("auth.md", "r") as f:
    doc_content = f.read()

# 4. Create the prompt
prompt = f"""
You are an expert technical writer. 
I have a piece of Python code and its corresponding documentation.

Review the code and the documentation. 
Tell me if the documentation is stale (out of date) based on the code.

CODE:
{code_content}

DOCUMENTATION:
{doc_content}

Respond in exactly this format:
STATUS: [STALE or ACCURATE]
REASON: [Explain what is wrong in 1 sentence]
"""

print("Asking Gemini to review the code against the docs...")

# 5. Ask Gemini
max_retries = 3
for attempt in range(max_retries):
    try:
        response = client.models.generate_content(
            model='gemini-3.8-flash',
            contents=prompt
        )
        print("\n--- AI Analysis ---")
        print(response.text)
        break
    except errors.ServerError:
        if attempt < max_retries - 1:
            print(f"Server busy. Retrying in 5 seconds (Attempt {attempt+1}/{max_retries})...")
            time.sleep(5)
        else:
            print("Google servers are too busy. Try again later.")