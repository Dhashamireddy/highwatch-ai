
from app.connectors.google_drive import (
    list_supported_files,
    download_file
)

from app.processing.parser import extract_text, clean_text
from app.processing.chunker import chunk_text

from app.embedding.model import generate_embeddings
from app.search.vector_store import VectorStore

from app.config import CHUNK_SIZE, CHUNK_OVERLAP


def sync_drive():

    print("Starting Google Drive sync...")

    files = list_supported_files()

    print(f"Found {len(files)} supported files.")

    vector_store = VectorStore()

    total_chunks = 0
    successful_files = 0
    skipped_files = 0
    failed_files = 0

    for file in files:

        file_id = file["id"]
        file_name = file["name"]
        mime_type = file["mimeType"]

        print(f"\nProcessing: {file_name}")

        try:

            # 1. Download file
            content = download_file(file_id, mime_type)

            # 2. Extract text
            extracted_text = extract_text(content, mime_type)

            # 3. Clean text
            cleaned_text = clean_text(extracted_text)

            if not cleaned_text:
                print("Skipped: No extractable text.")
                skipped_files += 1
                continue

            # 4. Create chunks
            chunks = chunk_text(
                cleaned_text,
                chunk_size=CHUNK_SIZE,
                overlap=CHUNK_OVERLAP
            )

            if not chunks:
                skipped_files += 1
                continue

            # 5. Generate embeddings
            embeddings = generate_embeddings(chunks)

            # 6. Attach metadata to every chunk
            documents = []

            for chunk in chunks:
                documents.append({
                    "text": chunk,
                    "doc_id": file_id,
                    "file_name": file_name,
                    "source": "gdrive"
                })

            # 7. Add to FAISS
            vector_store.add_documents(documents, embeddings)

            total_chunks += len(chunks)
            successful_files += 1

            print(f"Successfully processed: {len(chunks)} chunks")

        except Exception as error:

            print(f"Failed to process {file_name}: {error}")
            failed_files += 1

    # 8. Save vector database
    vector_store.save()

    print("\nGoogle Drive sync completed.")

    return {
        "total_files": len(files),
        "successful_files": successful_files,
        "skipped_files": skipped_files,
        "failed_files": failed_files,
        "total_chunks": total_chunks
    }
