# Web Scraper Pro - Architecture & Usage Guide

## Architecture Overview

### Core Components

```
┌─────────────────────────────────────────────────────────┐
│                    CLI Interface (cli.py)                │
│  Commands: scrape, batch, run, config                   │
└────────────────┬────────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────────────────┐
│              Core Scraper (core/scraper.py)              │
│  • Strategy Management                                   │
│  • Rate Limiting                                         │
│  • Robots.txt Handling                                   │
│  • Retry Logic                                           │
└────────────┬────────────────────────────────────────────┘
             │
    ┌────────┼────────┐
    ▼        ▼        ▼
┌─────┐  ┌─────┐  ┌──────────┐
│ Req │  │ Sel │  │ Playwright│
│uests│  │enium│  │  (Future) │
└─────┘  └─────┘  └──────────┘
    │        │        │
    └────────┼────────┘
             ▼
┌─────────────────────────────────────────────────────────┐
│                Parsers (parsers/)                        │
│  • HTML Parser (BeautifulSoup)                          │
│  • JSON Parser (JSON + JSONPath)                        │
└────────────┬────────────────────────────────────────────┘
             │
             ▼
┌─────────────────────────────────────────────────────────┐
│               Storage Layer (storage/)                   │
│  • JSON Storage                                          │
│  • CSV Storage                                           │
│  • SQLite Storage                                        │
│  • MongoDB (Future)                                      │
└─────────────────────────────────────────────────────────┘
```

### Design Patterns

1. **Strategy Pattern**: Different scraping strategies (Requests, Selenium, Playwright)
2. **Factory Pattern**: Strategy initialization based on configuration
3. **Repository Pattern**: Storage abstraction layer
4. **Dependency Injection**: Configuration-driven behavior

## Usage Examples

### 1. Command-Line Usage

#### Basic scraping
```bash
# Scrape single URL
scraper scrape https://example.com -o output.json

# Scrape with Selenium
scraper scrape https://spa-site.com --strategy selenium -o data.json

# Scrape to CSV
scraper scrape https://example.com -o data.csv --format csv
```

#### Batch scraping
```bash
# Create URLs file
cat > urls.txt << EOF
https://example.com/page1
https://example.com/page2
https://example.com/page3
EOF

# Scrape all URLs
scraper batch urls.txt -o results.json
```

#### Config-based scraping
```bash
# Create config
scraper config create my-scraper.yaml

# Edit config as needed
vim my-scraper.yaml

# Run scraper
scraper run my-scraper.yaml
```

### 2. Programmatic Usage

#### Simple scraping
```python
from scraper.core.scraper import Scraper

config = {
    "strategy": "requests",
    "selectors": {
        "title": "h1",
        "content": "div.content"
    }
}

scraper = Scraper(config)
result = scraper.scrape("https://example.com")
print(result["data"])
scraper.close()
```

#### Advanced with custom parsing
```python
from scraper.core.scraper import Scraper
from scraper.parsers.html_parser import HTMLParser
from scraper.storage import CSVStorage

config = {
    "strategy": "selenium",
    "browser": "chrome",
    "headless": True
}

scraper = Scraper(config)
parser = HTMLParser()

results = []
for url in urls:
    result = scraper.scrape(url)
    
    # Custom parsing
    links = parser.extract_links(result["content"], base_url=url)
    result["links"] = links
    
    results.append(result)

# Save to CSV
storage = CSVStorage("output.csv")
storage.save(results)

scraper.close()
```

### 3. Configuration Files

```yaml
name: "My Scraper"

urls:
  - https://example.com/page1
  - https://example.com/page2

strategy: selenium

selectors:
  title: "h1.title"
  author: "span.author"
  date: "time.published"
  content: "div.content"
  tags[]: "a.tag"

storage:
  type: json
  path: output/data.json

settings:
  delay: 2
  max_retries: 3
  timeout: 30
  respect_robots: true
  browser: chrome
  headless: true
```

## Features

### Rate Limiting
- Token bucket algorithm
- Configurable delay between requests
- Concurrent request limiting

### Error Handling
- Automatic retries with exponential backoff
- Comprehensive logging
- Graceful degradation

### Robots.txt Support
- Automatic robots.txt parsing
- Per-domain caching
- Configurable respect/ignore

### Multiple Storage Formats
- JSON (structured data)
- CSV (tabular data)
- SQLite (queryable data)
- Easy to extend

### Flexible Parsing
- CSS selectors
- XPath support (via lxml)
- Custom parsers
- Link and image extraction
- Table extraction

## Performance Tips

1. **Use Requests for static content** - Much faster than Selenium
2. **Enable headless mode** - Reduces overhead for Selenium
3. **Adjust rate limiting** - Balance speed with politeness
4. **Use concurrent requests** - For requests strategy only
5. **Cache results** - Avoid re-scraping same URLs

## Extending the Framework

### Adding a new storage backend

```python
# scraper/storage/my_storage.py
class MyStorage:
    def __init__(self, config):
        self.config = config
    
    def save(self, data):
        # Implementation
        pass
    
    def load(self):
        # Implementation
        pass
```

### Adding a custom parser

```python
# scraper/parsers/my_parser.py
class MyParser:
    def parse(self, content):
        # Custom parsing logic
        return parsed_data
```

## Best Practices

1. **Always respect robots.txt** unless you have permission
2. **Use appropriate delays** to avoid overwhelming servers
3. **Handle errors gracefully** and log failures
4. **Test selectors** before running large batches
5. **Store raw HTML** for re-parsing if needed
6. **Monitor resource usage** when using Selenium
7. **Use configuration files** for complex scraping tasks
8. **Version your scraping configs** for reproducibility

## Troubleshooting

### Selenium not working
- Install ChromeDriver or GeckoDriver
- Check browser compatibility
- Try non-headless mode for debugging

### Selectors not matching
- Verify selector syntax with browser DevTools
- Check if content is JavaScript-rendered
- Use Selenium for dynamic content

### Rate limiting issues
- Adjust `delay` in config
- Check robots.txt crawl-delay
- Monitor server response times

### Memory issues
- Process data in batches
- Use streaming for large datasets
- Clean up Selenium instances properly
