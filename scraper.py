import trafilatura

def scrape_blog(url: str) -> dict:
    """
    Downloads and extracts the main text from a blog URL.
    Returns a dictionary with 'title', 'text', and 'url'.
    """
    print(f"Downloading blog content from: {url}")
    downloaded = trafilatura.fetch_url(url)
    if not downloaded:
        print("Error: Failed to download URL.")
        return None
    
    # Extract metadata and text
    metadata = trafilatura.extract_metadata(downloaded)
    
    # Trafilatura automatically removes navigation menus, ads, and unnecessary content
    text = trafilatura.extract(
        downloaded, 
        include_comments=False, 
        include_tables=True, 
        no_fallback=False
    )
    
    if not text:
        print("Error: Failed to extract text content.")
        return None

    title = metadata.title if metadata and metadata.title else "Unknown Title"
    
    # Text Cleaning (Step 3: Removing extra spaces and keeping readable content)
    text = "\n".join([line.strip() for line in text.split("\n") if line.strip()])
    
    return {
        "title": title,
        "text": text,
        "url": url
    }
