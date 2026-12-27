from sentence_transformers import SentenceTransformer
from pathlib import Path
import chromadb

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
CHROMA_PATH = Path(__file__).resolve().parent.parent / "ingestion" / "chroma_db"
COLLECTION_NAME = "yokai"

def retrieve_answers(question, n_results=2):
  model = SentenceTransformer(MODEL_NAME)
  client = chromadb.PersistentClient(path=str(CHROMA_PATH))
  collection = client.get_or_create_collection(name=COLLECTION_NAME)

  question_embedding = model.encode(question).tolist()

  search = collection.query(
    query_embeddings=[question_embedding],
    n_results=n_results
  )

  return search["documents"][0] if search.get("documents") else []