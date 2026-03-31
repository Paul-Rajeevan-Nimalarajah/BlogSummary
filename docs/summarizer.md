# 📝 `summarizer.py` - AI Content Summarization

The `summarizer.py` acts as the critical reading aide of the application, compacting huge amounts of blog context down into heavily structured overviews.

## 📌 Architecture & Design

### Precision Prompting
The summarizer directs the Gemini models to synthesize comprehensive outlines utilizing:
- **Headings**
- **Subheadings**
- **Bullet points**

It employs explicit instructions stating **"Do not ignore any details or content from the blog"**, solving the frequent LLM hallucination boundary where vital nuanced details within technical articles are accidentally truncated.

### `summarize_article(text: str) -> str`
Interfaces with the top-tier provided Gemini models, catching exceptions and iterating dynamically through the fallback priority ladder: (`gemini-3.1-pro`, `gemini-3.1-flash-lite`, `gemini-3-flash-preview`).

#### Returns
Returns a heavily formatted raw text block meant directly for Markdown output.
