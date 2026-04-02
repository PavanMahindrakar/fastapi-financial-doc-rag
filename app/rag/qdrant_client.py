from qdrant_client import QdrantClient

client = QdrantClient(path="qdrant_data")

COLLECTION_NAME = "financial_docs"