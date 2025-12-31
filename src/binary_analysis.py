"""Binary file forensic analysis."""

import math
from pathlib import Path
from collections import Counter


def calculate_entropy(data: bytes) -> float:
    """Calculate Shannon entropy (0-8, higher = more compressed/random)."""
    if not data:
        return 0
    
    # Count byte frequencies
    freq = Counter(data)
    
    # Calculate entropy using Shannon formula
    entropy = 0
    data_len = len(data)
    for count in freq.values():
        prob = count / data_len
        if prob > 0:
            entropy -= prob * math.log2(prob)
    
    return entropy


def extract_strings(data: bytes, min_length: int = 4) -> list[str]:
    """Extract readable ASCII strings from binary data."""
    strings = []
    current_string = bytearray()
    
    for byte in data:
        # ASCII printable range
        if 32 <= byte <= 126:
            current_string.append(byte)
        else:
            if len(current_string) >= min_length:
                try:
                    strings.append(current_string.decode('ascii'))
                except:
                    pass
            current_string = bytearray()
    
    if len(current_string) >= min_length:
        try:
            strings.append(current_string.decode('ascii'))
        except:
            pass
    
    return strings


def hex_dump(data: bytes, num_bytes: int = 64) -> str:
    """Generate a hex dump of the first N bytes."""
    data = data[:num_bytes]
    hex_str = data.hex()
    
    # Format as hex pairs
    pairs = [hex_str[i:i+2] for i in range(0, len(hex_str), 2)]
    
    # Group into rows of 16 bytes
    rows = []
    for i in range(0, len(pairs), 16):
        row_pairs = pairs[i:i+16]
        hex_line = ' '.join(row_pairs)
        
        # ASCII representation
        row_bytes = data[i*1:(i+16)*1]
        ascii_line = ''.join(chr(b) if 32 <= b <= 126 else '.' for b in row_bytes)
        
        rows.append(f"{i:04x}: {hex_line:<48} {ascii_line}")
    
    return "\n".join(rows)


def analyze_binary_forensic(file_path: str, file_mime_type: str) -> str:
    """
    Perform forensic analysis on a binary file.
    
    Args:
        file_path: Path to the binary file
        file_mime_type: MIME type from `file` command
    
    Returns:
        Forensic report as string
    """
    path = Path(file_path)
    
    if not path.exists():
        return f"Error: File not found: {file_path}"
    
    try:
        with open(file_path, 'rb') as f:
            data = f.read()
    except Exception as e:
        return f"Error reading file: {e}"
    
    lines = []
    file_size = len(data)
    
    # Basic info
    lines.append(f"**Filename**: {path.name}")
    lines.append(f"**MIME Type** (from `file` command): `{file_mime_type}`")
    lines.append(f"**Size**: {file_size:,} bytes ({file_size/1024:.1f} KB)")
    lines.append("")
    
    # Hex dump of magic bytes
    lines.append("**Hex Dump (First 64 bytes)**:")
    lines.append("```")
    lines.append(hex_dump(data, 64))
    lines.append("```")
    lines.append("")
    
    # Entropy analysis
    entropy = calculate_entropy(data)
    lines.append(f"**Entropy**: {entropy:.2f}/8.0")
    if entropy > 7.5:
        lines.append("**Compression Status**: Compressed or encrypted (very high entropy)")
    elif entropy > 6.0:
        lines.append("**Compression Status**: Likely compressed")
    else:
        lines.append("**Compression Status**: Uncompressed or text-like data")
    
    lines.append("")
    
    # String extraction
    strings = extract_strings(data, min_length=4)
    lines.append(f"**Embedded Strings**: {len(strings)} readable ASCII strings found")
    
    if strings:
        lines.append("")
        lines.append("**Sample Strings** (first 20):")
        shown = set()
        for s in strings[:50]:
            if len(shown) >= 20:
                break
            # Skip very common uninteresting strings
            if any(x in s.lower() for x in ['__pycache__', 'site-packages']):
                continue
            if s not in shown and len(s) > 3:
                lines.append(f"  - `{s}`")
                shown.add(s)
    
    return "\n".join(lines)

