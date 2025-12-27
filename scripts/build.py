#!/usr/bin/env python3
"""
Build script for creating distributable packages.
"""
import subprocess
import sys
import shutil
from pathlib import Path

def clean_build():
    """Clean build artifacts."""
    dirs_to_remove = ["build", "dist", "*.egg-info", "__pycache__"]
    for pattern in dirs_to_remove:
        for path in Path(".").glob(pattern):
            if path.is_dir():
                shutil.rmtree(path)
            else:
                path.unlink(missing_ok=True)
    print("✓ Cleaned build artifacts")

def run_tests():
    """Run test suite."""
    print("Running tests...")
    result = subprocess.run([sys.executable, "-m", "pytest", "tests/", "-v"])
    if result.returncode != 0:
        print("✗ Tests failed!")
        sys.exit(1)
    print("✓ Tests passed")

def build_package():
    """Build source and wheel distributions."""
    print("Building package...")
    result = subprocess.run([sys.executable, "-m", "build"])
    if result.returncode != 0:
        print("✗ Build failed!")
        sys.exit(1)
    print("✓ Package built successfully")

def main():
    """Main build process."""
    print("Starting build process...")
    
    # Clean previous builds
    clean_build()
    
    # Run tests
    run_tests()
    
    # Build package
    build_package()
    
    print("\n✅ Build completed successfully!")
    print("Distributables available in 'dist/' directory")

if __name__ == "__main__":
    main()