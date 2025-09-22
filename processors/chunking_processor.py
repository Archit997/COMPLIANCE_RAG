from typing import List

class Chunker:
    def __init__(self, chunk_size: int, chunk_overlap: int):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def get_chunks_texts(self, text: str) -> List[str]:
        list_of_words = text.split()
        return [list_of_words[max(0, i - self.chunk_overlap): min(i + self.chunk_size + self.chunk_overlap, len(list_of_words))] for i in range(0, len(list_of_words), self.chunk_size)]