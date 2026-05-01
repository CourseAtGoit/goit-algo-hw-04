import argparse
from pathlib import Path
import shutil

# Parse command-line arguments
def parse_args():
    parser = argparse.ArgumentParser(description="Copy files from source directory to destination directory, sorted by file extension.")
    parser.add_argument("source", type=str, help="Path to the source directory")
    parser.add_argument("destination", type=str, nargs='?', default="dist", help="Path to the destination directory (default: dist)")
    return parser.parse_args()

# Copy a file to the destination directory, creating subdirectories based on file extension
def copy_file(source_file, destination_path):
    ext = source_file.suffix[1:] or "no_extension"  
    target_dir = destination_path / ext
    target_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy(source_file, target_dir / source_file.name)

# Recursively parse the source directory and copy files to the destination directory
def parse_directory(source_path, destination_path):
    for item in source_path.iterdir():
        if item.is_dir():
            parse_directory(item, destination_path)
        elif item.is_file():
            copy_file(item, destination_path)

def main():
    args = parse_args()
    source_path = Path(args.source)
    destination_path = Path(args.destination)

    if not source_path.is_dir():
        print(f"Error: Source path '{source_path}' is not a directory.")
        return

    try:
        parse_directory(source_path, destination_path)
        print(f"Files have been successfully copied to '{destination_path}'.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()

# for starting the script, use the command:
# python task-01.py <source_directory> [destination_directory]