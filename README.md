# Simple Library RAG System

This is a simple Library Management System powered by RAG (Retrieval-Augmented Generation).
It allows you to search for books conceptually rather than just by keywords.

## Structure

- `backend/`: Python Flask server
  - `app.py`: Main application logic
  - `data/books.json`: Library database
- `frontend/`: HTML/CSS/JS UI

## Setup

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the Server**:
    ```bash
    cd backend
    python app.py
    ```

3.  **Use the App**:
    Open [http://localhost:5000](http://localhost:5000) in your browser.

## How it Works

1.  **Indexing**: On startup, the system loads book descriptions and converts them into vector embeddings using `sentence-transformers` (model: `all-MiniLM-L6-v2`).
2.  **Retrieval**: When you ask a question, your query is converted to a vector and compared against the book vectors to find the most semantically similar books.
3.  **Generation**: The system constructs a response based on the most relevant book found. (Note: For a full generative experience, you can integrate OpenAI or a local LLM like Llama 2 in `backend/app.py`).

## Tech Stack

- **Backend**: Flask, Sentence-Transformers, NumPy
- **Frontend**: HTML5, Vanilla CSS (Glassmorphism), JavaScript
