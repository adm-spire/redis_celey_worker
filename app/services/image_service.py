import os
import uuid

from fastapi import UploadFile


UPLOAD_DIR = "uploads"


async def save_uploaded_file(
    file: UploadFile
):

    extension = file.filename.split(".")[-1]

    filename = (
        f"{uuid.uuid4()}.{extension}"
    )

    filepath = os.path.join(
        UPLOAD_DIR,
        filename
    )

    with open(filepath, "wb") as buffer:
        content = await file.read()
        buffer.write(content)

    return filepath