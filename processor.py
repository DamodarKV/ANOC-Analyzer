import datetime
import io
from docx import Document


def process_docx(file_name, s3):

    # Fetch file from S3
    file_bytes = s3.fetch_file(file_name)

    document = Document(io.BytesIO(file_bytes))

    paragraphs = []

    for para in document.paragraphs:

        text = para.text.strip()

        if text:
            paragraphs.append(text)

    result = {
        "document_name": file_name,
        "processed_time": str(datetime.datetime.now()),
        "total_paragraphs": len(paragraphs),
        "content": paragraphs
    }

    # Upload JSON to S3
    s3.upload_json(result, file_name)

    return result