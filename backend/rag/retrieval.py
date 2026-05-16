from rag.embedder import generate_embedding
from rag.vector_store import collection


def retrieve_candidates(job_description, top_k=10):
    embedding = generate_embedding(job_description)

    results = collection.query(
        query_embeddings=[embedding],
        n_results=top_k
    )

    candidates = []

    for i in range(len(results["documents"][0])):
        candidates.append({
            "resume": results["documents"][0][i],
            "metadata": results["metadatas"][0][i]
        })

    return candidates