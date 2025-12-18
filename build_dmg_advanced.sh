#!/bin/bash

# Advanced DMG building script with better DMG layout
# This creates a more professional DMG with background and proper layout

set -e

echo "=== Building Advanced DMG for Folder Rename Tool ==="

# Check if we're on macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo "Error: This script must be run on macOS"
    exit 1
fi

# Install create-dmg if available, otherwise use hdiutil
if command -v create-dmg &> /dev/null; then
    USE_CREATE_DMG=true
else
    USE_CREATE_DMG=false
    echo "Note: create-dmg not found. Install with: brew install create-dmg"
    echo "Falling back to hdiutil..."
fi

# Install PyInstaller if needed
if ! python3 -c "import PyInstaller" 2>/dev/null; then
    echo "Installing PyInstaller..."
    pip3 install --upgrade pyinstaller
fi

# Clean previous builds
echo "Cleaning previous builds..."
rm -rf build dist *.spec __pycache__

# Create the .app bundle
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
DMG_NAME="Folder_Rename_Tool"
DMG_PATH="dist/${DMG_NAME}.dmg"
APP_PATH="dist/Folder Rename Tool.app"
VOLUME_NAME="Folder Rename Tool"

# Remove existing DMG
rm -f "$DMG_PATH"

if [ "$USE_CREATE_DMG" = true ]; then
    # Use create-dmg for better DMG creation
    echo "Creating DMG with create-dmg..."
    create-dmg \
        --volname "$VOLUME_NAME" \
        --volicon NONE \
        --window-pos 200 120 \
        --window-size 600 400 \
        --icon-size 100 \
        --icon "Folder Rename Tool.app" 150 200 \
        --hide-extension "Folder Rename Tool.app" \
        --app-drop-link 450 200 \
        "$DMG_PATH" \
        "$APP_PATH"
else
    # Fallback to hdiutil
    echo "Creating DMG with hdiutil..."
    DMG_TEMP="dist/dmg_temp"
    rm -rf "$DMG_TEMP"
    mkdir -p "$DMG_TEMP"
    
    cp -R "$APP_PATH" "$DMG_TEMP/"
    ln -s /Applications "$DMG_TEMP/Applications"
    
    hdiutil create -volname "$VOLUME_NAME" \
        -srcfolder "$DMG_TEMP" \
        -ov \
        -format UDZO \
        "$DMG_PATH"
    
    rm -rf "$DMG_TEMP"
fi

echo ""
echo "=== Build Complete ==="
echo "DMG file created at: $DMG_PATH"
echo ""
echo "File size: $(du -h "$DMG_PATH" | cut -f1)"
echo ""
echo "To distribute:"
echo "  1. Share the DMG file: $DMG_PATH"
echo "  2. Users can double-click to mount the DMG"
echo "  3. Drag 'Folder Rename Tool.app' to Applications folder"
echo ""

