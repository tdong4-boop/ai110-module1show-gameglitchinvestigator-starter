import mimetypes
import re
from pathlib import Path


ALLOWED_CATEGORIES = ("art", "music", "photos", "projects")
UPLOADS_DIR = Path("portfolio_uploads")


def normalize_category(category: str) -> str:
    normalized = (category or "").strip().lower()
    if normalized not in ALLOWED_CATEGORIES:
        allowed = ", ".join(ALLOWED_CATEGORIES)
        raise ValueError(f"Category must be one of: {allowed}")
    return normalized


def sanitize_filename(filename: str) -> str:
    name = Path(filename or "upload").name
    suffix = Path(name).suffix.lower()
    stem = Path(name).stem.strip().lower()
    stem = re.sub(r"[^a-z0-9._-]+", "-", stem).strip(".-_")

    if not stem:
        stem = "upload"

    return f"{stem}{suffix}"


def save_uploaded_file(uploaded_file, category: str, base_dir: Path = UPLOADS_DIR) -> Path:
    category = normalize_category(category)
    destination = Path(base_dir) / category / sanitize_filename(uploaded_file.name)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(bytes(uploaded_file.getbuffer()))
    return destination


def list_uploaded_files(category: str | None = None, base_dir: Path = UPLOADS_DIR) -> list[Path]:
    base_path = Path(base_dir)
    if not base_path.exists():
        return []

    categories = [normalize_category(category)] if category else ALLOWED_CATEGORIES
    uploaded_files: list[Path] = []

    for category_name in categories:
        category_path = base_path / category_name
        if not category_path.exists():
            continue
        uploaded_files.extend(path for path in category_path.iterdir() if path.is_file())

    return sorted(uploaded_files, key=lambda path: (path.parent.name, path.name.lower()))


def media_kind(path: Path) -> str:
    mime_type, _ = mimetypes.guess_type(Path(path).name)
    if not mime_type:
        return "file"
    if mime_type.startswith("image/"):
        return "image"
    if mime_type.startswith("audio/"):
        return "audio"
    if mime_type.startswith("video/"):
        return "video"
    return "file"


def display_name_from_path(path: Path) -> str:
    stem = Path(path).stem.replace("-", " ").replace("_", " ").strip()
    return stem.title() if stem else "Untitled"
