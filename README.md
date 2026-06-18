# Automated Disk Sanitizer

A simple Python command-line tool to find and remove duplicate files within a directory (including subdirectories), based on file content using MD5 checksums. Helps free up disk space by safely identifying and deleting redundant copies of files.

## Features
- Recursively scans a directory and all subdirectories
- Compares files by content (MD5 checksum), not just filename
- Dry-run mode to preview what would be deleted before deleting
- Keeps the first occurrence of each file and removes the rest
- Skips unreadable files instead of crashing

## Requirements
- Python 3.6 or higher
- No external libraries required (uses Python's built-in `hashlib`, `os`, and `argparse`)

## Installation

```bash
git clone https://github.com/ShrutiGore31/automated-Disk-Sanitizer.git
cd automated-Disk-Sanitizer
```

## Usage

**Step 1 — Preview duplicates (recommended first run):**

```bash
python dedupe.py /path/to/folder --dry-run
```

**Step 2 — Actually delete duplicates:**

```bash
python dedupe.py /path/to/folder
```

### Example Output

```
Keeping: /path/to/folder/photo.jpg
Would delete: /path/to/folder/copy_of_photo.jpg
Would delete: /path/to/folder/backup/photo.jpg
Would delete: 2 file(s)
```

## How It Works
1. The script walks through the given directory and all its subdirectories.
2. For every file, it calculates an MD5 checksum based on the file's content.
3. Files that produce the same checksum are grouped together as duplicates.
4. For each group, the first file found is kept, and the rest are deleted (or just listed, if `--dry-run` is used).

## ⚠️ Warning
This tool permanently deletes files when run without `--dry-run`. Always run with `--dry-run` first to confirm exactly what will be removed before running it for real. The author is not responsible for any data loss.

## Future Improvements
- Add option to choose which file to keep (oldest/newest/by path)
- Add logging to a file
- Add support for excluding specific file types or folders

## License
This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

## Author
Shruti Gore
