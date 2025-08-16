import os
import json
from langchain_community.document_loaders import JSONLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from config import config
from src import gdrive


def load_documents_from_gdrive():
    """
    Downloads JSON files from Google Drive and loads them as documents.
    """
    print("Authenticating with Google Drive...")
    gdrive_service = gdrive.authenticate_gdrive()

    print(f"Listing files in folder: {config.GOOGLE_DRIVE_FOLDER_ID}...")
    files = gdrive.list_files(gdrive_service, config.GOOGLE_DRIVE_FOLDER_ID)

    if not files:
        print("No files found in the specified Google Drive folder.")
        return []

    downloaded_files = []
    for item in files:
        file_id = item["id"]
        file_name = item["name"]
        print(f"Downloading file: {file_name}...")
        file_path = gdrive.download_file(gdrive_service, file_id, file_name)
        downloaded_files.append(file_path)

    documents = []
    for file_path in downloaded_files:
        loader = JSONLoader(
            file_path=file_path,
            jq_schema='.',  # Extracts all text content from the JSON file
            text_content=False
        )
        documents.extend(loader.load())

    return documents


def main():
    """
    Main function to run the data ingestion process.
    """
    print("Starting data ingestion...")
    documents = load_documents_from_gdrive()

    if not documents:
        print("No documents to process. Exiting.")
        return

    print(f"Loaded {len(documents)} documents.")

    print("Splitting documents into chunks...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=config.CHUNK_SIZE,
        chunk_overlap=config.CHUNK_OVERLAP
    )
    texts = text_splitter.split_documents(documents)
    print(f"Split into {len(texts)} chunks.")

    print("Generating embeddings...")
    embeddings = HuggingFaceEmbeddings(
        model_name=config.EMBEDDING_MODEL_NAME,
        model_kwargs={'device': 'cpu'}
    )

    print("Creating vector store...")
    # Ensure the directory exists
    os.makedirs(config.VECTOR_STORE_PATH, exist_ok=True)

    vector_store = Chroma.from_documents(
        texts,
        embeddings,
        persist_directory=config.VECTOR_STORE_PATH
    )

    print("Vector store created and persisted.")
    print("Data ingestion complete.")


if __name__ == "__main__":
    main()
