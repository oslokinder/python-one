# Hello World Project Structure Example

## 1. Complete Project Structure

Here's a detailed "Hello World" application with multiple components:

```
hello_world_project/
│
├── src/
│   └── helloworld/
│       ├── __init__.py
│       ├── main.py              # Entry point
│       ├── cli.py               # CLI interface
│       ├── gui.py               # GUI interface (optional)
│       ├── core/
│       │   ├── __init__.py
│       │   ├── greeter.py       # Core logic
│       │   └── config.py        # Configuration
│       └── utils/
│           ├── __init__.py
│           ├── formatters.py    # Text formatting
│           └── validators.py    # Input validation
│
├── tests/
│   ├── __init__.py
│   ├── test_greeter.py
│   ├── test_formatters.py
│   └── test_cli.py
│
├── scripts/
│   ├── build.py
│   ├── make_exe.py
│   └── install.py
│
├── data/
│   ├── config.json
│   └── messages/
│       └── greetings.json
│
├── docs/
│   └── usage.md
│
├── .gitignore
├── README.md
├── LICENSE
├── requirements.txt
├── requirements-dev.txt
├── pyproject.toml
├── setup.py
└── Makefile
```

## 2. Source Code Implementation

### `src/helloworld/__init__.py`
```python
"""
Hello World package.
"""
__version__ = "1.0.0"
__author__ = "Your Name"
```

### `src/helloworld/core/greeter.py`
```python
"""
Core greeting functionality.
"""

class Greeter:
    """Greeter class that handles greeting logic."""
    
    def __init__(self, name: str = "World"):
        self.name = name
    
    def greet(self, greeting_type: str = "hello") -> str:
        """
        Generate a greeting message.
        
        Args:
            greeting_type: Type of greeting ('hello', 'hi', 'welcome')
            
        Returns:
            Greeting message string
        """
        greetings = {
            "hello": f"Hello, {self.name}!",
            "hi": f"Hi {self.name}! 👋",
            "welcome": f"Welcome, {self.name}!",
            "formal": f"Good day, {self.name}."
        }
        
        return greetings.get(greeting_type.lower(), f"Hello, {self.name}!")
    
    def greet_multiple(self, names: list) -> str:
        """Greet multiple people."""
        if not names:
            return "Hello, everyone!"
        
        if len(names) == 1:
            return f"Hello, {names[0]}!"
        
        last_name = names[-1]
        other_names = ", ".join(names[:-1])
        return f"Hello, {other_names}, and {last_name}!"
```

### `src/helloworld/utils/formatters.py`
```python
"""
Text formatting utilities.
"""

def format_message(message: str, style: str = "normal") -> str:
    """
    Format a message with different styles.
    
    Args:
        message: The message to format
        style: Formatting style ('normal', 'uppercase', 'lowercase', 'title')
        
    Returns:
        Formatted message
    """
    styles = {
        "normal": message,
        "uppercase": message.upper(),
        "lowercase": message.lower(),
        "title": message.title(),
        "excited": f"{message}!!!",
    }
    
    return styles.get(style, message)


def add_border(message: str, border_char: str = "*") -> str:
    """
    Add a border around a message.
    
    Args:
        message: Message to border
        border_char: Character to use for border
        
    Returns:
        Message with border
    """
    border = border_char * (len(message) + 4)
    return f"{border}\n{border_char} {message} {border_char}\n{border}"
```

### `src/helloworld/core/config.py`
```python
"""
Configuration management.
"""
import json
from pathlib import Path
from typing import Dict, Any

def load_config(config_path: str = None) -> Dict[str, Any]:
    """
    Load configuration from JSON file.
    
    Args:
        config_path: Path to config file
        
    Returns:
        Configuration dictionary
    """
    if config_path is None:
        config_path = Path(__file__).parent.parent.parent / "data" / "config.json"
    
    try:
        with open(config_path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {"default_greeting": "hello", "default_name": "World"}
```

