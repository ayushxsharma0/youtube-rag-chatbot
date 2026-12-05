# YouTube RAG Chatbot

A Retrieval-Augmented Generation (RAG) application that allows users to interact with YouTube videos through natural language questions. The application extracts video transcripts, converts them into vector embeddings, retrieves relevant context using FAISS, and generates context-aware answers using Groq-powered LLMs.

## Features

- **YouTube Transcript Extraction:** Fetches available English and Hindi transcripts using the YouTube Transcript API.
- **Text Chunking:** Splits transcripts into smaller, overlapping chunks using LangChain's Recursive Character Text Splitter.
- **Semantic Embeddings:** Generates 384-dimensional embeddings using the `all-MiniLM-L6-v2` Sentence Transformer model.
- **Vector Search:** Uses FAISS for efficient similarity-based retrieval of relevant transcript chunks.
- **Context-Aware Generation:** Uses Groq's LLM inference API to generate answers grounded in the retrieved video context.
- **Interactive Q&A:** Supports multiple questions about the same video within a single session.

## Tech Stack

| Component | Technology |
|---|---|
| Language | Python |
| LLM | Groq (GPT-OSS 120B) |
| LLM Framework | LangChain |
| Transcript Extraction | YouTube Transcript API |
| Text Splitting | RecursiveCharacterTextSplitter |
| Embedding Model | Sentence Transformers (all-MiniLM-L6-v2) |
| Vector Store | FAISS |
| Environment Management | Python-dotenv |

## Architecture

The application follows a Retrieval-Augmented Generation pipeline:

```text
             YouTube Video URL
                     |
                     v
          YouTube Transcript API
                     |
                     v
             Transcript Text
                     |
                     v
               Text Splitting
                     |
                     v
           Embedding Generation
                     |
                     v
              FAISS Index
                     |
                     |
       +-------------+-------------+
       |                           |
       v                           |
   User Question                   |
       |                           |
       v                           |
  Question Embedding               |
       |                           |
       v                           |
   FAISS Retrieval                 |
       |                           |
       v                           |
 Relevant Transcript Chunks -------+
                     |
                     v
              Prompt Template
                     |
                     v
                ChatGroq
                     |
                     v
              Generated Answer
```

## Project Structure

```text
youtube-rag-chatbot/
│
├── src/
│   ├── __init__.py
│   ├── loader.py
│   ├── splitter.py
│   ├── embeddings.py
│   ├── vectorstore.py
│   ├── retriever.py
│   └── generator.py
│
├── .env.example
├── .gitignore
├── main.py
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/ayushxsharma0/youtube-rag-chatbot.git

cd youtube-rag-chatbot
```

### 2. Create a virtual environment

Using Python 3.12:

```bash
py -3.12 -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

On Linux/macOS:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install youtube-transcript-api langchain langchain-core langchain-text-splitters langchain-groq langchain-community langchain-huggingface sentence-transformers faiss-cpu python-dotenv
```

### 4. Configure environment variables

Create a `.env` file in the project root by copying `.env.example`.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/keys).

**Note:** No YouTube API key or Hugging Face API key is required. The transcript library retrieves available transcripts, and the embedding model runs locally.

### 5. Run the application

```bash
python main.py
```

## Usage

1. Run the application.
2. Paste the URL of a YouTube video with an available transcript.
3. Wait for transcript extraction, chunking, embedding generation, and FAISS indexing.
4. Start asking questions about the video.
5. Type `exit` or `quit` to terminate the session.

Example:

```text
Enter YouTube video URL: https://www.youtube.com/watch?v=VIDEO_ID

Loading transcript...
Splitting transcript...
Created 45 chunks.
Loading embedding model...
Creating FAISS index...

YouTube Chatbot is ready!
Type 'exit' to quit.

You: What is the main topic of this video?

Bot: The video discusses ...

You: Explain the second concept in detail.

Bot: ...

You: exit
Goodbye!
```

*The output above is illustrative.*

## Implementation Details

### 1. Data Loading

The `YoutubeLoader` class extracts the video ID from the provided URL and fetches the available transcript using `youtube-transcript-api`. The transcript is converted into a LangChain Document with source metadata.

### 2. Text Splitting

The `TranscriptSplitter` class uses `RecursiveCharacterTextSplitter` to divide the transcript into manageable chunks.

Default configuration:

- Chunk Size: 1000 characters
- Chunk Overlap: 200 characters

### 3. Embedding Generation

The `EmbeddingModel` class uses `HuggingFaceEmbeddings` with the `sentence-transformers/all-MiniLM-L6-v2` model to generate 384-dimensional vector representations of transcript chunks.

### 4. Vector Storage

The `VectorStore` class uses FAISS to index document embeddings and associate them with their corresponding transcript chunks.

### 5. Retrieval

The `Retriever` class performs similarity-based retrieval to identify the four most relevant transcript chunks for a given user query.

### 6. Generation

The `Generator` class uses ChatGroq and LangChain's prompt templates to generate responses using the retrieved transcript context. The prompt instructs the LLM to avoid answering questions that cannot be supported by the provided context.

## Future Improvements

- Support multiple YouTube videos and maintain separate vector indexes.
- Implement persistent vector storage and index reuse across sessions.
- Add timestamp-based source citations for retrieved transcript chunks.
- Introduce a Streamlit-based interactive chat interface.
- Improve retrieval quality using metadata filtering and configurable retrieval strategies.
- Add conversation history for contextual follow-up questions.

## License

This project is intended for educational and learning purposes.