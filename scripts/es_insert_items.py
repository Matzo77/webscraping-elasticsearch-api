import csv, os
from elasticsearch import Elasticsearch

es = Elasticsearch(
    hosts=[{"host": "localhost", "port": 9200, "scheme": "http"}]
)

def create_index(index_name):
    if not es.indices.exists(index=index_name):
        es.indices.create(index=index_name)
        print(f"Index '{index_name}' created.")

def insert_data(index_name, csv_file_path):
    with open(csv_file_path, 'r') as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            es.index(index=index_name, body=row)

    print(f"Data from '{csv_file_path}' inserted into '{index_name}' index.")

if __name__ == "__main__":
    index_name = "courses"
    csv_file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "output.csv")

    create_index(index_name)
    insert_data(index_name, csv_file_path)
