# Python Project Structure & Development Workflow Guide

## 1. Standard Project Structure

```
my_project/
│
├── src/                         # Source code (alternative: my_project/)
│   ├── __init__.py
│   ├── main.py
│   ├── modules/
│   │   ├── __init__.py
│   │   ├── module_a.py
│   │   └── module_b.py
│   └── utils/
│       ├── __init__.py
│       └── helpers.py
│
├── tests/                       # Test files
│   ├── __init__.py
│   ├── test_main.py
│   └── test_modules/
│
├── docs/                        # Documentation
│   ├── conf.py
│   └── index.rst
│
├── scripts/                     # Build/deployment scripts
│   ├── build.py
│   ├── deploy.sh
│   └── setup_env.py
│
├── data/                        # Sample/test data
│   ├── input/
│   └── output/
│
├── .gitignore                   # Git ignore rules
├── README.md                    # Project documentation
├── LICENSE                      # License file
├── requirements.txt             # Dependencies
├── requirements-dev.txt         # Development dependencies
├── setup.py                     # Package setup (for libraries)
├── setup.cfg                    # Configuration
├── pyproject.toml              # Modern build configuration
├── Makefile                     # Task automation
├── Dockerfile                   # Containerization
└── .github/                     # GitHub workflows
    └── workflows/
        └── ci-cd.yml
```

## 2. Step-by-Step Creation Guide

### Step 1: Initialize Project Structure
```bash
# Create project directory
mkdir my_project
cd my_project

# Initialize Git repository
git init

# Create directory structure
mkdir -p src/my_project tests docs scripts data/input data/output

# Create Python packages
touch src/my_project/__init__.py
touch src/my_project/main.py
touch src/my_project/modules/__init__.py
touch tests/__init__.py

# Create configuration files
touch README.md LICENSE requirements.txt setup.py pyproject.toml .gitignore
```

### Step 2: Set Up Virtual Environment & Dependencies
```bash
# Create virtual environment (choose one method)
python -m venv venv              # Windows/Linux/macOS

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

# Install core dependencies
pip install --upgrade pip setuptools wheel

# Create requirements files
echo "numpy>=1.21.0" > requirements.txt
echo "pandas>=1.3.0" >> requirements.txt

echo "pytest>=7.0.0" > requirements-dev.txt
echo "pytest-cov>=3.0.0" >> requirements-dev.txt
echo "black>=22.0.0" >> requirements-dev.txt
echo "flake8>=4.0.0" >> requirements-dev.txt
echo "mypy>=0.930" >> requirements-dev.txt

# Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### Step 3: Configure Project Files

**.gitignore:**
```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environment
venv/
env/
ENV/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~
```

**pyproject.toml:**
```toml
[build-system]
requires = ["setuptools>=61.0", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "my_project"
version = "0.1.0"
description = "My Python Project"
readme = "README.md"
requires-python = ">=3.8"
dependencies = [
    "numpy>=1.21.0",
    "pandas>=1.3.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.0.0",
    "pytest-cov>=3.0.0",
    "black>=22.0.0",
    "flake8>=4.0.0",
    "mypy>=0.930",
]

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

**setup.py (alternative/legacy):**
```python
from setuptools import setup, find_packages

setup(
    name="my_project",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "numpy>=1.21.0",
        "pandas>=1.3.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "black>=22.0.0",
        ]
    },
)
```

## 3. Development Workflow Automation

**Makefile:**
```makefile
.PHONY: help install test lint format clean build deploy

help:
	@echo "Available commands:"
	@echo "  install     Install dependencies"
	@echo "  test        Run tests"
	@echo "  lint        Run linter"
	@echo "  format      Format code"
	@echo "  typecheck   Run type checking"
	@echo "  check       Run all checks"
	@echo "  build       Build package"
	@echo "  clean       Clean build artifacts"
	@echo "  run         Run application"

install:
	pip install -r requirements.txt
	pip install -r requirements-dev.txt

test:
	pytest tests/ -v --cov=src/my_project --cov-report=html

lint:
	flake8 src/ tests/ --max-line-length=88

format:
	black src/ tests/

typecheck:
	mypy src/

check: lint typecheck test

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf .pytest_cache/
	rm -rf .coverage
	rm -rf htmlcov/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

build:
	python -m build

run:
	python -m src.my_project.main
```

## 4. Build Process Scripts

**scripts/build.py:**
```python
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
```

## 5. Deployment & Executable Creation

### Option A: PyInstaller (Standalone Executable)

```bash
# Install PyInstaller
pip install pyinstaller

# Create spec file (optional)
pyinstaller --name=MyApp --onefile --windowed src/my_project/main.py

# Or use this simpler command
pyinstaller --onefile src/my_project/main.py

# The executable will be in dist/
```

**scripts/build_exe.py:**
```python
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
```

### Option B: Docker Containerization

**Dockerfile:**
```dockerfile
# Use Python slim image
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY src/ ./src/
COPY data/ ./data/

# Create non-root user
RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
USER appuser

# Run application
CMD ["python", "-m", "src.my_project.main"]
```

**Build and run Docker:**
```bash
# Build image
docker build -t my_project:latest .

# Run container
docker run -it --rm my_project:latest

# Run with volume mount (for development)
docker run -it --rm -v $(pwd)/data:/app/data my_project:latest
```

### Option C: Deploy to PyPI (for libraries)

**scripts/deploy.py:**
```python
#!/usr/bin/env python3
"""
Deploy package to PyPI.
"""
import subprocess
import sys

def deploy_to_pypi(test=True):
    """Upload package to PyPI."""
    # Build package first
    print("Building package...")
    subprocess.run([sys.executable, "-m", "build"], check=True)
    
    # Upload to PyPI
    if test:
        print("Uploading to TestPyPI...")
        subprocess.run([
            sys.executable, "-m", "twine",
            "upload", "--repository", "testpypi",
            "dist/*"
        ], check=True)
        print("✓ Uploaded to TestPyPI: https://test.pypi.org/")
    else:
        print("Uploading to PyPI...")
        subprocess.run([
            sys.executable, "-m", "twine",
            "upload", "dist/*"
        ], check=True)
        print("✓ Uploaded to PyPI: https://pypi.org/")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--production", action="store_true")
    args = parser.parse_args()
    
    deploy_to_pypi(test=not args.production)
```

## 6. Complete Development Workflow

```bash
# 1. Clone and setup
git clone <repository_url>
cd my_project
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt -r requirements-dev.txt

# 2. Development cycle
# Make changes to code
# Run tests
make test

# Format code
make format

# Run all checks
make check

# 3. Build
python scripts/build.py

# 4. Create executable (optional)
python scripts/build_exe.py

# 5. Deploy
# For applications: docker build -t myapp .
# For libraries: python scripts/deploy.py --production
```

## 7. CI/CD Pipeline Example

**.github/workflows/ci-cd.yml:**
```yaml
name: CI/CD Pipeline

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.8", "3.9", "3.10"]

    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
        pip install -r requirements-dev.txt
    
    - name: Lint
      run: make lint
    
    - name: Type check
      run: make typecheck
    
    - name: Test
      run: make test

  deploy:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: "3.9"
    
    - name: Install dependencies
      run: |
        pip install build twine
    
    - name: Build and publish
      env:
        TWINE_USERNAME: ${{ secrets.PYPI_USERNAME }}
        TWINE_PASSWORD: ${{ secrets.PYPI_PASSWORD }}
      run: |
        python -m build
        twine upload dist/*
```

