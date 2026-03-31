# 🔑 `keywords.py` - AI Keyword Extraction

The `keywords.py` module integrates with the Google GenAI SDK to generate semantic tags representative of a blog's topics.

## 📌 Architecture & Design

### API & Fallback Strategy
By reading `GEMINI_API_KEY` straight out of the system environment or `.env` file, this module maintains secure authentication.

It implements a sequential Fallback Pattern covering three user-requested LLM tiers:
1. `gemini-3.1-pro` 
2. `gemini-3.1-flash-lite`
3. `gemini-3-flash-preview`

If the most capable model struggles due to limits or downtime, the function automatically escalates to the lighter variants.

### `extract_keywords(text: str) -> list[str]`
Feeds up to 6000 characters of the source document into the target LLM and enforces strict constraint prompting: 
- Extracts 5 to 10 important thematic keys.
- Strips any supplementary context or markdown out of the AI response to deliver a purely functional, comma-separated return string.
- Automatically handles exceptions and formats the items into an active Python list for storage.
