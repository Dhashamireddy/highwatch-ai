
import io

from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload

from app.config import (
    GOOGLE_APPLICATION_CREDENTIALS,
    DRIVE_FOLDER_ID
)

SCOPES = [
    "https://www.googleapis.com/auth/drive.readonly"
]

GOOGLE_DOC_MIME = "application/vnd.google-apps.document"


def get_drive_service():

    credentials = service_account.Credentials.from_service_account_file(
        GOOGLE_APPLICATION_CREDENTIALS,
        scopes=SCOPES
    )

    service = build(
        "drive",
        "v3",
        credentials=credentials,
        cache_discovery=False
    )

    return service



def list_supported_files():
    if not DRIVE_FOLDER_ID:
        raise ValueError("DRIVE_FOLDER_ID is missing in .env")

    service = get_drive_service()

    supported_types = [
        "application/pdf",
        "text/plain",
        GOOGLE_DOC_MIME
    ]

    supported_files = []
    folders_to_visit = [DRIVE_FOLDER_ID]
    visited_folders = set()

    while folders_to_visit:
        folder_id = folders_to_visit.pop(0)

        if folder_id in visited_folders:
            continue

        visited_folders.add(folder_id)

        page_token = None

        while True:
            response = service.files().list(
                q=f"'{folder_id}' in parents and trashed = false",
                fields="nextPageToken, files(id,name,mimeType,modifiedTime,md5Checksum)",
                pageSize=1000,
                pageToken=page_token
            ).execute()

            files = response.get("files", [])

            for file in files:
                if file["mimeType"] == "application/vnd.google-apps.folder":
                    folders_to_visit.append(file["id"])

                elif file["mimeType"] in supported_types:
                    supported_files.append(file)

            page_token = response.get("nextPageToken")

            if not page_token:
                break

    return supported_files



def download_file(file_id, mime_type):

    service = get_drive_service()

    if mime_type == GOOGLE_DOC_MIME:

        request = service.files().export_media(
            fileId=file_id,
            mimeType="text/plain"
        )

    else:

        request = service.files().get_media(
            fileId=file_id
        )

    buffer = io.BytesIO()

    downloader = MediaIoBaseDownload(
        buffer,
        request
    )

    done = False

    while not done:
        status, done = downloader.next_chunk()

    return buffer.getvalue()
