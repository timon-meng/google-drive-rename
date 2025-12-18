"""
Setup script for Folder Rename Tool
This is used by py2app as an alternative to PyInstaller
"""

from setuptools import setup

APP = ['main.py']
DATA_FILES = ['README.md']
OPTIONS = {
    'argv_emulation': False,
    'packages': ['tkinter'],
    'includes': ['tkinter'],
    'iconfile': None,
    'plist': {
        'CFBundleName': 'Folder Rename Tool',
        'CFBundleDisplayName': 'Folder Rename Tool',
        'CFBundleGetInfoString': 'Folder Rename Tool - Rename files between folders',
        'CFBundleIdentifier': 'com.folderrenametool.app',
        'CFBundleVersion': '1.0.0',
        'CFBundleShortVersionString': '1.0.0',
        'NSHumanReadableCopyright': 'Copyright 2024',
        'NSHighResolutionCapable': True,
    }
}

setup(
    name='Folder Rename Tool',
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)

