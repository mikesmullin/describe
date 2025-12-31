# Describe - File Analysis CLI Tool

Analyze **images**, **text**, and **binary files** with AI models using simple one-line commands.

---

## Quick Start

```bash
# Analyze an image
describe photo.jpg "What's in this photo?"

# Analyze a text file  
describe document.txt "Summarize this"

# Analyze a binary file
describe program.exe "What is this program?"
```

That's it! The tool defaults to **Grok** (best for rich descriptions).

---

## Examples by File Type

### 📸 Image Analysis

**What's the default behavior?**
```bash
describe sunset.png "Describe this scene"
```
Output: Detailed, human-readable description of the image.

**Want to identify objects?**
```bash
describe photo.jpg "What objects are in this image?" -m yolo
```
Output: List of detected objects with confidence scores (fast, ~20ms).

**Want to understand composition?**
```bash
describe landscape.jpg "Analyze the regions" -m sam
```
Output: Identifies and segments distinct regions in the image.

**Want detailed visual reasoning?**
```bash
describe artwork.png "Analyze the artistic composition"
# OR just omit -m (defaults to grok):
describe artwork.png "Analyze the artistic composition"
```
Output: Rich analysis with reasoning and context.

---

### 📄 Text File Analysis

**Summarize a document**
```bash
describe README.md "Summarize this in 3 points"
```

**Extract key information**
```bash
describe article.txt "What are the main topics?"
```

**Analyze code**
```bash
describe script.py "What does this script do?"
```

**Extract from complex files**
```bash
describe data.json "What structure is this JSON?"
describe config.toml "What settings are configured?"
```

---

### 🔍 Binary File Analysis

**Identify an executable**
```bash
describe program.exe "What is this program?"
```
Output: File type, purpose, creator, architecture, security info.

**Analyze a compiled library**
```bash
describe libcrypto.so "What does this library do?"
```

**Inspect an archive**
```bash
describe archive.jar "What's in this JAR file?"
```

---

## Model Selection

By default, `describe` uses **Grok** (provides best descriptions). Override with `-m`:

| Model | Best For | Speed | Command |
|-------|----------|-------|---------|
| **grok** (default) | Rich descriptions, reasoning | Medium | (no flag needed) |
| **yolo** | Fast object detection | ⚡ Fast | `-m yolo` |
| **sam** | Detailed segmentation | Medium | `-m sam` |

---

## Real-World Examples

### Analyzing Photos
```bash
# Selfie analysis
describe my_photo.jpg "Who is in this photo and what are they doing?"

# Product photo
describe product.jpg "List the features visible in this product"

# Scene analysis
describe street_scene.jpg "What's happening in this scene?"
```

### Analyzing Documents
```bash
# Code review
describe main.py "Explain what this code does in simple terms"

# Document analysis
describe research_paper.txt "What are the main findings?"

# Config inspection
describe docker-compose.yml "What services does this setup?"
```

### Binary/Security Analysis
```bash
# Executable inspection
describe unknown.exe "Is this safe? What does it do?"

# Library analysis
describe library.dll "What functions does this library provide?"

# Archive inspection
describe suspicious.zip "What's inside this archive?"
```

---

## Installation

```bash
# 1. Clone or navigate to the project
cd /workspace/cli/describe

# 2. Install (already installed globally)
uv pip install -e .

# 3. Set API key (required for Grok)
export XAI_API_KEY="your-key-here"
```

The tool is already installed globally and available as `describe` command from anywhere.

---

## Requirements

