#!/usr/bin/env python3
"""
Example: Advanced scraping with custom parsing and error handling
"""

import logging
from scraper.core.scraper import Scraper
from scraper.parsers.html_parser import HTMLParser
from scraper.storage import CSVStorage, SQLiteStorage
from scraper.utils.logger import setup_logger

# Setup logging
logger = setup_logger(level="DEBUG", log_file="logs/advanced_example.log")

# Configuration for JavaScript-heavy site
config = {
    "strategy": "selenium",
    "browser": "chrome",
    "headless": True,
    "delay": 2,
    "max_retries": 3,
    "selectors": {
        "title": "h1.main-title",
        "content": "div.content",
        "author": "span.author",
        "date": "time.published"
    }
}

def main():
    logger.info("Starting advanced scraping example")
    
    # Initialize scraper
    scraper = Scraper(config)
    
    # URLs to scrape
    urls = [
        "https://example.com/article1",
        "https://example.com/article2",
        "https://example.com/article3"
    ]
    
    results = []
    
    for url in urls:
        try:
            logger.info(f"Scraping {url}")
            result = scraper.scrape(url, parse=True)
            results.append(result)
            
            # Additional custom parsing
            if result.get("content"):
                parser = HTMLParser()
                
                # Extract all links
                links = parser.extract_links(result["content"], base_url=url)
                result["extracted_links"] = links
                
                # Extract all images
                images = parser.extract_images(result["content"], base_url=url)
                result["extracted_images"] = images
                
                logger.info(f"Found {len(links)} links and {len(images)} images")
                
        except Exception as e:
            logger.error(f"Failed to scrape {url}: {e}")
            continue
    
    # Save to multiple formats
    if results:
        # Save to CSV
        csv_storage = CSVStorage("output/advanced_results.csv")
        csv_storage.save(results)
        logger.info("Saved to CSV")
        
        # Save to SQLite
        db_storage = SQLiteStorage("output/advanced_results.db")
        db_storage.save(results)
        db_storage.close()
        logger.info("Saved to SQLite")
    
    # Cleanup
    scraper.close()
    logger.info("Scraping completed successfully")

if __name__ == "__main__":
    main()
