import chromadb
from chromadb.utils import embedding_functions

from schemas.document import UpsertBatch
from const import QUERY_NUM_RESULTS


class ChromaDB:
    def __init__(self, collection_name: str):
        self.client = chromadb.PersistentClient(path="./chroma")
        self.embedder = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
        self.collection = self.client.get_or_create_collection(name=collection_name)

    def add_data(self, data: UpsertBatch):
        self.collection.add(**data.to_chroma_payload())

    def query(self, query: str):
        return self.collection.query(query_texts=[query], n_results=QUERY_NUM_RESULTS)

    def get_data(self, doc_id: str):
        return self.collection.get(where={"doc_id": doc_id})