- Python 3.11+
- xAI API key for Grok analysis (get free credits at https://console.x.ai/)
- `file` command (standard on Linux/macOS)

---

## Supported Files

| Type | Examples | Default Model |
|------|----------|---|
| **Images** | .jpg, .png, .gif, .webp, .bmp | Grok |
| **Text** | .txt, .md, .py, .json, .csv, .xml | Grok |
| **Binary** | .exe, .so, .dll, .jar, .pdf, .pyc | Grok |

---

## Tips & Tricks

**Get faster results with YOLO** (if you just need objects):
```bash
describe photo.jpg "What objects?" -m yolo  # ~20ms
```

**Combine with other tools**:
```bash
# Analyze latest screenshot
describe ~/Pictures/Screenshot*.png "What's this?"

# Analyze file from remote URL
curl -o file.pdf https://example.com/doc.pdf
describe file.pdf "Summarize this PDF"
```

**Ask specific questions**:
```bash
# Generic - works but less focused
describe photo.jpg "Tell me about this"

# Better - specific question
describe photo.jpg "What's the weather like in this photo?"

# Best - actionable question
describe photo.jpg "Can I go outside in these conditions?"
```

---

## How It Works

1. **File Detection** → Automatically identifies file type (image/text/binary)
2. **Analysis** → Sends to appropriate model
3. **Results** → Returns human-friendly explanation

For binary files: Performs forensic analysis (hex dump, entropy, strings) then feeds to Grok for interpretation.

---

## Need Help?

```bash
describe --help
```

---

Enjoy! 🚀


#### For Text

- **`-m grok`** (xAI Grok Text Analysis)
  - Analyzes and answers questions about text files
  - Supports any text-based file format
  - Best for: Text summarization, analysis, and Q&A

## Project Structure

```
describe/
├── src/
│   ├── __init__.py           # Package initialization
│   ├── cli.py                # Main CLI commands
│   ├── config.py             # Configuration and constants
│   ├── file_handler.py       # File type detection
│   ├── vision.py             # YOLO and SAM wrappers
│   └── grok.py               # xAI Grok API integration
├── models/                   # Pre-downloaded ML models (in .gitignore)
│   ├── yolov8n.pt
│   └── sam_b.pt
├── pyproject.toml            # UV project configuration
├── download.sh               # Script to download models if needed
└── README.md                 # This file
```

## Model Downloads

Models are pre-copied from the laptop project. If you need to re-download them:

```bash
./download.sh
```

This will download:
- YOLO v8 Nano model (yolov8n.pt)
- SAM Base model (sam_b.pt)

## Supported File Types

### Images
- JPEG (.jpg, .jpeg)
- PNG (.png)
- WebP (.webp)
- GIF (.gif)
- BMP (.bmp)
- TIFF (.tiff)
- And more...

### Text
- Plain text (.txt)
- HTML (.html)
- JSON (.json)
- XML (.xml)
- JavaScript (.js)
- CSS (.css)
- And more...

## Error Handling

The tool provides helpful error messages for common issues:

```bash
# Missing API key
$ describe image.png "describe this" -m grok
Error: XAI_API_KEY environment variable not set

# Unsupported file type
$ describe archive.zip "analyze this" -m grok
Error: Unsupported file type.
File detected as: application/zip

# Wrong model for file type
$ describe document.txt "describe" -m yolo
Error: Model 'yolo' is for image analysis only.
For text files, use '-m grok'

# Invalid model
$ describe image.png "describe" -m invalid
Error: Invalid model 'invalid'. Must be one of: yolo, sam, grok
```

## API Costs

- **YOLO & SAM**: Free (local inference, no API calls)
- **Grok**: Pay-as-you-go (see https://console.x.ai/ for pricing)

## Troubleshooting

### ImportError for ultralytics
Ensure you've activated the virtual environment and installed dependencies:
```bash
source .venv/bin/activate
uv pip install -e .
```

### File command not found
The tool uses the system `file` command for file type detection. Ensure it's installed:
```bash
# Linux/Mac
which file

# Windows (if WSL)
which file
```

### API Connection Issues
- Verify your XAI_API_KEY is correct
- Check your internet connection
- Ensure the API endpoint is accessible: https://api.x.ai/v1/chat/completions

## Development Notes

### Key Components

1. **file_handler.py**: Uses `subprocess` to call the system `file` command for robust file type detection
2. **vision.py**: Lazy-loads YOLO and SAM models to avoid unnecessary memory usage
3. **grok.py**: Implements xAI REST API integration with base64 image encoding
4. **cli.py**: Typer-based CLI with automatic file type routing

### Testing the Grok Integration

To test with a real API key:

```bash
export XAI_API_KEY="xai-..."
describe test.png "What do you see?" -m grok
```

## Environment Variables

- **`XAI_API_KEY`** (required for Grok): Your xAI API key from https://console.x.ai/
- **`TRANSFORMERS_VERBOSITY`** (optional): Set to suppress model loading warnings

## License

See LICENSE file for details.
