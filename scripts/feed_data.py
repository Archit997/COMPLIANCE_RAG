from typing import List

from schemas.document import Chunk, UpsertBatch
from const import COLLECTION_NAME
from database.base import ChromaDB
from processors.pdf_processor import PdfProcessor
from processors.chunking_processor import Chunker


class DataFeeder:
    def __init__(self, collection_name: str, pdf_path: str, chunk_size: int, chunk_overlap: int, doc_id: int):
        self.pdf_path = pdf_path
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.doc_id = doc_id
        self.collection_name = collection_name
    def get_chunks(self) -> List[Chunk]:
        pdf_loader = PdfProcessor.load_pdf(self.pdf_path)
        chunking_processor = Chunker(self.chunk_size, self.chunk_overlap)

        chunks: List[Chunk] = []

        chunk_index = 0

        for page in pdf_loader:
            chunks_texts = chunking_processor.get_chunks_texts(page)
            for text in chunks_texts:
                space_separated_text = " ".join(text)
                print(space_separated_text)
                chunk = Chunk(id=Chunk.make_id(self.doc_id, chunk_index), doc_id=self.doc_id, chunk_index=chunk_index, text=space_separated_text)
                chunk_index += 1
                chunks.append(chunk)
        return chunks

    def upsert_data(self, chunks: List[Chunk]):
        chroma_db = ChromaDB(collection_name=self.collection_name)
        chroma_db.add_data(UpsertBatch(chunks=chunks, doc_id=self.doc_id))

    def feed_data(self):
        chunks = self.get_chunks()
        self.upsert_data(chunks)