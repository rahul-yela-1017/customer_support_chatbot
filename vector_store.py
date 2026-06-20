import chromadb
from sentence_transformers import SentenceTransformer
from faq_data import FAQS

model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.Client()

def build_vector_store():
    collection = client.get_or_create_collection("faqs")

    if collection.count() == 0:
        documents = []
        metadatas = []
        ids = []

        for i, faq in enumerate(FAQS):
            combined = f"Q: {faq['question']} A: {faq['answer']}"
            documents.append(combined)
            metadatas.append({
                "question": faq["question"],
                "answer": faq["answer"]
            })
            ids.append(f"faq_{i}")

        embeddings = model.encode(documents).tolist()
        collection.add(
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas,
            ids=ids
        )
        print(f"Loaded {len(FAQS)} FAQs into vector store")

    return collection

def search_faqs(query, top_k=3):
    collection = build_vector_store()

    query_embedding = model.encode([query]).tolist()
    results = collection.query(
        query_embeddings=query_embedding,
        n_results=top_k
    )

    relevant_faqs = []
    for i in range(len(results["documents"][0])):
        relevant_faqs.append({
            "question": results["metadatas"][0][i]["question"],
            "answer": results["metadatas"][0][i]["answer"],
            "relevance": round(1 - results["distances"][0][i], 2)
        })

    return relevant_faqs