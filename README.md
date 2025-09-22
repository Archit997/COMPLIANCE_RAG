### RegRoute

A minimal PDF → chunks → embeddings → query workflow using ChromaDB. Feed a PDF into a persistent Chroma collection, then ask questions against the embedded chunks.

---

## Requirements
- Python 3.10+
- macOS/Linux/Windows
- Recommended: a virtual environment

Python packages (installed below):
- chromadb
- sentence-transformers (pulled via Chroma embedding function)
- PyPDF2
- pydantic

---

## Quickstart

1) Create and activate a virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
```

2) Install dependencies
```bash
pip install -U pip
pip install chromadb sentence-transformers PyPDF2 pydantic
```

3) Place your PDF in `data/`
- Default sample path used by the scripts is `data/data1.pdf`.

4) Feed data (chunk + embed + upsert into Chroma)
```bash
python add_data.py
```
If successful, you should see "Data fed successfully" and a `chroma/` directory created for the persistent DB.

5) Ask a question
```bash
python ask_query.py
```
This prints the top matching chunk texts to stdout.

---

## What the scripts do

- `add_data.py`
  - Uses `scripts/feed_data.py` → `DataFeeder` to:
    - Load the PDF with `processors/pdf_processor.py` (PyPDF2)
    - Split into overlapping word chunks with `processors/chunking_processor.py`
    - Embed and upsert into Chroma via `database/base.py`
  - The collection name comes from `const.py` (`COLLECTION_NAME`).

- `ask_query.py`
  - Opens the same Chroma collection and runs a semantic query.
  - The number of results is controlled by `QUERY_NUM_RESULTS` in `const.py`.

---

## Configuration

- Collection and query count: edit `const.py`
```python
COLLECTION_NAME = "reg_kb"
QUERY_NUM_RESULTS = 10
```

- Feeding parameters: edit `add_data.py` (calls `DataFeeder`) or `scripts/feed_data.py`
```python
# add_data.py
feeder = DataFeeder(
    collection_name=COLLECTION_NAME,
    pdf_path="data/data1.pdf",  # change to your file
    chunk_size=20,               # words per chunk
    chunk_overlap=3,             # overlapping words between chunks
    doc_id=1                     # numeric identifier for your document
)
```

- Persistent DB path
  - The Chroma persistent directory is `./chroma` (see `database/base.py`). Delete this folder to reset the DB.

---

## Example: index and query a different PDF

1) Copy your file to `data/your_report.pdf`.
2) Update `pdf_path` in `add_data.py` to `data/your_report.pdf` and optionally change `doc_id`.
3) Run:
```bash
python add_data.py
python ask_query.py
```
4) Optionally, edit the example query in `ask_query.py`.

---
## Troubleshooting
- No results or irrelevant output:
  - Ensure you fed the same collection you query (`COLLECTION_NAME`).
  - Increase `QUERY_NUM_RESULTS` or adjust `chunk_size`/`chunk_overlap`.
- Need a fresh start: remove the `chroma/` folder to clear the DB.
- Import errors: confirm your virtual environment is active and `pip install` ran successfully.

---

## Project layout (key files)
- `add_data.py`: feed a PDF into Chroma
- `ask_query.py`: query the collection
- `scripts/feed_data.py`: `DataFeeder` orchestration
- `database/base.py`: Chroma client, embedder, and CRUD
- `processors/pdf_processor.py`: PDF loader
- `processors/chunking_processor.py`: simple word chunking
- `schemas/document.py`: pydantic models and payload shaping
- `const.py`: collection name and default query results
- `chroma/`: persistent DB (created after first run)
