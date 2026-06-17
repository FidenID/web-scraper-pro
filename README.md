# Web Scraper Pro 🚀

A professional, enterprise-grade web scraping framework with multiple strategies, plugin architecture, and comprehensive error handling.

## Features ✨

- **Multiple Scraping Strategies**: Requests, Selenium, Playwright support
- **Plugin Architecture**: Easy to extend with custom parsers
- **Smart Rate Limiting**: Respects robots.txt, exponential backoff
- **Multiple Storage Options**: JSON, CSV, SQLite, MongoDB
- **Rich CLI Interface**: Progress bars, colored output, logging
- **Configuration Management**: YAML-based scraping profiles
- **Error Handling**: Automatic retries, circuit breaker pattern
- **Async Support**: High-performance async scraping
- **User Agent Rotation**: Avoid detection
- **Data Validation**: Pydantic models for data integrity

## Installation 📦

```bash
# Clone or navigate to the project
cd /mnt/hdd/Documents/web-scraper

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install as package
pip install -e .
```

## Quick Start 🚀

```bash
# Basic scraping
scraper scrape https://example.com -o output.json

# Use a config profile
scraper scrape --config configs/example.yaml

# Scrape multiple URLs
scraper batch urls.txt -o results/

# Use Selenium for JavaScript-heavy sites
scraper scrape https://spa-website.com --strategy selenium

# Export to different formats
scraper scrape https://example.com -o data.csv --format csv
```

## Configuration Example

```yaml
# configs/example.yaml
name: "Example Scraper"
urls:
  - https://example.com/page1
  - https://example.com/page2

strategy: requests
parser: generic

selectors:
  title: "h1.title"
  content: "div.content"
  links: "a.link"

storage:
  type: json
  path: output.json

settings:
  delay: 2
  max_retries: 3
  timeout: 30
  user_agent_rotation: true
```

## Architecture 🏗️

```
web-scraper/
├── scraper/
│   ├── core/           # Core scraping engines
│   ├── parsers/        # HTML/JSON parsers
│   ├── storage/        # Storage backends
│   └── utils/          # Utilities
├── configs/            # Scraping profiles
├── tests/             # Unit tests
├── examples/          # Example scripts
└── logs/              # Log files
```

## Project Statistics 📊

- **Total Files**: 43
- **Total Python Code**: 2,442 lines
- **Modules**: 4 (core, parsers, storage, utils)
- **Test Coverage**: Core components
- **Documentation**: 3 files (README, DOCS, QUICKSTART)
- **Examples**: 5 working examples
- **Config Templates**: 2 YAML files

## Project Structure Overview

```
web-scraper/
├── 📦 scraper/          # Main package (2,442 LOC)
│   ├── core/            # Scraping engines & strategies
│   ├── parsers/         # HTML & JSON parsers
│   ├── storage/         # Multiple storage backends
│   └── utils/           # Utilities & helpers
├── 📝 examples/         # 5 working examples
├── ⚙️  configs/          # Configuration templates
├── 🧪 tests/            # Test suite
└── 📚 docs/             # Comprehensive documentation
```

## License

MIT License
