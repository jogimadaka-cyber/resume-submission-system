"""Resume file validation, hashing, and duplicate detection utilities."""

import hashlib
import os
from typing import Iterable, Tuple

ALLOWED_EXTENSIONS = {"pdf", "docx"}
MAX_FILE_SIZE_BYTES = 5 * 1024 * 1024


def validate_resume_file(
    filename: str,
    file_bytes: bytes,
    allowed_extensions: Iterable[str] = ALLOWED_EXTENSIONS,
    max_bytes: int = MAX_FILE_SIZE_BYTES,
) -> Tuple[bool, str]:
    """Validate uploaded resume filename, extension, and byte size."""
    if not filename or "." not in filename:
        return False, "Missing or invalid filename."

    ext = filename.rsplit(".", 1)[1].lower()
    if ext not in set(allowed_extensions):
        return False, f"Unsupported file format '.{ext}'. Only PDF and DOCX are allowed."

    if not file_bytes:
        return False, "Uploaded file is empty."

    if len(file_bytes) > max_bytes:
        return False, f"File exceeds maximum allowed size of {max_bytes // (1024 * 1024)} MB."

    # Check magic bytes for PDF (%PDF) or DOCX (ZIP PK header)
    if ext == "pdf" and not file_bytes.startswith(b"%PDF"):
        return False, "Invalid PDF file signature."
    if ext == "docx" and not file_bytes.startswith(b"PK"):
        return False, "Invalid DOCX file signature."

    return True, "Valid resume file."


def compute_file_hash(file_bytes: bytes) -> str:
    """Return SHA-256 hex digest used for duplicate resume detection."""
    return hashlib.sha256(file_bytes).hexdigest()


def save_resume_bytes(upload_dir: str, safe_filename: str, file_bytes: bytes) -> str:
    """Persist validated resume bytes to disk and return the saved path."""
    os.makedirs(upload_dir, exist_ok=True)
    destination = os.path.join(upload_dir, safe_filename)
    with open(destination, "wb") as handle:
        handle.write(file_bytes)
    return destination
