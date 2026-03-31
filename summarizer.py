import os
from google import genai
from dotenv import load_dotenv
from ollama_client import generate_with_ollama

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    print("WARNING: GEMINI_API_KEY is not set in environment or .env file.")

client = genai.Client(api_key=api_key)

# Using user's fallback priority
# Current valid models for genai SDK
MODELS = [
    "gemini-3.1-pro-preview", 
    "gemini-3-flash-preview", 
    "gemini-2.5-pro", 
    "gemini-2.5-flash", 
    "gemini-1.5-pro", 
    "gemini-1.5-flash"
]

def summarize_article(text: str) -> str:
    """
    Generates a detailed summary of the article using the Gemini API, 
    ensuring no important information is lost. Headings, subheadings, 
    and bullet points are used.
    """
    prompt = (
        "You are an expert technical researcher. Summarize the following blog article in extreme detail.\n"
        "Do not ignore any details or content from the blog.\n"
        "Format the summary using clear headings, subheadings, and bullet points.\n"
        "The summary MUST contain all important information.\n\n"
        "Article Text:\n"
        f"{text}"
    )
    
    for model_name in MODELS:
        try:
            print(f"Trying summarization with {model_name}...")
            response = client.models.generate_content(
                model=model_name,
                contents=prompt
            )
            
            if response.text:
                return response.text
                
        except Exception as e:
            print(f"Model {model_name} failed: {e}")
            continue
            
    # Final Local Fallback
    print("Trying local fallback with qwen3:8b...")
    local_summary = generate_with_ollama(prompt)
    if local_summary:
        return local_summary
            
    print("Error: Summarization failed across all fallback models.")
    return "Failed to generate summary across all fallback models."
