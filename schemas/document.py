from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
import hashlib

from const import COLLECTION_NAME


class Document(BaseModel):
    doc_id: str = Field(..., description="Unique ID for document")
    title: Optional[str] = Field(None, description="Optional title")
    text: str = Field(..., description="Text of the document")

class Chunk(BaseModel):
    id: str = Field(..., description="Stable unique ID for the chunk")
    doc_id: int = Field(..., description="Foreign key to Document.doc_id")
    chunk_index: int = Field(..., description="0-based order of this chunk within the document")
    text: str = Field(..., description="Chunk text")

    @staticmethod
    def make_id(doc_id: int, chunk_index: int) -> str:
        """Deterministic ID (doc_id + chunk_index)."""
        raw = f"{doc_id}:{chunk_index}"
        short = hashlib.sha1(raw.encode("utf-8")).hexdigest()[:16]
        return f"{doc_id}#c{chunk_index}-{short}"

class UpsertBatch(BaseModel):
    collection_name: str = COLLECTION_NAME
    chunks: List[Chunk]

    def to_chroma_payload(self) -> Dict[str, Any]:
        return {
            "ids": [c.id for c in self.chunks],
            "documents": [c.text for c in self.chunks],
            "metadatas": [{"doc_id": c.doc_id, "chunk_index": c.chunk_index} for c in self.chunks],
        }