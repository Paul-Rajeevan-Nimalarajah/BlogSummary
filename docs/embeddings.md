# 🧠 `embeddings.py` - Local Vector Indexing

The `embeddings.py` library transforms text representations into semantic math vectors allowing queries "by meaning" rather than exact string matches.

## 📌 Architecture & Libraries
Relies entirely on local compute models rather than expensive cloud embedding APIs to achieve total data privacy.
- **Library**: `sentence-transformers` -> Used over `all-MiniLM-L6-v2`. Creates 384-dimensional dense float vectors efficiently on CPU.
- **Library**: `faiss-cpu` -> Facebook AI Similarity Search. Manages ultra-fast L2 distance sorting across indexed arrays offline.

## 📌 Core Functions

### `encode_text(text: str) -> np.ndarray`
Generates a floating-point NumPy array representing the semantic fingerprint of the supplied document string.

### `add_to_index(article_id: str, text_to_embed: str, metadata: dict)`
The engine function responsible for maintaining the unified backend:
1. Instantiates a FAISS Index block inside `data/blog_index.faiss` or loads the existing block.
2. Embeds the article (usually Title + Keywords + Summary combined to maximize conceptual overlap).
3. Connects the semantic mapping to human-readable stats by injecting indexing positions and document paths into the overarching `data/metadata.json` document.
4. Checks duplicates by matching identical target source URLs.
