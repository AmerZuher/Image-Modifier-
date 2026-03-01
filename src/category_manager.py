import shutil
import os
from PIL import Image
from pathlib import Path
from contextlib import suppress

def create_folders(base_path):
    """Creates Desktop and Mobile folders if they don't exist."""
    base = Path(base_path)
    folders = ['Desktop imgs', 'Mobile imgs']
    created_paths = []
    
    for folder_name in folders:
        folder_path = base / folder_name
        if not folder_path.exists():
            folder_path.mkdir(parents=True)
            print(f'Folder "{folder_name}" created successfully.')
        else:
            print(f'Folder "{folder_name}" already exists.')
        created_paths.append(folder_path)
    
    return created_paths

def store_images(source_path, target_folders):
    """Sorts images into Desktop (landscape) or Mobile (portrait) folders."""
    source = Path(source_path)
    if not source.exists():
        print(f"Error: Source path {source_path} does not exist.")
        return

    desktop_folder, mobile_folder = target_folders
    counter = 0
    
    valid_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.webp'}
    
    print(f"Sorting images from {source}...")
    for img_path in source.iterdir():
        if img_path.is_file() and img_path.suffix.lower() in valid_extensions:
            with suppress(Exception):
                with Image.open(img_path) as img:
                    width, height = img.size
                    
                    target = desktop_folder if width >= height else mobile_folder
                    shutil.copy(img_path, target / img_path.name)
                    print(f'| "{img_path.name}" | MOVED TO => | "{target.name}" |')
                    counter += 1

    print(f'\nDone! Successfully processed {counter} images.\n')