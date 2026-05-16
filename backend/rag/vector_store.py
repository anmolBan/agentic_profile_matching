import chromadb

client = chromadb.PersistentClient(path="vector_store")

collection = client.get_or_create_collection(
    name="resume_embeddings"
)