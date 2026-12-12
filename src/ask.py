import os
import ollama
from search import build_index  
MODEL = os.getenv("RAG_MODEL", "llama3.2:3b")

RULES = """You answer questions about loan policies.
Use ONLY the context given. Do not use outside knowledge.
If the context does not answer the question, reply exactly: I don't know based on the policy documents.
If personal and business rules differ and the question names neither, give both.
Keep the answer short."""

def ask(collection, question):
    result = collection.query(query_texts=[question], n_results=4)
    context = "\n\n".join(result["documents"][0])
    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": RULES},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
        ],
        options={"temperature": 0},
    )
    sources = [f"{m['source']} - {m['section']}" for m in result["metadatas"][0]]
    return response["message"]["content"], sources

if __name__ == "__main__":
    collection = build_index()
    while question := input("\nQuestion (Enter to quit): ").strip():
        answer, sources = ask(collection, question)
        print(answer)
        print("Searched:", "; ".join(sources))