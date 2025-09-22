from database.base import ChromaDB
from const import COLLECTION_NAME


if __name__ == "__main__":
    chroma_db = ChromaDB(collection_name=COLLECTION_NAME)
    query = "What are compliance rules for startups?"
    results = chroma_db.query(query)
    for result in results["documents"][0]:
        print(result)