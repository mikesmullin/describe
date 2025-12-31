"""File type detection and handling."""

import subprocess
import sys
from pathlib import Path
from typing import Literal

from .config import IMAGE_MIME_TYPES, TEXT_MIME_TYPES


def detect_file_type(file_path: str) -> tuple[Literal["image", "text", "binary", "unknown"], str]:
    """
    Detect file type using the 'file' command.
    
    Returns:
        A tuple of (file_type, mime_type_or_description)
        where file_type is 'image', 'text', 'binary', or 'unknown'
    """
    file_path = Path(file_path)
    
    if not file_path.exists():
        print(f"Error: File not found: {file_path}", file=sys.stderr)
        raise SystemExit(1)
    
    if not file_path.is_file():
        print(f"Error: Path is not a file: {file_path}", file=sys.stderr)
        raise SystemExit(1)
    
    # Use 'file' command to get MIME type
    try:
        result = subprocess.run(
            ["file", "--mime-type", "-b", str(file_path)],
            capture_output=True,
            text=True,
            check=True,
        )
        mime_type = result.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"Error running 'file' command: {e.stderr}", file=sys.stderr)
        raise SystemExit(1)
    
    # Classify the file type
    if mime_type in IMAGE_MIME_TYPES:
        return "image", mime_type
    elif mime_type in TEXT_MIME_TYPES:
        return "text", mime_type
    else:
        # Check if it looks like an image or text based on MIME type prefix
        if mime_type.startswith("image/"):
            return "image", mime_type
        elif mime_type.startswith("text/"):
            return "text", mime_type
        elif mime_type.startswith("application/") or mime_type.startswith("application/x-"):
            # Likely a binary file
            return "binary", mime_type
        else:
            return "unknown", mime_type


def read_file_content(file_path: str) -> str:
    """Read text file content."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except UnicodeDecodeError:
        print(f"Error: File is not valid UTF-8 text: {file_path}", file=sys.stderr)
        raise SystemExit(1)
