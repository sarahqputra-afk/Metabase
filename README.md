# RAG AI System for Hotel Performance Data

This project is a complete Retrieval-Augmented Generation (RAG) AI system that ingests hotel performance data from JSON files stored in Google Drive, processes them into a vector database, and provides a webhook/chat interface to answer questions based on the knowledge base.

## Features

- **Google Drive Integration:** Automatically ingests JSON files from a specified Google Drive folder.
- **Vector Database:** Chunks, embeds, and stores the data in a ChromaDB vector store.
- **Free LLM:** Uses a free, instruction-tuned model from the Hugging Face Hub for question answering.
- **Strictly Context-Based:** The model is prompted to answer questions strictly based on the provided context from the knowledge base.
- **FastAPI Webhook:** Exposes a simple and fast webhook/API for asking questions.

## Prerequisites

- Python 3.8+
- pip

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd <repository_name>
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up Google Drive API credentials:**
    - Go to the [Google Cloud Console](https://console.cloud.google.com/).
    - Create a new project.
    - Enable the "Google Drive API".
    - Create credentials for a "Desktop app".
    - Download the credentials as `credentials.json` and place it in the root directory of this project.

4.  **Configure the environment variables:**
    - Rename the `.env.example` file to `.env`.
    - Open the `.env` file and add your Hugging Face API token:
      ```
      HUGGINGFACE_API_TOKEN="your_huggingface_api_token"
      ```
    - You can get a free API token from the [Hugging Face website](https://huggingface.co/settings/tokens).

5.  **Configure the application:**
    - Open `config/config.py`.
    - Set the `GOOGLE_DRIVE_FOLDER_ID` to the ID of the Google Drive folder where your JSON files are stored.

## Usage

1.  **Run the data ingestion script:**
    - Before running the ingestion script, make sure you have your JSON files in the specified Google Drive folder.
    - The first time you run this, it will open a browser window to authorize access to your Google Drive.
    ```bash
    python ingest.py
    ```
    - This will download the files, process them, and create a vector store in the `data/` directory.

2.  **Start the API server:**
    ```bash
    uvicorn main:app --host 0.0.0.0 --port 8000
    ```
    - The API server will be running at `http://localhost:8000`.

3.  **Ask a question:**
    - You can use `curl` or any API client to send a POST request to the `/ask` endpoint.
    ```bash
    curl -X POST "http://localhost:8000/ask" \
         -H "Content-Type: application/json" \
         -d '{"question": "What are the key performance indicators for the hotel?"}'
    ```

## Project Structure

```
.
├── config/
│   └── config.py         # Configuration file
├── data/                 # Data directory (created automatically)
├── src/
│   ├── gdrive.py         # Google Drive integration
│   └── rag_pipeline.py   # RAG pipeline logic
├── .env                  # Environment variables
├── .gitignore            # Git ignore file
├── ingest.py             # Data ingestion script
├── main.py               # FastAPI application
├── README.md             # This file
└── requirements.txt      # Python dependencies
```
