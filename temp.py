from PyPDF2 import PdfReader

from processors.pdf_processor import PdfDataLoader


if __name__ == "__main__":
    reader = PdfReader("data/data1.pdf")
    pdf_loader = PdfDataLoader(reader)
    for page in pdf_loader.reader.pages:
        print(page.extract_text())