from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
from pypdf import PdfReader

# Load embedding model once
model = SentenceTransformer("all-MiniLM-L6-v2")


def load_pdf_text(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text


def create_embeddings(text):
    # Simple chunking (you can improve later)
    chunks = text.split("\n")
    embeddings = model.encode(chunks)
    return chunks, embeddings


def save_faiss_index(embeddings):
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(np.array(embeddings))
    faiss.write_index(index, "embeddings/index.faiss")
    return index


# ✅ THIS IS THE FUNCTION YOU ASKED ABOUT
def retrieve_context(query, chunks):
    index = faiss.read_index("embeddings/index.faiss")
    q_emb = model.encode([query])
    D, I = index.search(np.array(q_emb), k=3)
    return [chunks[i] for i in I[0]]
