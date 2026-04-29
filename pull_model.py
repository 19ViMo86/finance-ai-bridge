import ollama

print("Checking connection to Ollama server...")
try:
    # This triggers the download via the background server
    print("Downloading Llama 3.1 (8B)... This is ~4.7GB.")
    print("You will see a progress bar in the Ollama Desktop App if you open it.")
    
    ollama.pull('llama3.1')
    
    print("Success! Llama 3.1 is now living on your Mac.")
except Exception as e:
    print(f"Error: {e}")
    print("Make sure the Ollama App (the Llama icon in your menu bar) is running!")

