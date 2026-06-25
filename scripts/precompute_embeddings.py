#!/usr/bin/env python3
import os
import pickle

try:
    from sentence_transformers import SentenceTransformer
except ImportError:
    import sys
    print("Error: sentence-transformers not found. Are you running this inside the virtualenv?")
    sys.exit(1)

skill_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
reference_md = os.path.join(skill_dir, 'reference', 'REFERENCE.md')
assets_dir = os.path.join(skill_dir, 'assets')
os.makedirs(assets_dir, exist_ok=True)

model_cache_dir = os.path.join(assets_dir, 'model_cache')
os.environ['HF_HOME'] = model_cache_dir

print("Loading model and caching to assets directory...")
model = SentenceTransformer('all-MiniLM-L6-v2', cache_folder=model_cache_dir)

print("Reading reference documentation...")
with open(reference_md, 'r', encoding='utf-8') as f:
    text = f.read()

chunks = []
current_file = "Unknown"
for block in text.split('\n\n'):
    block = block.strip()
    if not block:
        continue
    if block.startswith('## --- FILE:'):
        current_file = block.replace('## --- FILE:', '').replace('---', '').strip()
        continue
    
    # Only keep chunks of reasonable size
    if len(block) > 50:
        chunks.append({"file": current_file, "text": block})

print(f"Generating embeddings for {len(chunks)} chunks...")
texts = [c["text"] for c in chunks]
embeddings = model.encode(texts, show_progress_bar=True, convert_to_tensor=False)

data = {
    "chunks": chunks,
    "embeddings": embeddings
}

out_file = os.path.join(assets_dir, 'embeddings.pkl')
with open(out_file, 'wb') as f:
    pickle.dump(data, f)
print(f"Saved embeddings to {out_file}")
