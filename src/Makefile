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