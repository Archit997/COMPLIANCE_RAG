from scripts.feed_data import DataFeeder
from const import COLLECTION_NAME


if __name__ == "__main__":
    feeder = DataFeeder(collection_name=COLLECTION_NAME, pdf_path="data/data1.pdf", chunk_size=20, chunk_overlap=3, doc_id=1)
    feeder.feed_data()
    print("Data fed successfully")