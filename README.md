# Scorpion

A Python metadata inspection tool that reports image file attributes and embedded metadata for JPEG, PNG, GIF, and BMP files.

## Requirements

- Python 3
- Pillow

Install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
./scorpion FILE1 [FILE2 ...]
```

Example:

```bash
./scorpion test_images/exif.jpg test_images/text.png
./scorpion test_images/*
```

The tool displays dimensions, file size, EXIF fields, creation-date tags, and GPS metadata when available.
