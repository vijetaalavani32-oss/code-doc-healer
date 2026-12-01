import os
import time
from dotenv import load_dotenv
import chromadb
from google import genai
from google.genai import errors

# 1. Setup
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
chroma_client = chromadb.PersistentClient(path="./chroma_db")
collection = chroma_client.get_or_create_collection(name="docs_collection")

def get_embedding(text):
    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=text,
    )
    return response.embeddings[0].values

# 2. Get the changed code
code_filename = "auth.py"
print(f"Developer updated {code_filename}. Checking for stale docs...")
new_code = open(code_filename, "r").read()

# 3. Search ChromaDB for the matching doc
code_embedding = get_embedding(new_code)
results = collection.query(
    query_embeddings=[code_embedding],
    n_results=1
)
matched_doc_filename = results['ids'][0][0]
matched_doc_content = results['documents'][0][0]

print(f"Found matching doc: {matched_doc_filename}")

# 4. Ask Gemini to fix the doc
prompt = f"""
You are an expert technical writer.
I have updated code and the old documentation.

CODE:
{new_code}

OLD DOCUMENTATION:
{matched_doc_content}

Rewrite the documentation so it perfectly matches the new code.
Preserve the original formatting (like markdown headers). 
Return ONLY the new documentation text. Do not include any extra conversation.
"""

print("Asking Gemini to rewrite the documentation...")

max_retries = 6
for attempt in range(max_retries):
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash-lite',
            contents=prompt
        )
        fixed_doc = response.text
        
        # 5. Save the fixed doc to a new file
        new_filename = matched_doc_filename.replace(".md", "_fixed.md")
        with open(new_filename, "w") as f:
            f.write(fixed_doc)
            
        print(f"\n✅ Success! Documentation fixed and saved to: {new_filename}")
        break
        
    except errors.ServerError:
        if attempt < max_retries - 1:
            print(f"Server busy. Retrying in 5 seconds (Attempt {attempt+1}/{max_retries})...")
            time.sleep(10)
        else:
            print("Google servers are too busy. Try again later.")