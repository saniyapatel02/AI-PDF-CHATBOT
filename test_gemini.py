

import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Find the .env file in the project folder
env_path = Path(__file__).resolve().parent / ".env"

# Load the API key
load_dotenv(dotenv_path=env_path)

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Generate an embedding
result = client.models.embed_content(
    model="gemini-embedding-2",
    contents="Generative AI creates new content."
)

print("SUCCESS: Gemini connection working!")

print("Embedding vector:", result.embeddings[0].values)
print("Number of dimensions:", len(result.embeddings[0].values))
