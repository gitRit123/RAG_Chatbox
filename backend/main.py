from fastapi import FastAPI
import requests

from backend.rag import (
    retrieve_context,
    load_pdf_text,
    create_embeddings,
    save_faiss_index
)
from backend.guardrails import is_safe

# ✅ app MUST be defined BEFORE using @app
app = FastAPI()

# Load documents and build embeddings once
text = load_pdf_text("data/documents.pdf")
chunks, embeddings = create_embeddings(text)
save_faiss_index(embeddings)


@app.post("/chat")
def chat(query: str):
    if not is_safe(query):
        return {"answer": "❌ This question is not allowed."}

    try:
        context = retrieve_context(query, chunks)

        prompt = f"""
Answer ONLY using the context below.
If the answer is not in the context, say "I don't know".

Context:
{context}

Question:
{query}
"""

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "mistral",
                "prompt": prompt,
                "stream": False
            },
            timeout=120
        )

        if response.status_code != 200:
            return {"answer": "LLM failed to generate response"}

        data = response.json()
        return {"answer": data.get("response", "No response from model")}

    except Exception as e:
        return {"answer": f"Backend error: {e}"}
