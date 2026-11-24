from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer

from load_data import load_data

CHROMA_PATH = Path(__file__).parent / "chroma_db"
COLLECTION_NAME = "yokai"
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def build_vector_store():
    docs = load_data()

    texts = [doc.page_content for doc in docs]
    metadatas = [doc.metadata for doc in docs]
    ids = [f"yokai_{i}" for i in range(len(docs))]

    model = SentenceTransformer(MODEL_NAME)
    client = chromadb.PersistentClient(path=str(CHROMA_PATH))
    collection = client.get_or_create_collection(name=COLLECTION_NAME)

    embeddings = model.encode(texts, show_progress_bar=True).tolist()

    collection.upsert(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas,
    )

    print(f"Stored {collection.count()} yokai in '{COLLECTION_NAME}'")
    return collection


if __name__ == "__main__":
    print(build_vector_store())