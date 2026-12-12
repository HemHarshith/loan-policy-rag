import chromadb
from chunk import load_chunks

def build_index():
    chunks = load_chunks()
    client = chromadb.Client()
    collection = client.create_collection("policies", metadata={"hnsw:space": "cosine"})
    collection.add(
        ids=[str(i) for i in range(len(chunks))],
        documents=[c["text"] for c in chunks],
        metadatas=[{"source": c["source"], "section": c["section"]} for c in chunks],
    )
    return collection

if __name__ == "__main__":
    collection = build_index()
    question = input("Question: ")
    result = collection.query(query_texts=[question], n_results=3)
    for meta, distance in zip(result["metadatas"][0], result["distances"][0]):
        print(f"{distance:.2f}  {meta['source']} - {meta['section']}")