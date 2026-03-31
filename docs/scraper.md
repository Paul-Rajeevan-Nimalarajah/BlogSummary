# 🕸️ `scraper.py` - Web Scraping & Cleaning

The `scraper.py` module oversees downloading raw HTML payloads and extracting core reading material.

## 📌 Functions & Responsibilities

### `scrape_blog(url: str) -> dict`
Automates the retrieval and semantic cleaning of articles. Utilizing the `trafilatura` library ensures structural resilience across various website schemas.

#### Key Features:
1. **Ad & Boilerplate Removal**: `trafilatura` discards navigation bars, side menus, injected advertisements, and footer blocks.
2. **Metadata Extraction**: Scrapes underlying metadata, natively resolving titles and authorship when available.
3. **Spacing normalization**: Strips contiguous blank lines and artifacts down to a highly readable standard.

#### Returns
A dictionary comprising:
- `title` (str): Extracted post title.
- `text` (str): The pristine reading material.
- `url` (str): The provided source reference.
