# Self-Healing Technical Documentation
### An AI-Powered CI/CD Pipeline for Automated Doc Synchronization

## 📌 The Problem
In software engineering, documentation is constantly getting out of sync with the codebase. When developers update code (e.g., changing a function's parameters), they often forget to update the corresponding Markdown documentation. This leads to "stale docs," causing confusion, onboarding delays, and bugs.

## 💡 The Solution
This project is an automated **GitHub Action** pipeline that acts as a self-healing mechanism for technical documentation. 

Whenever a Python file is pushed to the repository, the workflow triggers. It uses **Vector Embeddings (RAG)** to automatically figure out which documentation file is mathematically related to the changed code. It then feeds both the new code and the old documentation to **Google Gemini (LLM)**, which rewrites the documentation to perfectly match the new code and automatically commits the fixed file back to the repository.

## 🏗️ System Architecture
1. **Trigger:** Developer pushes code changes to GitHub.
2. **Vector Database (ChromaDB):** Turns code and docs into embeddings. When code changes, it finds the most relevant doc using cosine similarity.
3. **LLM Generation (Google Gemini):** Compares the old doc with the new code and generates the corrected Markdown.
4. **Auto-Commit:** The GitHub bot commits the new `_fixed.md` file back to the repo.

## 🛠️ Tech Stack
*   **Language:** Python 3.11
*   **LLM:** Google Gemini API (`gemini-3.5-flash-lite`)
*   **Vector Database:** ChromaDB
*   **CI/CD:** GitHub Actions
*   **Libraries:** `google-genai`, `chromadb`, `python-dotenv`

## 🚀 How to use this Repository
1. Clone the repo.
2. Set your `GEMINI_API_KEY` in a local `.env` file.
3. Install dependencies: `pip install -r requirements.txt`
4. Run the local RAG engine: `python rag_engine.py`
5. Test the auto-fixer: `python auto_fixer.py`

## ⚙️ How the GitHub Action Works
This repository is configured with a workflow file (`.github/workflows/auto-fix-docs.yml`). 
*   It requires the `GEMINI_API_KEY` to be set in **GitHub Secrets**.
*   It builds the vector database on the fly.
*   It checks for stale docs and auto-commits the fixes using the `Doc-Healer Bot`.

---
*Built as a Final Year Project demonstrating RAG, CI/CD automation, and LLM integration.*