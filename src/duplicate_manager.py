import os
import time
import imagehash
import numpy as np
from PIL import Image
from pathlib import Path
from collections import defaultdict
from contextlib import suppress

class DuplicateRemover:
    def __init__(self, dirname, hash_size=8):
        self.dirname = Path(dirname)
        self.hash_size = hash_size
        
    def find_duplicates(self):
        """Finds and deletes duplicate images, keeping the largest version."""
        if not self.dirname.exists():
            print(f"Error: Directory {self.dirname} does not exist.")
            return

        print(f"Scanning {self.dirname} for duplicates...\n")
        
        # Supported image extensions
        valid_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.webp'}
        fnames = [f for f in self.dirname.iterdir() if f.is_file() and f.suffix.lower() in valid_extensions]
        
        hashes = defaultdict(list)
        
        for img_path in fnames:
            with suppress(Exception):
                with Image.open(img_path) as img:
                    # Using average_hash for duplicates
                    temp_hash = str(imagehash.average_hash(img, self.hash_size))
                    hashes[temp_hash].append(img_path)
        
        all_duplicates = []
        for h, paths in hashes.items():
            if len(paths) > 1:
                # Sort by size (descending) to keep the biggest image
                paths.sort(key=lambda p: p.stat().st_size, reverse=True)
                primary = paths[0]
                duplicates = paths[1:]
                
                print(f"Found {len(duplicates)} duplicates for: {primary.name}")
                for d in duplicates:
                    print(f"  - {d.name} (will be marked for deletion)")
                all_duplicates.extend(duplicates)
        
        if all_duplicates:
            total_size = sum(p.stat().st_size for p in all_duplicates)
            print(f"\nTotal potential space saved: {total_size / (1024 * 1024):.2f} MB")
            
            choice = input(f"Do you want to delete these {len(all_duplicates)} images? (y/n): ").strip().lower()
            if choice == "y":
                for p in all_duplicates:
                    try:
                        p.unlink()
                        print(f"Deleted: {p.name}")
                    except Exception as e:
                        print(f"Failed to delete {p.name}: {e}")
                print("\nCleanup complete!")
            else:
                print("Deletion cancelled.")
        else:
            print("No duplicates found.")
            
    def find_similar(self, target_image_path, similarity=80):
        """Finds images similar to a specific target image using phash."""
        target_path = Path(target_image_path)
        if not target_path.exists():
            print(f"Error: Target image {target_image_path} not found.")
            return

        threshold = 1 - similarity / 100
        diff_limit = int(threshold * (self.hash_size ** 2))
        
        try:
            with Image.open(target_path) as img:
                target_hash = imagehash.phash(img, self.hash_size)
        except Exception as e:
            print(f"Error opening target image: {e}")
            return

        print(f"Finding images similar to {target_path.name}...\n")
        
        valid_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.webp'}
        for img_path in self.dirname.iterdir():
            if img_path.is_file() and img_path.suffix.lower() in valid_extensions and img_path != target_path:
                with suppress(Exception):
                    with Image.open(img_path) as img:
                        other_hash = imagehash.phash(img, self.hash_size)
                        if (target_hash - other_hash) <= diff_limit:
                            sim_percent = 100 - ((target_hash - other_hash) / (self.hash_size ** 2) * 100)
                            print(f"{img_path.name} is {sim_percent:.1f}% similar")

                    
                    
                    
                
        
            