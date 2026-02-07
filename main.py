from src.load_docs import load_documents
from src.chunking import chunk_documents
from src.embeddings import get_embedding_model
from src.vector_store import create_vector_store
from src.rag_pipeline import build_rag_chain

print("🔹 Loading documents...")
docs = load_documents()
print(f"🔹 Loaded {len(docs)} documents")

print("🔹 Chunking documents...")
chunks = chunk_documents(docs)
print(f"🔹 Created {len(chunks)} chunks")

print("🔹 Creating embeddings and vector store...")
embedding = get_embedding_model()
vector_store = create_vector_store(chunks, embedding)

print("🔹 Building RAG pipeline...")
rag = build_rag_chain(vector_store)

print("\n✅ RAG system is ready!")
print("👉 Ask a question (type 'exit' to quit)\n")

while True:
    question = input("Question: ")
    if question.lower() == "exit":
        break

    answer = rag.invoke(question)
    print("\nAnswer:")
    print(answer)
    print("-" * 50)
