#!/usr/bin/env python3
"""
Example: Scraping news articles with pagination
"""

import logging
from scraper.core.scraper import Scraper
from scraper.parsers.html_parser import HTMLParser
from scraper.storage import JSONStorage, SQLiteStorage
from scraper.utils.logger import setup_logger

logger = setup_logger(level="INFO", log_file="logs/news_scraper.log")


def scrape_news_site():
    """
    Example: Scraping a news website with multiple pages
    """
    
    # Configuration
    config = {
        "strategy": "requests",
        "delay": 2,
        "timeout": 30,
        "respect_robots": True,
        "selectors": {
            "headline": "h1.article-title",
            "author": "span.author-name",
            "published_date": "time.published",
            "category": "span.category",
            "content": "div.article-body",
            "tags[]": "a.tag",
            "related_articles[]": "div.related a"
        }
    }
    
    # Initialize scraper
    scraper = Scraper(config)
    parser = HTMLParser()
    
    # Base URL
    base_url = "https://example-news.com"
    
    # Collect article URLs from listing pages
    article_urls = []
    
    logger.info("Collecting article URLs from listing pages...")
    for page in range(1, 4):  # Scrape 3 pages
        listing_url = f"{base_url}/articles?page={page}"
        
        try:
            result = scraper.scrape(listing_url, parse=False)
            links = parser.extract_links(result["content"], base_url=listing_url)
            
            # Filter only article links
            article_links = [
                link for link in links 
                if "/article/" in link and link not in article_urls
            ]
            
            article_urls.extend(article_links)
            logger.info(f"Found {len(article_links)} articles on page {page}")
            
        except Exception as e:
            logger.error(f"Error scraping listing page {page}: {e}")
    
    logger.info(f"Total articles found: {len(article_urls)}")
    
    # Scrape individual articles
    articles = []
    
    for i, url in enumerate(article_urls[:10], 1):  # Limit to 10 for demo
        try:
            logger.info(f"Scraping article {i}/{len(article_urls[:10])}: {url}")
            result = scraper.scrape(url, parse=True)
            
            if result.get("data"):
                article = result["data"]
                article["url"] = url
                article["scraped_at"] = result["metadata"].get("scraped_at")
                articles.append(article)
                
                logger.info(f"  ✓ {article.get('headline', 'No title')[:50]}")
            
        except Exception as e:
            logger.error(f"Error scraping article {url}: {e}")
    
    # Save results
    if articles:
        # Save to JSON
        json_storage = JSONStorage("output/news_articles.json")
        json_storage.save(articles)
        logger.info(f"Saved {len(articles)} articles to JSON")
        
        # Save to database
        db_storage = SQLiteStorage("output/news_articles.db")
        
        # Transform for database
        db_records = [
            {
                "url": article["url"],
                "content": str(article),
                "data": article,
                "status": 200
            }
            for article in articles
        ]
        
        db_storage.save(db_records)
        db_storage.close()
        logger.info(f"Saved {len(articles)} articles to SQLite")
        
        # Print summary
        print(f"\n📰 Scraped {len(articles)} news articles")
        print(f"   JSON: output/news_articles.json")
        print(f"   Database: output/news_articles.db")
        
        # Show sample
        if articles:
            print(f"\n📄 Sample Article:")
            print(f"   Title: {articles[0].get('headline', 'N/A')}")
            print(f"   Author: {articles[0].get('author', 'N/A')}")
            print(f"   Date: {articles[0].get('published_date', 'N/A')}")
            print(f"   Tags: {', '.join(articles[0].get('tags', []))}")
    
    # Cleanup
    scraper.close()
    logger.info("News scraping completed!")


if __name__ == "__main__":
    scrape_news_site()
