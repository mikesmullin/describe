"""Grok API integration for image and text analysis."""

import base64
import sys
from pathlib import Path

from openai import OpenAI

from .config import XAI_API_KEY, GROK_MODEL

# Initialize Grok client using OpenAI SDK (compatible with xAI endpoint)
def _get_client() -> OpenAI:
    """Get Grok client using OpenAI SDK."""
    if not XAI_API_KEY:
        print(
            "Error: XAI_API_KEY environment variable not set",
            file=sys.stderr
        )
        raise SystemExit(1)
    
    return OpenAI(
        api_key=XAI_API_KEY,
        base_url="https://api.x.ai/v1"
    )


def _encode_image_to_base64(image_path: str) -> str:
    """Encode image file to base64 string."""
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def _get_image_mime_type(image_path: str) -> str:
    """Determine MIME type from file extension."""
    ext = Path(image_path).suffix.lower()
    mime_types = {
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".png": "image/png",
        ".webp": "image/webp",
        ".gif": "image/gif",
    }
    return mime_types.get(ext, "image/jpeg")


def grok_image_describe(image_path: str, prompt: str) -> str:
    """
    Describe an image using Grok's vision API.
    
    Args:
        image_path: Path to the image file
        prompt: User's prompt/question about the image
        
    Returns:
        Grok's response description
    """
    if not Path(image_path).exists():
        return f"Error: Image file not found: {image_path}"
    
    try:
        # Get API client
        client = _get_client()
        
        # Encode image to base64
        base64_image = _encode_image_to_base64(image_path)
        mime_type = _get_image_mime_type(image_path)
        
        # Create image URL in standard format
        image_url = f"data:{mime_type};base64,{base64_image}"
        
        # Call Grok API using OpenAI SDK
        response = client.chat.completions.create(
            model=GROK_MODEL,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": image_url,
                                "detail": "high",
                            },
                        },
                        {
                            "type": "text",
                            "text": prompt,
                        },
                    ],
                }
            ],
            max_tokens=500,
            temperature=0.7,
        )
        
        return response.choices[0].message.content
            
    except Exception as e:
        return f"Error analyzing image with Grok: {str(e)}"


def grok_text_analyze(text_content: str, prompt: str) -> str:
    """
    Analyze text content using Grok's API.
    
    Args:
        text_content: The text file content to analyze
        prompt: User's analysis request
    
    Returns:
        Grok's analysis response
    """
    try:
        # Get API client
        client = _get_client()
        
        # Combine the file content with user's prompt
        full_prompt = f"{prompt}\n\n---\nContent to analyze:\n{text_content}"
        
        # Call Grok API using OpenAI SDK
        response = client.chat.completions.create(
            model=GROK_MODEL,
            messages=[
                {
                    "role": "user",
                    "content": full_prompt,
                }
            ],
            max_tokens=500,
            temperature=0.7,
        )
        
        return response.choices[0].message.content
            
    except Exception as e:
        return f"Error analyzing text with Grok: {str(e)}"
