import os
import sys
import importlib
from google import genai
from dotenv import load_dotenv

load_dotenv()

packages = ["chromadb", "pypdf", "streamlit"]

for pkg in packages:
    try:
        importlib.import_module(pkg)
        print(f"{pkg}: Found")
    except ImportError:
        print(f"{pkg}: Missing")

if not os.getenv("GEMINI_API_KEY"):
    print("Error: API key not found.")
    sys.exit(1)

else:
    print("API key loaded")

    client = genai.Client() 

    response = client.interactions.create(
        model="gemini-helium",
        input="Reply with 'Ready!' if you can hear me"
    )
    print(response.output_text)