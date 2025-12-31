#!/bin/bash
# Download script for Describe tool models

set -e

MODELS_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/models" && pwd)"

echo "Downloading YOLO model..."
wget -O "$MODELS_DIR/yolov8n.pt" https://github.com/ultralytics/assets/releases/download/v8.2.0/yolov8n.pt

echo "Downloading SAM model..."
wget -O "$MODELS_DIR/sam_b.pt" https://github.com/ultralytics/assets/releases/download/v0.0.0/sam_b.pt

echo "Done! Models downloaded to $MODELS_DIR"
