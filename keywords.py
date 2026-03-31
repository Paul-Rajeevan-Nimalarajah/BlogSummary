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

def extract_keywords(text: str) -> list[str]:
    """
    Extracts core keywords from the article text using the Gemini API.
    Attempts multiple models as fallbacks from higher capability to lower.
    """
    prompt = (
        "Analyze the following article text and extract 5 to 10 important technical keywords "
        "or phrases that represent the core topics. Return them as a comma-separated list without "
        "any extra text or markdown formatting.\n\n"
        f"Article Text:\n{text[:6000]}" # Limiting text size for keyword extraction to save API overhead
    )
    
    for model_name in MODELS:
        try:
            print(f"Trying keyword extraction with {model_name}...")
            response = client.models.generate_content(
                model=model_name,
                contents=prompt
            )
            
            if response.text:
                keywords = [k.strip() for k in response.text.split(",") if k.strip()]
                return keywords
                
        except Exception as e:
            print(f"Model {model_name} failed: {e}")
            continue
            
    # Final Local Fallback
    print("Trying local fallback with qwen3:8b...")
    local_response = generate_with_ollama(prompt)
    if local_response:
        keywords = [k.strip() for k in local_response.split(",") if k.strip()]
        if keywords:
            return keywords
            
    print("Error: Keyword extraction failed across all fallback models.")
    return ["No keywords extracted"]