### `src/helloworld/cli.py`
```python
"""
Command Line Interface for Hello World.
"""
import argparse
from typing import List, Optional
from .core.greeter import Greeter
from .utils.formatters import format_message, add_border
from .core.config import load_config

def main_cli(args: Optional[List[str]] = None):
    """
    Main CLI entry point.
    
    Args:
        args: Command line arguments (for testing)
    """
    config = load_config()
    
    parser = argparse.ArgumentParser(
        description="Hello World Greeter - A friendly greeting application",
        epilog="Example: hello-world --name Alice --greeting hi --style uppercase"
    )
    
    parser.add_argument(
        "-n", "--name",
        default=config.get("default_name", "World"),
        help="Name to greet (default: World)"
    )
    
    parser.add_argument(
        "-g", "--greeting",
        choices=["hello", "hi", "welcome", "formal"],
        default=config.get("default_greeting", "hello"),
        help="Type of greeting (default: hello)"
    )
    
    parser.add_argument(
        "-s", "--style",
        choices=["normal", "uppercase", "lowercase", "title", "excited"],
        default="normal",
        help="Output style (default: normal)"
    )
    
    parser.add_argument(
        "-b", "--border",
        action="store_true",
        help="Add border around message"
    )
    
    parser.add_argument(
        "-v", "--version",
        action="version",
        version=f"%(prog)s 1.0.0"
    )
    
    parser.add_argument(
        "extra_names",
        nargs="*",
        help="Additional names to greet"
    )
    
    # Parse arguments
    parsed_args = parser.parse_args(args)
    
    # Create greeter and generate message
    if parsed_args.extra_names:
        all_names = [parsed_args.name] + list(parsed_args.extra_names)
        greeter = Greeter("")  # Empty name since we'll use greet_multiple
        message = greeter.greet_multiple(all_names)
    else:
        greeter = Greeter(parsed_args.name)
        message = greeter.greet(parsed_args.greeting)
    
    # Apply formatting
    formatted_message = format_message(message, parsed_args.style)
    
    # Add border if requested
    if parsed_args.border:
        formatted_message = add_border(formatted_message)
    
    # Output the message
    print(formatted_message)

if __name__ == "__main__":
    main_cli()
```

### `src/helloworld/main.py`
```python
"""
Main entry point for the Hello World application.
"""
import sys
from .cli import main_cli

def main():
    """Main entry point."""
    try:
        main_cli()
    except KeyboardInterrupt:
        print("\nGoodbye! 👋")
        sys.exit(0)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
```

## 3. Configuration Files

### `pyproject.toml`
```toml
[build-system]
requires = ["setuptools>=61.0", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "hello-world"
version = "1.0.0"
description = "A friendly Hello World application"
readme = "README.md"
license = {text = "MIT"}
authors = [
    {name = "Your Name", email = "your.email@example.com"}
]
requires-python = ">=3.8"
classifiers = [
    "Development Status :: 4 - Beta",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.8",
    "Programming Language :: Python :: 3.9",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
]

dependencies = []

[project.optional-dependencies]
dev = [
    "pytest>=7.0.0",
    "pytest-cov>=3.0.0",
    "black>=22.0.0",
    "flake8>=4.0.0",
    "mypy>=0.930",
]

[project.scripts]
hello-world = "helloworld.cli:main_cli"

[tool.black]
line-length = 88
target-version = ['py38']

[tool.mypy]
python_version = "3.8"
warn_return_any = true
warn_unused_configs = true

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
```

### `requirements.txt`
```
# Production dependencies
# (empty for this simple project)
```

### `requirements-dev.txt`
```
pytest>=7.0.0
pytest-cov>=3.0.0
black>=22.0.0
flake8>=4.0.0
mypy>=0.930
pyinstaller>=5.0.0  # For creating executables
```

### `setup.py`
```python
from setuptools import setup, find_packages

setup(
    name="hello-world",
    version="1.0.0",
    author="Your Name",
    description="A friendly Hello World application",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/hello-world",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
    ],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "hello-world=helloworld.cli:main_cli",
        ],
    },
)
```

### `data/config.json`
```json
{
    "default_name": "World",
    "default_greeting": "hello",
    "max_names": 10
}
```

