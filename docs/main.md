# 🚀 `main.py` - Orchestration Pipeline

The `main.py` file serves as the core entry point and workflow orchestrator for the **Personal Blog Knowledge Base and Research Tool**.

## 📌 Functions & Responsibilities

### `process_url(url: str)`
Takes a URL parameter, delegates tasks to each respective module, and coordinates the end-to-end data flow:
1. **Scraping**: Triggers `scraper.py` to extract text and title.
2. **AI Keywords**: Calls `keywords.py` to extract topic tags using the Gemini API.
3. **AI Summary**: Invokes `summarizer.py` to generate a detailed structural summary, utilizing multiple fallback models.
4. **Local Storage**: Creates the `knowledge_base` directory (if not present) and saves a Markdown document formatted with metadata, summary, and full original text.
5. **Vector Indexing**: Delegates the saving of text embeddings to `embeddings.py` (updating the locally stored Faiss Index and `metadata.json`).
6. **Notion Sync**: Calls `sync_to_notion`, bridging the tool with cloud storage solutions.

### `generate_markdown(title, url, keywords, summary, full_text, date_added)`
A helper subroutine that organizes the returned data into a standard Markdown structure layout suited for reading and referencing.

## ⚙️ Usage
Run the orchestration logic via CLI:
```bash
python main.py "https://exampleblog.com/post-url"
```
