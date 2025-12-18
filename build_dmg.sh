#!/bin/bash

# Script to build DMG for Mac distribution
# This script will:
# 1. Install dependencies
# 2. Create a .app bundle using PyInstaller
# 3. Create a DMG file

set -e  # Exit on error

echo "=== Building DMG for Folder Rename Tool ==="

# Check if we're on macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo "Error: This script must be run on macOS"
    exit 1
fi

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: python3 is not installed"
    exit 1
fi

# Install PyInstaller if not already installed
echo "Installing PyInstaller..."
pip3 install --upgrade pyinstaller

# Clean previous builds
echo "Cleaning previous builds..."
rm -rf build dist *.spec __pycache__

# Create the .app bundle using PyInstaller
echo "Creating .app bundle..."
pyinstaller --name "Folder Rename Tool" \
    --windowed \
    --onefile \
    --osx-bundle-identifier "com.folderrenametool.app" \
    main.py

# Check if .app was created
if [ ! -d "dist/Folder Rename Tool.app" ]; then
    echo "Error: Failed to create .app bundle"
    exit 1
fi

echo ".app bundle created successfully!"

# Create DMG
echo "Creating DMG file..."

DMG_NAME="Folder_Rename_Tool"
DMG_PATH="dist/${DMG_NAME}.dmg"
APP_PATH="dist/Folder Rename Tool.app"
VOLUME_NAME="Folder Rename Tool"

# Remove existing DMG if it exists
rm -f "$DMG_PATH"

# Create a temporary directory for DMG contents
DMG_TEMP="dist/dmg_temp"
rm -rf "$DMG_TEMP"
mkdir -p "$DMG_TEMP"

# Copy .app to temp directory
cp -R "$APP_PATH" "$DMG_TEMP/"

# Create Applications symlink (optional, for easy drag-to-install)
ln -s /Applications "$DMG_TEMP/Applications"

# Create DMG using hdiutil
hdiutil create -volname "$VOLUME_NAME" \
    -srcfolder "$DMG_TEMP" \
    -ov \
    -format UDZO \
    "$DMG_PATH"

# Clean up temp directory
rm -rf "$DMG_TEMP"

echo ""
echo "=== Build Complete ==="
echo "DMG file created at: $DMG_PATH"
echo ""
echo "To distribute:"
echo "  1. Share the DMG file: $DMG_PATH"
echo "  2. Users can double-click to mount the DMG"
echo "  3. Drag 'Folder Rename Tool.app' to Applications folder"
echo ""

