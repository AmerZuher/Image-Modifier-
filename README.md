# Image Modifier & Organizer

A powerful Python toolset to automatically organize your image collection, remove duplicates, and find similar patterns.

## Features

- **📷 Smart Categorization**: Automatically sorts your images into "Desktop" (Landscape) and "Mobile" (Portrait) folders based on their aspect ratio.
- **👯 Duplicate Removal**: Scans your folders for identical images and identifies duplicates by their visual hash. It intelligently keeps the highest quality/file size version and helps you reclaim disk space.
- **🔍 Pattern Matching**: Find images that are visually similar to a reference image, even if they have different resolutions or minor edits.
- **📁 Clean Organization**: Uses modern `pathlib` for safe and efficient file operations.

## Installation

1. Ensure you have Python 3.7+ installed.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to Use

Simply run the main script and follow the on-screen menu:

```bash
python Run.py
```

### Menu Options

1. **Categorize Images**: Select a source folder and a destination. The tool will sort images into `Desktop imgs` and `Mobile imgs`.
2. **Delete Duplicate Images**: Scans a directory for identical images. It will show you exactly what it found and ask for confirmation before deleting.
3. **Find Similar Images**: Pick a reference image and a search folder to find visual matches.

## Requirements

- `Pillow`: Image processing library.
- `ImageHash`: For perceptual image hashing.
- `NumPy`: For numerical computations.
- `Tkinter`: For easy folder selection (standard in most Python installs).

---

_Note: This tool is designed for efficient local image management. Always keep a backup of important media._
