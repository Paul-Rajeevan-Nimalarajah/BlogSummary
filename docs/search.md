# 🔍 `search.py` - Semantic Local Search

The `search.py` script serves as the interactive prompt for users to interrogate their `knowledge_base`.

## 📌 Architecture & Logic

Unlike traditional exact-match systems where searching "Automobiles" yields nothing if the doc only contains "Cars," semantic meaning matches rely on conceptual vectors mathematically grouping concepts closely together.

### `search(query: str, top_k: int = 3)`
Handles retrieving relevant material based on the prompt intent:
1. Loads the generated static FAISS index containing all embedding references.
2. Encodes the user's plain-text `query` using identical `sentence-transformers` methodologies.
3. Computes L2 distances mathematically isolating vectors inside the index that conceptually orbit nearest to the query dimension.
4. Extrapolates integer `idx` values from FAISS, finding their matches inside `metadata.json` iteratively.

### Returns
Prints to the terminal standard output containing:
- Mathematical L2 Distance score against the query.
- Article Titles.
- URLs and Keyword arrays.
- Location path of the generated core markdown summary within `/knowledge_base`.

## ⚙️ Usage
```bash
# Query the system for conceptually matching articles
python search.py "AI detecting threats" --top_k 5
```
