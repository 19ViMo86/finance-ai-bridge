import os
import ollama
from google import genai
from google.genai import types
from dotenv import load_dotenv

# Load API Key from .env
load_dotenv()

def run_bridge():
    print("--- 1. LOCAL CHECK (Private Finance Intelligence) ---")
    try:
        # Talks to Llama 3.1 on your M1 Pro
        local_res = ollama.chat(model='llama3.1', messages=[
            {
                'role': 'system', 
                'content': 'You are a private finance assistant specializing in Dutch and Indian tax law.'
            },
            {
                'role': 'user', 
                'content': 'Quickly summarize the 30% ruling changes for 2026 in the Netherlands.'
            }
        ])
        print(f"Llama 3.1: {local_res['message']['content'][:250]}...\n")
    except Exception as e:
        print(f"Local Error: {e}")

    print("--- 2. CLOUD CHECK (Market Connectivity) ---")
    api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key:
        print("Error: GEMINI_API_KEY not found in .env file.")
        return

    # Initializing with the v1 API version to avoid the v1beta 404 issues
    client = genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(api_version='v1')
    )
    
    try:
        # Using the 2026 stable workhorse model
        cloud_res = client.models.generate_content(
            model='gemini-2.0-flash', 
            contents='What is the current level of the AEX index and the NIFTY 50 today?'
        )
        print(f"Gemini Cloud: {cloud_res.text}")
    except Exception as e:
        print(f"Cloud Error: {e}")
        print("\nNote: If you still get a 404, Google may be migrating your project's region. Try 'gemini-1.5-flash' as a fallback.")

if __name__ == "__main__":
    run_bridge()