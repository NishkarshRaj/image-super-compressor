# Image Super Compressor

Reduces any image to under 1MB using iterative quality and resolution optimization.

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
# Basic usage (outputs to <filename>_compressed.jpg)
python compressor.py image.png

# Custom output path
python compressor.py image.png output.jpg
```

## How It Works

1. Converts image to RGB (handles PNG transparency)
2. Iteratively reduces JPEG quality (85 → 20)
3. If still too large, scales down resolution (10% increments)
4. Repeats until file size is under 1MB

## Example

```bash
python compressor.py Nish.png
# ✓ Compressed: Nish.png -> Nish_compressed.jpg
#   Size: 0.95MB | Quality: 45 | Scale: 100%
```
