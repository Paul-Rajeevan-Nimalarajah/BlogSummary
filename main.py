import os
import datetime
from scraper import scrape_blog
from keywords import extract_keywords
from summarizer import summarize_article
from embeddings import add_to_index

KNOWLEDGE_BASE_DIR = "knowledge_base"

def initialize_kb_dir():
    if not os.path.exists(KNOWLEDGE_BASE_DIR):
        os.makedirs(KNOWLEDGE_BASE_DIR)

def generate_markdown(title, url, keywords, summary, full_text, date_added):
    """Formats the data into a Markdown string."""
    md_content = f"# {title}\n\n"
    md_content += f"**Source URL:** [{url}]({url})\n"
    md_content += f"**Date Added:** {date_added}\n\n"
    
    md_content += "## Keywords\n"
    md_content += ", ".join([f"`{k}`" for k in keywords]) + "\n\n"
    
    md_content += "## Detailed Summary\n"
    md_content += f"{summary}\n\n"
    
    md_content += "## Full Notes (Original Content)\n"
    md_content += f"{full_text}\n"
    
    return md_content

def split_text_into_blocks(text, max_chars=2000):
    """Splits text into chunks of max_chars for Notion rich_text compatibility."""
    return [text[i:i + max_chars] for i in range(0, len(text), max_chars)]

def sync_to_notion(metadata):
    """
    Syncs the final metadata map directly into the user's connected Notion Database
    and populates the page body with a detailed summary.
    """
    from notion_client import Client
    from dotenv import load_dotenv
    load_dotenv()
    
    notion_token = os.environ.get("NOTION_TOKEN")
    database_id = os.environ.get("NOTION_DATABASE_ID")
    
    if not notion_token or not database_id:
        print("Notion Sync Skipped: NOTION_TOKEN or NOTION_DATABASE_ID missing from .env")
        return False

    print("Syncing data to Notion...")
    try:
        notion = Client(auth=notion_token)
        
        summary = metadata.get("summary", "No summary provided.")
        summary_blocks_text = split_text_into_blocks(summary)
        
        # 1. Prepare properties (using only properties known to exist in this database type)
        new_page_props = {
            "Name": {"title": [{"text": {"content": metadata.get("title", "Untitled")[:2000]}}]},
            "URL": {"url": metadata.get("url", "")},
            "Keywords": {"multi_select": [{"name": k[:100]} for k in metadata.get("keywords", []) if k]},
            "Date Added": {"date": {"start": metadata.get("date_added", datetime.datetime.now().isoformat())}}
        }

        # 2. Prepare children (page body)
        children = [
            {
                "object": "block",
                "type": "heading_1",
                "heading_1": {"rich_text": [{"type": "text", "text": {"content": metadata.get("title", "Untitled")[:2000]}}]}
            },
            {
                "object": "block",
                "type": "heading_2",
                "heading_2": {"rich_text": [{"type": "text", "text": {"content": "Detailed Summary"}}]}
            }
        ]
        
        for block_text in summary_blocks_text:
            children.append({
                "object": "block",
                "type": "paragraph",
                "paragraph": {"rich_text": [{"type": "text", "text": {"content": block_text}}]}
            })

        children.append({
            "object": "block",
            "type": "divider",
            "divider": {}
        })
        
        children.append({
            "object": "block",
            "type": "paragraph",
            "paragraph": {
                "rich_text": [
                    {"type": "text", "text": {"content": "Original Source: "}},
                    {"type": "text", "text": {"content": metadata.get("url", ""), "link": {"url": metadata.get("url", "")}}}
                ]
            }
        })

        notion.pages.create(
            parent={"database_id": database_id}, 
            properties=new_page_props,
            children=children
        )
        print("Successfully synced to Notion with rich content!")
        return True
        
    except Exception as e:
        print(f"Error syncing to Notion: {e}")
        return False

def process_url(url: str):
    print(f"\n--- Processing: {url} ---")
    
    # 1. Scrape
    scraped_data = scrape_blog(url)
    if not scraped_data:
        return
    
    title = scraped_data["title"]
    text = scraped_data["text"]
    
    print(f"Successfully scraped: '{title}' ({len(text)} characters)")
    
    # 2. Keywords
    print("Extracting keywords...")
    keywords = extract_keywords(text)
    print(f"Keywords: {keywords}")
    
    # 3. Summary
    print("Generating detailed summary...")
    summary = summarize_article(text)
    
    # 4. Save to Markdown
    initialize_kb_dir()
    
    # Create safe filename
    safe_title = "".join([c if c.isalnum() else "_" for c in title]).strip("_")[:50]
    date_str = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{safe_title}_{date_str}.md"
    filepath = os.path.join(KNOWLEDGE_BASE_DIR, filename)
    
    md_content = generate_markdown(title, url, keywords, summary, text, datetime.datetime.now().isoformat())
    
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(md_content)
    print(f"Saved Markdown file to: {filepath}")
    
    # 5. Add to Vector Index & Metadata
    metadata = {
        "title": title,
        "url": url,
        "keywords": keywords,
        "summary": summary,
        "file_location": filepath,
        "date_added": datetime.datetime.now().isoformat()
    }
    
    # Embed the summary and keywords for search representation
    text_to_embed = f"Title: {title}\nKeywords: {', '.join(keywords)}\nSummary: {summary}"
    print("Adding to vector index...")
    already_indexed = not add_to_index(filename, text_to_embed, metadata)
    
    # 6. Sync to Notion
    # We always attempt sync if it's a new or existing article, 
    # unless we want to implement a more complex 'last synced' check.
    sync_to_notion(metadata)
        
    print(f"--- Completed: {url} ---\n")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Process a blog URL into the knowledge base.")
    parser.add_argument("url", type=str, help="The URL of the blog post to scrape.")
    
    args = parser.parse_args()
    process_url(args.url)
