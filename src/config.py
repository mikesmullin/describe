"""Configuration and constants for the describe tool."""

import os
from pathlib import Path

try:
    from dotenv import load_dotenv
except ImportError:
    # dotenv not available, will try to load from env only
    load_dotenv = None

# Project directories
PROJECT_ROOT = Path(__file__).parent.parent
MODELS_DIR = PROJECT_ROOT / "models"

# Load environment variables from .env file if available
if load_dotenv is not None:
    env_file = PROJECT_ROOT / ".env"
    if env_file.exists():
        load_dotenv(env_file)

# Environment variables (from .env file or process environment)
XAI_API_KEY = os.getenv("XAI_API_KEY", "")

# Supported models
SUPPORTED_MODELS = {"yolo", "sam", "grok"}

# Grok model configuration
GROK_MODEL = "grok-4-1-fast-non-reasoning"  # (fast,cheap) and supports {text,image} -> {text} modalities

# Image file extensions
IMAGE_EXTENSIONS = {
    ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".tiff", ".tif",
    ".svg", ".ico", ".heic", ".heif"
}

# Text file MIME types that we support
TEXT_MIME_TYPES = {
    "text/plain",
    "text/html",
    "text/css",
    "text/javascript",
    "application/json",
    "application/xml",
    "text/xml",
}

# Image MIME types
IMAGE_MIME_TYPES = {
    "image/jpeg",
    "image/png",
    "image/gif",
    "image/bmp",
    "image/webp",
    "image/tiff",
    "image/svg+xml",
    "image/vnd.microsoft.icon",
    "image/heic",
    "image/heif",
}
