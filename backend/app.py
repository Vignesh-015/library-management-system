from flask import Flask, request, jsonify, send_from_directory
from sentence_transformers import SentenceTransformer, util
import json
import os
import numpy as np

app = Flask(__name__, static_folder='../frontend', static_url_path='/')
model = SentenceTransformer('all-MiniLM-L6-v2')

# Load data
with open('../data/books.json', 'r') as f:
    books = json.load(f)

# Create embeddings for descriptions
descriptions = [book['description'] for book in books]
embeddings = model.encode(descriptions, convert_to_tensor=True)

def retrieve(query, top_k=3):
    query_embedding = model.encode(query, convert_to_tensor=True)
    hits = util.semantic_search(query_embedding, embeddings, top_k=top_k)
    hits = hits[0] # Get first query results
    
    results = []
    for hit in hits:
        book = books[hit['corpus_id']]
        results.append({
            "title": book['title'],
            "author": book['author'],
            "description": book['description'],
            "score": hit['score']
        })
    return results

def generate_response(query, context):
    # In a full RAG system, this would call an LLM (e.g., OpenAI, Llama 2).
    # Since we want to keep it simple and local without heavy model weights or API keys:
    # We will simulate the generation by constructing a structured answer based on the top result.
    
    if not context:
        return "I couldn't find any relevant books in the library."
    
    top_book = context[0]
    return f"Based on your query '{query}', the most relevant book is '{top_book['title']}' by {top_book['author']}. It discusses: {top_book['description']}"

@app.route('/')
def home():
    return app.send_static_file('index.html')

@app.route('/api/add', methods=['POST'])
def add_book():
    data = request.json
    title = data.get('title')
    author = data.get('author')
    description = data.get('description')
    
    if not title or not description:
        return jsonify({"error": "Title and Description are required"}), 400
        
    new_id = len(books) + 1
    new_book = {
        "id": new_id,
        "title": title,
        "author": author,
        "description": description
    }
    books.append(new_book)
    
    # Update embeddings (re-encode all for simplicity in this demo)
    global embeddings
    descriptions = [b['description'] for b in books]
    embeddings = model.encode(descriptions, convert_to_tensor=True)
    
    # Save back to file
    with open('../data/books.json', 'w') as f:
        json.dump(books, f, indent=4)
        
    return jsonify({"message": "Book added successfully", "book": new_book})

@app.route('/api/query', methods=['POST'])
def query_library():
    data = request.json
    query = data.get('query', '')
    
    if not query:
        return jsonify({"error": "Query is required"}), 400
        
    retrieved_docs = retrieve(query)
    answer = generate_response(query, retrieved_docs)
    
    return jsonify({
        "results": retrieved_docs,
        "answer": answer
    })



if __name__ == '__main__':
    print("Starting Flask RAG Server...")
    print(f"Loaded {len(books)} books into the index.")
    app.run(debug=True, port=5000)
