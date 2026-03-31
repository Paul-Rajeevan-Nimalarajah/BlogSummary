import os
import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"
INDEX_PATH = "data/blog_index.faiss"
METADATA_PATH = "data/metadata.json"

# Load the model lazily
_model = None

def get_model():
    global _model
    if _model is None:
        print(f"Loading SentenceTransformer model ({MODEL_NAME})...")
        _model = SentenceTransformer(MODEL_NAME)
    return _model

def initialize_data_dir():
    if not os.path.exists("data"):
        os.makedirs("data")

def get_metadata():
    if os.path.exists(METADATA_PATH):
        with open(METADATA_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_metadata(metadata_list):
    initialize_data_dir()
    with open(METADATA_PATH, "w", encoding="utf-8") as f:
        json.dump(metadata_list, f, indent=4)

def encode_text(text: str) -> np.ndarray:
    model = get_model()
    # Ensure text is encoded into a float32 numpy array
    embedding = model.encode(text, convert_to_numpy=True)
    return np.array([embedding], dtype=np.float32)

def add_to_index(article_id: str, text_to_embed: str, metadata: dict):
    initialize_data_dir()
    
    # 1. Generate text embedding
    vector = encode_text(text_to_embed)
    dimension = vector.shape[1]
    
    # 2. Load or create FAISS index
    if os.path.exists(INDEX_PATH):
        index = faiss.read_index(INDEX_PATH)
    else:
        index = faiss.IndexFlatL2(dimension)
    
    # 3. Add to metadata list
    metadata_list = get_metadata()
    
    # Check if URL already exists to avoid duplicates
    for existing in metadata_list:
        if existing.get("url") == metadata.get("url"):
            print("Article already exists in the metadata index.")
            return False
            
    # FAISS indices map to integer IDs implicitly based on the order added
    faiss_id = index.ntotal
    metadata["faiss_id"] = faiss_id
    metadata["article_id"] = article_id
    
    # 4. Add to index and save
    index.add(vector)
    faiss.write_index(index, INDEX_PATH)
    
    metadata_list.append(metadata)
    save_metadata(metadata_list)
    print(f"Added article to Vector Index. Total indexed articles: {index.ntotal}")
    return True
