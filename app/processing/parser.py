
import pymupdf

from app.connectors.google_drive import GOOGLE_DOC_MIME


def extract_text(content: bytes, mime_type: str) -> str:

    if mime_type == "application/pdf":

        document = pymupdf.open(
            stream=content,
            filetype="pdf"
        )

        try:
            # Check whether the PDF is password protected
            if document.needs_pass:
                raise ValueError("PDF is password protected")

            text = ""

            for page in document:
                text += page.get_text("text") + "\n"

            return text

        finally:
            document.close()

    elif mime_type in ("text/plain", GOOGLE_DOC_MIME):

        try:
            return content.decode("utf-8")

        except UnicodeDecodeError:
            return content.decode("latin-1")

    else:
        raise ValueError(f"Unsupported file type: {mime_type}")


def clean_text(text: str) -> str:

    text = text.replace("\x00", "")

    lines = text.splitlines()

    cleaned_lines = []

    for line in lines:
        line = line.strip()

        if line:
            cleaned_lines.append(line)

    return "\n".join(cleaned_lines)
