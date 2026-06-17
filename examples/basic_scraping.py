#!/usr/bin/env python3
"""
Example: Basic web scraping with the Scraper class
"""

from scraper.core.scraper import Scraper
from scraper.storage import JSONStorage

# Configuration
config = {
    "strategy": "requests",
    "delay": 1,
    "timeout": 30,
    "selectors": {
        "title": "h1",
        "paragraphs[]": "p",
        "links[]": "a"
    }
}

# Initialize scraper
scraper = Scraper(config)

# Scrape a single URL
result = scraper.scrape("https://example.com", parse=True)

print(f"Scraped: {result['url']}")
print(f"Status: {result['status']}")
print(f"Data: {result['data']}")

# Save to file
storage = JSONStorage("output/example_output.json")
storage.save([result])

# Scrape multiple URLs
urls = [
    "https://example.com/page1",
    "https://example.com/page2",
    "https://example.com/page3"
]

results = scraper.scrape_multiple(urls)

print(f"\nScraped {len(results)} URLs")

# Save all results
storage.save(results)

# Cleanup
scraper.close()

print("\nDone!")
