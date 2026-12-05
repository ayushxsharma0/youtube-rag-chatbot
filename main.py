

from dotenv import load_dotenv
import os

from src.loader import YoutubeLoader
from src.splitter import TranscriptSplitter
from src.embeddings import EmbeddingModel
from src.vectorstore import VectorStore
from src.retriever import Retriever
from src.generator import Generator


def main():

    load_dotenv()

    if not os.getenv("GROQ_API_KEY"):
        raise ValueError("GROQ_API_KEY not found in .env")

    # 1. Get YouTube URL
    url = input("Enter YouTube video URL: ").strip()

    # 2. Load transcript
    print("\nLoading transcript...")
    loader = YoutubeLoader()
    documents = loader.load(url)

    # 3. Split transcript
    print("Splitting transcript...")
    splitter = TranscriptSplitter()
    chunks = splitter.split(documents)

    print(f"Created {len(chunks)} chunks.")

    # 4. Initialize embedding model
    print("Loading embedding model...")
    embedding_model = EmbeddingModel()
    embeddings = embedding_model.get_embeddings()

    # 5. Create FAISS vector store
    print("Creating FAISS index...")
    vector_store = VectorStore(embeddings)
    db = vector_store.create_vectorstore(chunks)

    # 6. Initialize retriever
    retriever = Retriever(db, k=4)

    # 7. Initialize generator
    generator = Generator()

    print("\nYouTube Chatbot is ready!")
    print("Type 'exit' to quit.\n")

    # 8. Continuous question-answering loop
    while True:

        question = input("You: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        if not question:
            continue

        # Retrieve relevant documents
        relevant_docs = retriever.retrieve(question)

        # Generate answer
        answer = generator.generate(
            question,
            relevant_docs
        )

        print(f"\nBot: {answer}\n")


if __name__ == "__main__":
    main()
