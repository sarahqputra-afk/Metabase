import os
from dotenv import load_dotenv

load_dotenv()

# Google Drive
GOOGLE_DRIVE_FOLDER_ID = "YOUR_GOOGLE_DRIVE_FOLDER_ID"  # Replace with your Google Drive folder ID

# Vector Store
VECTOR_STORE_PATH = "./data/chroma_db"
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"

# Text Splitting
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# LLM
HUGGINGFACE_API_TOKEN = os.getenv("HUGGINGFACE_API_TOKEN")
REPO_ID = "mistralai/Mistral-7B-Instruct-v0.2"

# API
API_HOST = "0.0.0.0"
API_PORT = 8000
