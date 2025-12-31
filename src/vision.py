"""Vision model wrappers for YOLO and SAM."""

import os
import sys
import warnings
from pathlib import Path

from PIL import Image

from .config import MODELS_DIR

# Suppress warnings
os.environ["TRANSFORMERS_VERBOSITY"] = "error"
warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", category=UserWarning)

# Lazy-loaded models
_yolo_model = None
_sam_model = None


def _get_yolo():
    """Load YOLO model lazily."""
    global _yolo_model
    if _yolo_model is None:
        try:
            from ultralytics import YOLO
            model_path = MODELS_DIR / "yolov8n.pt"
            if not model_path.exists():
                print(
                    f"Error: YOLO model not found at {model_path}\n"
                    "Run ./download.sh to download models.",
                    file=sys.stderr
                )
                raise SystemExit(1)
            _yolo_model = YOLO(str(model_path))
        except ImportError:
            print("Error: ultralytics not installed", file=sys.stderr)
            raise SystemExit(1)
    return _yolo_model


def _get_sam():
    """Load SAM model lazily."""
    global _sam_model
    if _sam_model is None:
        try:
            from ultralytics import SAM
            model_path = MODELS_DIR / "sam_b.pt"
            if not model_path.exists():
                print(
                    f"Error: SAM model not found at {model_path}\n"
                    "Run ./download.sh to download models.",
                    file=sys.stderr
                )
                raise SystemExit(1)
            _sam_model = SAM(str(model_path))
        except ImportError:
            print("Error: ultralytics not installed", file=sys.stderr)
            raise SystemExit(1)
    return _sam_model


def yolo_describe(image_path: str, prompt: str) -> str:
    """
    Use YOLO for object detection and return a text description.
    
    Args:
        image_path: Path to the image file
        prompt: User's question about the image
    
    Returns:
        Text description of detected objects
    """
    model = _get_yolo()
    image_path = Path(image_path)
    
    # Run detection
    results = model(str(image_path))
    result = results[0]
    
    # Build description
    if result.boxes and len(result.boxes) > 0:
        detections = []
        for box in result.boxes:
            class_id = int(box.cls[0])
            class_name = result.names[class_id]
            confidence = float(box.conf[0])
            detections.append(f"{class_name} (confidence: {confidence:.2f})")
        
        description = f"Detected objects in the image:\n"
        for i, detection in enumerate(detections, 1):
            description += f"{i}. {detection}\n"
    else:
        description = "No objects detected in the image."
    
    return description


def sam_describe(image_path: str, prompt: str) -> str:
    """
    Use SAM for image segmentation and return a text description.
    
    Args:
        image_path: Path to the image file
        prompt: User's question about the image
    
    Returns:
        Text description of segmented regions
    """
    model = _get_sam()
    image_path = Path(image_path)
    
    # Run segmentation
    results = model(str(image_path))
    result = results[0]
    
    # Build description
    if result.masks and len(result.masks) > 0:
        num_masks = len(result.masks)
        description = f"Found {num_masks} distinct regions/objects in the image through segmentation.\n"
        description += f"The image has been segmented into {num_masks} mask(s)."
    else:
        description = "No distinct regions were segmented in the image."
    
    return description
