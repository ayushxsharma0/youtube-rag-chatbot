
class Retriever:

    def __init__(self, vectorstore, k=4):

        self.retriever = vectorstore.as_retriever(
            search_type="similarity",
            search_kwargs={"k": k}
        )

    def retrieve(self, query):

        documents = self.retriever.invoke(query)

        return documents
