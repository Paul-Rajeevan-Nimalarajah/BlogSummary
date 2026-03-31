import os
import faiss
import argparse
from embeddings import get_metadata, encode_text, INDEX_PATH

def search(query: str, top_k: int = 3):
    if not os.path.exists(INDEX_PATH):
        print("Error: Vector index not found. Add some articles first.")
        return

    metadata_list = get_metadata()
    if not metadata_list:
        print("Error: Metadata is empty.")
        return

    # Load FAISS Index
    index = faiss.read_index(INDEX_PATH)

    # Encode Query
    print(f"Searching for: '{query}'")
    query_vector = encode_text(query)

    # Search
    distances, indices = index.search(query_vector, top_k)

    results = []
    for dist, idx in zip(distances[0], indices[0]):
        if idx == -1:
            continue
            
        # Find matching metadata by faiss_id
        match = next((m for m in metadata_list if m.get("faiss_id") == idx), None)
        if match:
            results.append({
                "distance": float(dist),
                "title": match.get("title", "Unknown"),
                "url": match.get("url", ""),
                "keywords": match.get("keywords", []),
                "file": match.get("file_location", "")
            })

    # Print results
    print("\n--- Search Results ---")
    if not results:
        print("No results found.")
    else:
        for i, res in enumerate(results):
            print(f"{i+1}. {res['title']}")
            print(f"   URL: {res['url']}")
            print(f"   Keywords: {', '.join(res['keywords'])}")
            print(f"   Local File: {res['file']}")
            print(f"   Distance Score: {res['distance']:.4f}\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Semantically search your personal blog knowledge base.")
    parser.add_argument("query", type=str, help="The search query.")
    parser.add_argument("--top_k", type=int, default=3, help="Number of results to return.")
    
    args = parser.parse_args()
    search(args.query, args.top_k)
