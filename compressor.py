#!/usr/bin/env python3
"""Super compressor - reduces any image to under 1MB."""

import sys
from pathlib import Path
from PIL import Image

TARGET_SIZE = 1 * 1024 * 1024  # 1MB in bytes


def compress_image(input_path: str, output_path: str = None) -> str:
    """Compress image to under 1MB using iterative quality/resize reduction."""
    input_path = Path(input_path)
    if not output_path:
        output_path = input_path.stem + "_compressed.jpg"
    
    img = Image.open(input_path)
    if img.mode in ('RGBA', 'P'):
        img = img.convert('RGB')
    
    # Start with quality 85, reduce until under target
    quality = 85
    scale = 1.0
    
    while True:
        temp_path = Path(output_path)
        img_resized = img.resize((int(img.width * scale), int(img.height * scale)), Image.LANCZOS)
        img_resized.save(temp_path, 'JPEG', quality=quality, optimize=True)
        
        if temp_path.stat().st_size <= TARGET_SIZE:
            break
        
        # Reduce quality first, then scale
        if quality > 20:
            quality -= 10
        elif scale > 0.3:
            scale -= 0.1
            quality = 85  # Reset quality when scaling down
        else:
            quality -= 5
            if quality < 5:
                break
    
    final_size = temp_path.stat().st_size / 1024 / 1024
    print(f"✓ Compressed: {input_path.name} -> {output_path}")
    print(f"  Size: {final_size:.2f}MB | Quality: {quality} | Scale: {scale:.0%}")
    return str(output_path)


def main():
    if len(sys.argv) < 2:
        print("Usage: python compressor.py <image_path> [output_path]")
        sys.exit(1)
    
    input_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None
    compress_image(input_path, output_path)


if __name__ == "__main__":
    main()