### `data/messages/greetings.json`
```json
{
    "greetings": {
        "hello": "Hello",
        "hi": "Hi",
        "welcome": "Welcome",
        "formal": "Good day"
    },
    "languages": {
        "english": "Hello",
        "spanish": "Hola",
        "french": "Bonjour",
        "german": "Hallo"
    }
}
```

## 4. Test Files

### `tests/test_greeter.py`
```python
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from helloworld.core.greeter import Greeter

def test_greet_default():
    """Test default greeting."""
    greeter = Greeter()
    assert greeter.greet() == "Hello, World!"

def test_greet_with_name():
    """Test greeting with custom name."""
    greeter = Greeter("Alice")
    assert greeter.greet() == "Hello, Alice!"

def test_greet_multiple():
    """Test greeting multiple people."""
    greeter = Greeter()
    result = greeter.greet_multiple(["Alice", "Bob", "Charlie"])
    assert result == "Hello, Alice, Bob, and Charlie!"

def test_greet_empty_list():
    """Test greeting empty list."""
    greeter = Greeter()
    result = greeter.greet_multiple([])
    assert result == "Hello, everyone!"
```

## 5. Build and Execution Commands

### Development Workflow

```bash
# 1. Create and setup project (one-time)
mkdir hello_world_project
cd hello_world_project
python -m venv venv

# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# Install development dependencies
pip install -r requirements-dev.txt

# 2. Run the application directly (during development)
python -m src.helloworld.main
python -m src.helloworld.cli --name Alice

# 3. Install in development mode (for testing CLI)
pip install -e .

# Now you can run it as a command
hello-world --name Bob --greeting hi --style uppercase

# 4. Run tests
pytest tests/ -v
pytest tests/ --cov=src/helloworld --cov-report=html

# 5. Code quality checks
black src/ tests/                    # Format code
flake8 src/ tests/                   # Lint code
mypy src/helloworld                  # Type checking

# 6. Clean up
make clean
```

### Build Commands

```bash
# Build source distribution and wheel
python -m build

# Build only source distribution
python setup.py sdist

# Build only wheel
python setup.py bdist_wheel

# Build with custom script
python scripts/build.py
```

### Create Executable with PyInstaller

```bash
# Basic executable (single file)
pyinstaller --onefile --name=hello-world src/helloworld/cli.py

# With console hidden (for GUI apps)
pyinstaller --onefile --windowed --name=hello-world-gui src/helloworld/cli.py

# Include data files
pyinstaller --onefile \
    --name=hello-world \
    --add-data="data/config.json:data" \
    --add-data="data/messages/greetings.json:data/messages" \
    src/helloworld/cli.py

# Using the build script
python scripts/make_exe.py

# Test the executable
./dist/hello-world --name "Python Developer"
```

### Distribution Commands

```bash
# Create distribution packages
python -m build

# Upload to TestPyPI (for testing)
python -m twine upload --repository testpypi dist/*

# Upload to PyPI (production)
python -m twine upload dist/*

# Install from local build
pip install dist/hello_world-1.0.0-py3-none-any.whl

# Install from source
pip install .
```

## 6. Scripts for Automation

### `scripts/build.py`
```python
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
```

### `scripts/make_exe.py`
```python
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
```

## 7. Quick Start Summary

Here are the essential commands in one place:

```bash
# 1. Clone and setup
git clone <repo>
cd hello_world_project
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate
pip install -r requirements-dev.txt

# 2. Run (development)
python -m src.helloworld.cli --name Developer
python src/helloworld/main.py

# 3. Install and run as command
pip install -e .
hello-world --name "Python User" --style excited

# 4. Run tests
pytest

# 5. Build package
python -m build

# 6. Create executable
pyinstaller --onefile src/helloworld/cli.py

# 7. Install from build
pip install dist/hello_world-1.0.0-py3-none-any.whl
```

This structure provides a professional, maintainable foundation that scales from simple scripts to complex applications. Each component is organized logically, with clear separation of concerns and comprehensive automation scripts.