import os
import google.generativeai as genai

print("Attempting to list available models...")

try:
    # 1. Get the API Key
    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY environment variable not set.")
    
    # 2. Configure the library
    genai.configure(api_key=api_key)

    # 3. List the models
    print("Listing models your API key has access to:")
    
    # We iterate and print models that support 'generateContent'
    model_count = 0
    for model in genai.list_models():
        if 'generateContent' in model.supported_generation_methods:
            print(f"  - {model.name}")
            model_count += 1
            
    if model_count == 0:
        print("\n---")
        print("Result: No models are available.")
        print("This strongly confirms you need to enable the 'Generative Language API' in your Google Cloud project.")
    else:
        print(f"\nSuccessfully found {model_count} models.")
        print("Your API key and project setup are working!")

except Exception as e:
    print(f"\n---")
    print(f"An error occurred while trying to list models:")
    print(f"{e}")
    print("Please double-check your API key and ensure the 'Generative Language API' is enabled in your Google Cloud project.")
