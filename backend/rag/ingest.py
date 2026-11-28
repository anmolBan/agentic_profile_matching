import os

from parser.resume_parser import parse_resume
from rag.embedder import generate_embedding
from rag.vector_store import collection

RESUME_DIR = "data/resumes"


def ingest_resumes():
    files = os.listdir(RESUME_DIR)

    for idx, file in enumerate(files):
        path = os.path.join(RESUME_DIR, file)

        try:
            text = parse_resume(path)
            embedding = generate_embedding(text)

            collection.add(
                documents=[text],
                embeddings=[embedding],
                ids=[str(idx)],
                metadatas=[{"filename": file}],
            )

            print(f"Ingested {file}")

        except Exception as e:
            print(f"Error processing {file}: {e}")


if __name__ == "__main__":
    ingest_resumes()
