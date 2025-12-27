#!/usr/bin/env python3
"""
Build executable using PyInstaller.
"""
import subprocess
import sys
from pathlib import Path

def build_executable():
    """Build standalone executable."""
    print("Building executable...")
    
    cmd = [
        "pyinstaller",
        "--onefile",           # Single executable
        "--clean",             # Clean build cache
        "--name=MyApp",        # Output name
        "--add-data=data:data",  # Include data files
        "--hidden-import=optional_module",  # Force include modules
        "src/my_project/main.py"
    ]
    
    result = subprocess.run(cmd)
    if result.returncode != 0:
        print("✗ Executable build failed!")
        sys.exit(1)
    
    print(f"✓ Executable created: dist/MyApp")
    print("\nNote: Test the executable on target OS before distribution")

if __name__ == "__main__":
    build_executable()