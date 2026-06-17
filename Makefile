.PHONY: install test clean run lint format help

help:
	@echo "Available commands:"
	@echo "  make install    - Install dependencies and setup project"
	@echo "  make test       - Run tests with coverage"
	@echo "  make lint       - Run linters"
	@echo "  make format     - Format code with black"
	@echo "  make clean      - Remove build artifacts and cache"
	@echo "  make run        - Run example scraping"

install:
	python3 -m venv venv
	. venv/bin/activate && pip install -r requirements.txt
	. venv/bin/activate && pip install -e .
	cp .env.example .env
	@echo "Installation complete! Activate venv with: source venv/bin/activate"

test:
	pytest tests/ -v --cov=scraper --cov-report=html --cov-report=term

lint:
	flake8 scraper/ tests/ --max-line-length=120
	pylint scraper/ --max-line-length=120

format:
	black scraper/ tests/ examples/
	isort scraper/ tests/ examples/

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	rm -rf htmlcov/
	rm -rf .pytest_cache/
	rm -rf .coverage
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf logs/*.log
	rm -rf output/*

run:
	python examples/basic_scraping.py

dev:
	pip install black flake8 pylint isort
