#!/usr/bin/env python3
"""
Create executable with PyInstaller.
"""
import subprocess
import sys
from pathlib import Path

def main():
    print("🔨 Creating Hello World executable...")
    
    # Ensure PyInstaller is installed
    try:
        import PyInstaller
    except ImportError:
        print("❌ PyInstaller not installed. Installing...")
        subprocess.run([sys.executable, "-m", "pip", "install", "pyinstaller"])
    
    # Create executable
    cmd = [
        "pyinstaller",
        "--onefile",
        "--name=hello-world",
        "--icon=NONE",  # Add path to .ico file if you have one
        "--clean",
        f"--add-data={Path('data')}{os.pathsep}data",
        "--hidden-import=helloworld.core",
        "--hidden-import=helloworld.utils",
        "src/helloworld/cli.py"
    ]
    
    print(f"Running: {' '.join(cmd)}")
    result = subprocess.run(cmd)
    
    if result.returncode == 0:
        print("\n✅ Executable created successfully!")
        print(f"📁 Location: dist/hello-world")
        print("\n💡 Usage:")
        print("  On Windows: dist\\hello-world.exe --name Alice")
        print("  On Linux/Mac: ./dist/hello-world --name Alice")
    else:
        print("\n❌ Failed to create executable")
        sys.exit(1)

if __name__ == "__main__":
    main()