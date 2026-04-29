import os
import ollama
from google import genai
from dotenv import load_dotenv

load_dotenv()

def run_bridge():
    # 1. Test Local Llama (Private Knowledge)
    print("--- Local Check ---")
    local_res = ollama.chat(model='llama3.1', messages=[
        {'role': 'user', 'content': 'Is the 30% ruling in the Netherlands still valid in 2026?'}
    ])
    print(f"Llama says: {local_res['message']['content'][:100]}...")

    # 2. Test Gemini (Public Market Knowledge)
    print("\n--- Cloud Check ---")
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    cloud_res = client.models.generate_content(
        model='gemini-2.0-flash', 
        contents='What was the closing price of the AEX index yesterday?'
    )
    print(f"Gemini says: {cloud_res.text}")

if __name__ == "__main__":
    run_bridge()




