# Folder File Rename Tool

A GUI application that compares files between two folders and renames files in the second folder to match the names in the first folder.

## Features

- **Graphical User Interface**: Easy-to-use GUI built with tkinter
- **Folder Selection**: Select two folders using intuitive buttons
- **Recursive Scanning**: Scans all files including those in subfolders
- **File Comparison**: Compares file names between the two folders
- **Smart Character Mapping**: Handles character substitutions (e.g., `_` ↔ `|`) to match files with different naming conventions
- **Fast & Accurate**: Optimized for handling thousands of files with 100% accuracy
- **Smart Renaming**: Renames files in Folder 2 to match names in Folder 1 based on directory structure and character mapping

## Requirements

- Python 3.6 or higher
- tkinter (usually included with Python)

## Usage

1. Run the application:
   ```bash
   python main.py
   ```

2. **Select Folder 1 (Source)**: Click "Select Folder 1" button and choose the source folder whose file names you want to use as reference.

3. **Select Folder 2 (Target)**: Click "Select Folder 2" button and choose the target folder whose files will be renamed.

4. **Configure Character Mapping** (if needed): Set up character substitutions in the Character Mapping section. For example, if Folder 2 has `_` that should be replaced with `|` from Folder 1, enter `_` → `|`.

5. **Scan Folders**: Click "Scan Folders" button to:
   - Recursively scan both folders
   - Build dictionaries of all files
   - Compare file names using character mapping
   - Display comparison results

6. **Review Results**: The results panel will show:
   - Files only in Folder 1
   - Files only in Folder 2 (unmatched)
   - Files matched and ready to rename
   - Preview of files that will be renamed

7. **Rename Files**: Click "Rename Files in Folder 2" button to rename files in Folder 2 to match Folder 1. You'll be asked to confirm before proceeding.

## How It Works

- The application creates temporary dictionaries storing file names with their relative paths from the base folder
- Files are matched by their directory structure and normalized filenames
- Character mapping is applied to match files with different naming conventions (e.g., `Japan_ori.mp4` in Folder 2 matches `Japan|ori.mp4` in Folder 1)
- Files in the same directory with matching normalized names are paired for renaming
- The renaming preserves the folder structure
- Optimized for speed: handles thousands of files efficiently with O(1) dictionary lookups

## Safety Features

- Confirmation dialog before renaming
- Error handling and reporting
- Progress indicators during scanning and renaming
- Detailed results display

## Building DMG for Mac Distribution

To create a DMG file for distributing the app on macOS:

```bash
# Quick build
chmod +x build_dmg.sh
./build_dmg.sh

# Or use the advanced build script (better DMG layout)
chmod +x build_dmg_advanced.sh
./build_dmg_advanced.sh
```

The DMG file will be created in the `dist/` folder. See `README_BUILD.md` for detailed instructions.

## Notes

- Files are matched by their directory structure and normalized filenames
- Character mapping allows matching files with different naming conventions (e.g., Windows-incompatible characters)
- If a target filename already exists, the rename will be skipped for that file
- The application preserves the folder structure when renaming
- Designed to handle thousands of files with high accuracy and speed

