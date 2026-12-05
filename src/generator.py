
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os


class Generator:

    def __init__(self):

        self.llm = ChatGroq(
            model="openai/gpt-oss-120b",
            temperature=0,
            api_key=os.getenv("GROQ_API_KEY")
        )

        self.prompt = ChatPromptTemplate.from_template(
            """
            You are a helpful YouTube video assistant.

            Answer the user's question using ONLY the
            provided transcript context.

            If the answer is not available in the context,
            clearly say that the information is not available
            in the video transcript.

            Context:
            {context}

            Question:
            {question}

            Answer:
            """
        )

        self.chain = self.prompt | self.llm | StrOutputParser()

    def generate(self, question, documents):

        context = "\n\n".join(
            doc.page_content for doc in documents
        )

        response = self.chain.invoke({
            "context": context,
            "question": question
        })

        return response
