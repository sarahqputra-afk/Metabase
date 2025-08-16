import os
import io
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload

# If modifying these scopes, delete the file token.json.
SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]


def authenticate_gdrive():
    """
    Authenticates with the Google Drive API using OAuth 2.0.
    """
    creds = None
    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first
    # time.
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            # IMPORTANT: You need to create a credentials.json file from the
            # Google Cloud Console and place it in the root directory of the project.
            # See the README for more instructions.
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json", SCOPES
            )
            creds = flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open("token.json", "w") as token:
            token.write(creds.to_json())

    return build("drive", "v3", credentials=creds)


def list_files(service, folder_id):
    """
    Lists all files in a given Google Drive folder.
    """
    query = f"'{folder_id}' in parents and mimeType='application/json'"
    results = (
        service.files()
        .list(q=query, pageSize=100, fields="nextPageToken, files(id, name)")
        .execute()
    )
    items = results.get("files", [])
    return items


def download_file(service, file_id, file_name, download_path="data"):
    """
    Downloads a file from Google Drive.
    """
    request = service.files().get_media(fileId=file_id)
    os.makedirs(download_path, exist_ok=True)
    fh = io.BytesIO()
    downloader = MediaIoBaseDownload(fh, request)
    done = False
    while done is False:
        status, done = downloader.next_chunk()
        print(f"Downloading {file_name}: {int(status.progress() * 100)}%.")

    fh.seek(0)
    with open(os.path.join(download_path, file_name), "wb") as f:
        f.write(fh.read())
    print(f"File {file_name} downloaded successfully.")
    return os.path.join(download_path, file_name)
