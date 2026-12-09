from io import BytesIO
from pathlib import Path
from uuid import uuid4

from fastapi import HTTPException, UploadFile, status
from PIL import Image, UnidentifiedImageError

from app.core.config import MAX_UPLOAD_BYTES


IMAGE_FORMAT_SUFFIXES = {
    "BMP": ".bmp",
    "GIF": ".gif",
    "ICO": ".ico",
    "JPEG": ".jpg",
    "JPEG2000": ".jp2",
    "PNG": ".png",
    "TIFF": ".tiff",
    "WEBP": ".webp",
}


def validate_upload(
    filename: str | None,
    content_type: str | None,
    data: bytes,
) -> str:
    if not data:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="The uploaded file is empty.")
    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE, detail=f"File exceeds the {MAX_UPLOAD_BYTES // (1024 * 1024)} MB limit.")

    if data.startswith(b"%PDF-"):
        return ".pdf"

    try:
        with Image.open(BytesIO(data)) as image:
            image_format = image.format
            suffix = IMAGE_FORMAT_SUFFIXES.get(image_format or "")
            if Image.MAX_IMAGE_PIXELS and image.width * image.height > Image.MAX_IMAGE_PIXELS:
                raise HTTPException(
                    status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                    detail="Image dimensions exceed the supported limit.",
                )
            image.verify()
    except Image.DecompressionBombError as error:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail="Image dimensions exceed the supported limit.",
        ) from error
    except (UnidentifiedImageError, OSError, SyntaxError, ValueError) as error:
        raise HTTPException(
            status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
            detail=(
                "File content is not a supported PDF or image format"
                f" (declared type: {content_type or 'unknown'})."
            ),
        ) from error
    if suffix is None:
        suffix = Path(filename or "").suffix.lower()
        if not suffix or suffix == ".pdf":
            suffix = ".img"
    return suffix


def private_filename(suffix: str) -> str:
    return f"{uuid4().hex}{suffix}"


async def read_validated_upload(file: UploadFile) -> tuple[bytes, str]:
    data = await file.read(MAX_UPLOAD_BYTES + 1)
    suffix = validate_upload(file.filename, file.content_type, data)
    return data, suffix
