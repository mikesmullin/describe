"""Describe - CLI for analyzing files with VLM/VLA models."""

import sys
from typing import Literal

import typer
from typing_extensions import Annotated

from .config import SUPPORTED_MODELS
from .file_handler import detect_file_type, read_file_content
from .vision import yolo_describe, sam_describe
from .grok import grok_image_describe, grok_text_analyze
from .binary_analysis import analyze_binary_forensic

app = typer.Typer(
    help="Describe files (images or text) using VLM/VLA models",
    no_args_is_help=True,
)


@app.command()
def describe(
    file: Annotated[str, typer.Argument(help="Path to the file to describe")],
    prompt: Annotated[str, typer.Argument(help="Question or prompt about the file")],
    model: Annotated[
        str,
        typer.Option("-m", "--model", help="Model to use: yolo, sam, or grok (default: grok)")
    ] = "grok",
):
    """
    Describe a file (image or text) using the specified model.
    
    The -m/--model flag is optional and defaults to 'grok' for best results.
    
    Examples:
        describe apple.png "What color is the fruit?"
        describe apple.png "What color is the fruit?" -m grok
        describe document.txt "Summarize this"
        describe photo.jpg "What objects are in this image?" -m yolo
    """
    # Validate model choice
    if model not in SUPPORTED_MODELS:
        print(
            f"Error: Invalid model '{model}'. "
            f"Must be one of: {', '.join(SUPPORTED_MODELS)}",
            file=sys.stderr
        )
        raise typer.Exit(1)
    
    # Detect file type
    file_type, mime_type = detect_file_type(file)
    
    # Route to appropriate handler
    if file_type == "image":
        _handle_image(file, prompt, model)
    elif file_type == "text":
        _handle_text(file, prompt, model)
    elif file_type == "binary":
        _handle_binary(file, prompt, model)
    else:
        print(
            f"Error: Unsupported file type.\n"
            f"File detected as: {mime_type}\n"
            f"Supported: images (jpg, png, gif, etc.), text files, and binaries",
            file=sys.stderr
        )
        raise typer.Exit(1)


def _handle_image(file: str, prompt: str, model: str) -> None:
    """Handle image file analysis."""
    if model == "yolo":
        result = yolo_describe(file, prompt)
    elif model == "sam":
        result = sam_describe(file, prompt)
    elif model == "grok":
        result = grok_image_describe(file, prompt)
    else:
        print(f"Error: Unknown model '{model}'", file=sys.stderr)
        raise typer.Exit(1)
    
    print(result)


def _handle_text(file: str, prompt: str, model: str) -> None:
    """Handle text file analysis."""
    # For text files, only Grok is supported (YOLO and SAM are vision-only)
    if model in ("yolo", "sam"):
        print(
            f"Error: Model '{model}' is for image analysis only.\n"
            f"For text files, use '-m grok'",
            file=sys.stderr
        )
        raise typer.Exit(1)
    
    if model == "grok":
        text_content = read_file_content(file)
        result = grok_text_analyze(text_content, prompt)
    else:
        print(f"Error: Unknown model '{model}'", file=sys.stderr)
        raise typer.Exit(1)
    
    print(result)


def _handle_binary(file: str, prompt: str, model: str) -> None:
    """Handle binary file analysis using forensics + Grok interpretation."""
    from .file_handler import detect_file_type
    
    # Get the mime type from file detection
    _, mime_type = detect_file_type(file)
    
    # Generate forensic report
    forensic_report = analyze_binary_forensic(file, mime_type)
    
    # Prepare context for Grok
    context_prompt = f"""I have performed forensic analysis on a binary file. Here's the technical report:

{forensic_report}

Based on this forensic data (hex dump, entropy, embedded strings, and file type), please analyze this binary and:
1. Explain what this binary file is and its purpose
2. Identify the file type and what created it (compiler, framework, etc.)
3. Describe any notable technical characteristics
4. List any security or performance implications based on the entropy and strings found

User's additional analysis request: {prompt}

Provide a clear, human-friendly explanation of what this binary does and what it is."""
    
    if model in ("yolo", "sam"):
        print(
            f"Error: Model '{model}' is for image analysis only.\n"
            f"For binary analysis, use '-m grok'",
            file=sys.stderr
        )
        raise typer.Exit(1)
    
    if model == "grok":
        result = grok_text_analyze(context_prompt, "Analyze this binary based on forensic data")
    else:
        print(f"Error: Unknown model '{model}'", file=sys.stderr)
        raise typer.Exit(1)
    
    print(result)


if __name__ == "__main__":
    app()
