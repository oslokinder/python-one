#!/usr/bin/env python3
"""
Build script for Hello World project.
"""
import subprocess
import sys
import shutil
from pathlib import Path

def run_command(cmd, description):
    """Run a shell command."""
    print(f"\n📦 {description}...")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"❌ Error: {result.stderr}")
        return False
    print(f"✅ {description} completed")
    return True

def main():
    print("🚀 Starting Hello World build process...")
    
    # Clean previous builds
    print("\n🧹 Cleaning previous builds...")
    for pattern in ["build", "dist", "*.egg-info", "__pycache__"]:
        for path in Path(".").glob(pattern):
            if path.is_dir():
                shutil.rmtree(path, ignore_errors=True)
            else:
                path.unlink(missing_ok=True)
    print("✅ Cleaned build artifacts")
    
    # Run tests
    if not run_command("pytest tests/ -v", "Running tests"):
        sys.exit(1)
    
    # Run code quality checks
    print("\n🔍 Running code quality checks...")
    checks = [
        ("black --check src/ tests/", "Code formatting"),
        ("flake8 src/ tests/", "Linting"),
        ("mypy src/helloworld", "Type checking"),
    ]
    
    for cmd, desc in checks:
        if not run_command(cmd, desc):
            print(f"⚠️  {desc} failed, but continuing...")
    
    # Build package
    if not run_command("python -m build", "Building package"):
        sys.exit(1)
    
    # List created files
    print("\n📁 Created distribution files:")
    for file in Path("dist").glob("*"):
        print(f"  - {file.name}")
    
    print("\n🎉 Build completed successfully!")
    print("💡 To install locally: pip install dist/hello_world-*.whl")
    print("💡 To create executable: python scripts/make_exe.py")

if __name__ == "__main__":
    main()