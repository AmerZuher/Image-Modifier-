import os
import sys
import time
from pathlib import Path

# Try to import tkinter for folder selection dialogs
try:
    from tkinter import Tk, filedialog
    HAS_GUI = True
except (ImportError, ModuleNotFoundError):
    HAS_GUI = False

# Import our custom modules
try:
    from src.duplicate_manager import DuplicateRemover
    from src.category_manager import create_folders, store_images
except ImportError:
    # Adding src to path if needed
    src_path = os.path.join(os.path.dirname(__file__), 'src')
    if os.path.exists(src_path):
        sys.path.append(src_path)
        from duplicate_manager import DuplicateRemover
        from category_manager import create_folders, store_images
    else:
        print("Error: Could not find 'src' directory. Please check your installation.")
        sys.exit(1)

def select_directory(prompt_title):
    """Select directory using GUI if available, otherwise manual input."""
    if HAS_GUI:
        try:
            root = Tk()
            root.withdraw()
            root.attributes('-topmost', True)
            path = filedialog.askdirectory(title=prompt_title)
            root.destroy()
            if path: return path
        except:
            pass
    
    # CLI Fallback
    print(f"\n[!] {prompt_title}")
    path = input("Enter path manually (Leave empty to cancel): ").strip()
    return path if path and os.path.exists(path) else None

def select_file(prompt_title):
    """Select file using GUI if available, otherwise manual input."""
    if HAS_GUI:
        try:
            root = Tk()
            root.withdraw()
            root.attributes('-topmost', True)
            path = filedialog.askopenfilename(title=prompt_title)
            root.destroy()
            if path: return path
        except:
            pass
            
    # CLI Fallback
    print(f"\n[!] {prompt_title}")
    path = input("Enter image path manually (Leave empty to cancel): ").strip()
    return path if path and os.path.exists(path) else None

print("="*80)
print(" IMAGE MODIFIER & ORGANIZER ".center(80, "="))
print("="*80)

while True:
    print(f'''\nAvailable Options:
    0: Exit
    1: Categorize Images (Landscape vs Portrait)
    2: Delete Duplicate Images (Keeps highest quality)
    3: Find Similar Images (Based on a pattern)
    
    [Mode: {"GUI" if HAS_GUI else "CLI Fallback"}]
    ''')
    
    try:
        choice = input('Please choose an option: ').strip()
        if not choice: continue
        choice = int(choice)
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue

    print("-" * 80)

    if choice == 0:
        print('Exiting program...')
        break

    elif choice == 1:
        target_path = select_directory("Select DESTINATION folder")
        if not target_path: continue
        
        folders = create_folders(target_path)

        source_path = select_directory("Select SOURCE folder containing images")
        if not source_path: continue
        
        store_images(source_path, folders)

    elif choice == 2:
        dirname = select_directory("Select folder to scan for DUPLICATES")
        if not dirname: continue
        
        dr = DuplicateRemover(dirname)
        dr.find_duplicates()

    elif choice == 3:
        dirname = select_directory("Select folder to SEARCH within")
        if not dirname: continue
        
        target_img = select_file("Select REFERENCE image")
        if not target_img: continue
        
        dr = DuplicateRemover(dirname)
        dr.find_similar(target_img, 85)

    else:
        print(f'Choice {choice} is not valid, please try again.')
    
    print("-" * 80)





