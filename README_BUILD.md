# Building DMG for Mac Distribution

This guide explains how to build a DMG file for distributing the Folder Rename Tool on macOS.

## Prerequisites

- macOS (required for building DMG)
- Python 3.6 or higher
- pip (Python package manager)

## Quick Build

Run the build script:

```bash
chmod +x build_dmg.sh
./build_dmg.sh
```

This will:
1. Install PyInstaller (if needed)
2. Create a `.app` bundle
3. Create a DMG file in the `dist/` folder

## Advanced Build (Better DMG Layout)

For a more professional DMG with better layout, use the advanced script:

```bash
# First install create-dmg (optional but recommended)
brew install create-dmg

# Then run the advanced build script
chmod +x build_dmg_advanced.sh
./build_dmg_advanced.sh
```

## Manual Build Steps

If you prefer to build manually:

### 1. Install PyInstaller

```bash
pip3 install pyinstaller
```

### 2. Create .app Bundle

```bash
pyinstaller --name "Folder Rename Tool" \
    --windowed \
    --onefile \
    --osx-bundle-identifier "com.folderrenametool.app" \
    main.py
```

This creates a standalone `.app` bundle that includes Python and all dependencies. Users don't need Python installed to run it.

### 3. Create DMG

```bash
# Create temporary directory
mkdir -p dist/dmg_temp

# Copy .app to temp directory
cp -R "dist/Folder Rename Tool.app" dist/dmg_temp/

# Create Applications symlink
ln -s /Applications dist/dmg_temp/Applications

# Create DMG
hdiutil create -volname "Folder Rename Tool" \
    -srcfolder dist/dmg_temp \
    -ov \
    -format UDZO \
    dist/Folder_Rename_Tool.dmg

# Clean up
rm -rf dist/dmg_temp
```

## Distribution

The DMG file will be created at: `dist/Folder_Rename_Tool.dmg`

Users can:
1. Download the DMG file
2. Double-click to mount it
3. Drag "Folder Rename Tool.app" to their Applications folder
4. Launch from Applications

## Troubleshooting

### "Permission denied" error
Make the script executable:
```bash
chmod +x build_dmg.sh
```

### PyInstaller not found
Install it:
```bash
pip3 install pyinstaller
```

### Code signing (for distribution outside App Store)
If you want to sign the app for distribution:

```bash
# Sign the app
codesign --deep --force --verify --verbose --sign "Developer ID Application: Your Name" "dist/Folder Rename Tool.app"

# Sign the DMG (optional)
codesign --force --verify --verbose --sign "Developer ID Application: Your Name" dist/Folder_Rename_Tool.dmg
```

### Notarization (for macOS Gatekeeper)
For apps distributed outside the App Store, you may need to notarize:

```bash
# Create a zip for notarization
ditto -c -k --keepParent "dist/Folder Rename Tool.app" dist/Folder_Rename_Tool.zip

# Submit for notarization (requires Apple Developer account)
xcrun notarytool submit dist/Folder_Rename_Tool.zip \
    --apple-id "your@email.com" \
    --team-id "YOUR_TEAM_ID" \
    --password "app-specific-password" \
    --wait
```

## File Structure After Build

```
dist/
├── Folder Rename Tool.app/    # The application bundle
└── Folder_Rename_Tool.dmg    # The DMG file for distribution
```

## Notes

- The DMG is compressed (UDZO format) for smaller file size
- The .app bundle is standalone and includes Python and all dependencies
- Users don't need Python installed to run the app
- The app identifier is: `com.folderrenametool.app`

