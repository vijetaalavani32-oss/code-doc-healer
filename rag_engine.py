import os
from dotenv import load_dotenv
import chromadb
from google import genai

# 1. Load API Key
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# 2. Setup ChromaDB (This saves a folder called 'chroma_db' in your project)
chroma_client = chromadb.PersistentClient(path="./chroma_db")
collection = chroma_client.get_or_create_collection(name="docs_collection")

# 3. Function to get embeddings from Gemini
def get_embedding(text):
    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=text,
    )
    return response.embeddings[0].values

print("1. Reading files and generating embeddings (this might take a few seconds)...")

# 4. Add our documentation to the database
docs = {
    "auth.md": open("auth.md", "r").read(),
    "database.md": open("database.md", "r").read()
}

for filename, content in docs.items():
    # Turn the text into numbers (embeddings)
    embedding = get_embedding(content)
    
    # Save to ChromaDB
    collection.upsert(
        ids=[filename],
        embeddings=[embedding],
        documents=[content]
    )

print("2. Successfully saved docs to ChromaDB!")

# 5. Test the search!
print("\n3. Testing the search...")

# Let's pretend a developer just changed 'auth.py'. 
# We will use the text of auth.py to search for the matching docs.
changed_code = open("auth.py", "r").read()
code_embedding = get_embedding(changed_code)

# Ask ChromaDB: "Which doc matches this code best?"
results = collection.query(
    query_embeddings=[code_embedding],
    n_results=1 # Get the top 1 match
)

print(f"\n--- Search Results ---")
print(f"We changed code. Which doc matches it?")
print(f"Best Match: {results['ids'][0][0]}")