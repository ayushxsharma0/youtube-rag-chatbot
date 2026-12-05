
from langchain_community.vectorstores import FAISS


class VectorStore:

    def __init__(self, embeddings):
        self.embeddings = embeddings
        self.vectorstore = None

    def create_vectorstore(self, documents):

        self.vectorstore = FAISS.from_documents(
            documents=documents,
            embedding=self.embeddings
        )

        return self.vectorstore

    def save_vectorstore(self, path="faiss_index"):

        if self.vectorstore is None:
            raise ValueError("Vector store has not been created")

        self.vectorstore.save_local(path)

    def load_vectorstore(self, path="faiss_index"):

        self.vectorstore = FAISS.load_local(
            path,
            self.embeddings,
            allow_dangerous_deserialization=True
        )

        return self.vectorstore
