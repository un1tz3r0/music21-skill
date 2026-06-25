#!/usr/bin/env python3
import sys
import os
import pickle
import numpy as np

try:
    from sentence_transformers import SentenceTransformer
except ImportError:
    print("Error: sentence-transformers not found. Please run scripts/setup.sh first.")
    sys.exit(1)

if len(sys.argv) < 2:
    print("Usage: semantic_search_impl.py <query>")
    sys.exit(1)
query = sys.argv[1]

skill_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
assets_dir = os.path.join(skill_dir, 'assets')
embeddings_file = os.path.join(assets_dir, 'embeddings.pkl')

if not os.path.exists(embeddings_file):
    print("Error: Embeddings not found. Please run scripts/setup.sh first.")
    sys.exit(1)

model_cache_dir = os.path.join(assets_dir, 'model_cache')
os.environ['HF_HOME'] = model_cache_dir

# Load model (will be fast since it's cached)
model = SentenceTransformer('all-MiniLM-L6-v2', cache_folder=model_cache_dir)

# Load embeddings
with open(embeddings_file, 'rb') as f:
    data = pickle.load(f)

chunks = data['chunks']
embeddings = data['embeddings']

# Encode query
query_emb = model.encode([query])[0]

# Compute cosine similarities
norm_emb = np.linalg.norm(embeddings, axis=1, keepdims=True)
norm_emb[norm_emb == 0] = 1
normalized_embeddings = embeddings / norm_emb

norm_q = np.linalg.norm(query_emb)
if norm_q != 0:
    query_emb = query_emb / norm_q

similarities = np.dot(normalized_embeddings, query_emb)

# Get top 5 results
top_k = 5
top_indices = np.argsort(similarities)[::-1][:top_k]

print(f"Top {top_k} semantic search results for: '{query}'\n")
for i, idx in enumerate(top_indices):
    score = similarities[idx]
    chunk = chunks[idx]
    print(f"[{i+1}] Match Score: {score:.4f} | Source File: {chunk['file']}")
    print("-" * 60)
    print(chunk['text'])
    print("=" * 60 + "\n")
