from PyPDF2 import PdfReader
from typing import Iterator 

class PdfDataLoader:
    def __init__(self, reader: PdfReader):
        self.reader = reader
        self.num_pages = len(reader.pages)

    def __iter__(self) -> Iterator[str]:
        for page in self.reader.pages:
            yield page.extract_text().strip()


class PdfProcessor:

    @staticmethod
    def load_pdf(pdf_path: str) -> PdfDataLoader:
        reader = PdfReader(pdf_path)
        return PdfDataLoader(reader)