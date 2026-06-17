import asyncio
import logging
from typing import List, Dict, Any, Optional
import aiohttp
from bs4 import BeautifulSoup

from scraper.parsers.html_parser import HTMLParser

logger = logging.getLogger(__name__)


class AsyncScraper:
    """
    Asynchronous scraper for high-performance scraping
    Uses aiohttp for concurrent HTTP requests
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        self.config = config or {}
        self.parser = HTMLParser(self.config.get("selectors", {}))
        self.timeout = aiohttp.ClientTimeout(total=self.config.get("timeout", 30))
        self.max_concurrent = self.config.get("max_concurrent", 10)
        self.delay = self.config.get("delay", 0.5)
        
    async def fetch(self, session: aiohttp.ClientSession, url: str) -> Dict[str, Any]:
        """Fetch a single URL"""
        try:
            async with session.get(url) as response:
                content = await response.text()
                
                return {
                    "url": url,
                    "status": response.status,
                    "content": content,
                    "headers": dict(response.headers)
                }
        except Exception as e:
            logger.error(f"Error fetching {url}: {e}")
            return {
                "url": url,
                "error": str(e)
            }
    
    async def scrape_one(self, session: aiohttp.ClientSession, url: str, parse: bool = True) -> Dict[str, Any]:
        """Scrape a single URL with rate limiting"""
        await asyncio.sleep(self.delay)
        
        result = await self.fetch(session, url)
        
        if parse and "content" in result:
            parsed_data = self.parser.parse(result["content"], base_url=url)
            result["data"] = parsed_data
        
        return result
    
    async def scrape_many(self, urls: List[str], parse: bool = True) -> List[Dict[str, Any]]:
        """
        Scrape multiple URLs concurrently
        
        Args:
            urls: List of URLs to scrape
            parse: Whether to parse HTML content
            
        Returns:
            List of results
        """
        connector = aiohttp.TCPConnector(limit=self.max_concurrent)
        
        async with aiohttp.ClientSession(
            timeout=self.timeout,
            connector=connector
        ) as session:
            tasks = [self.scrape_one(session, url, parse) for url in urls]
            results = await asyncio.gather(*tasks)
            
        return results
    
    def scrape(self, urls: List[str], parse: bool = True) -> List[Dict[str, Any]]:
        """
        Synchronous wrapper for async scraping
        
        Args:
            urls: List of URLs to scrape
            parse: Whether to parse HTML content
            
        Returns:
            List of results
        """
        return asyncio.run(self.scrape_many(urls, parse))


# Example usage
if __name__ == "__main__":
    from scraper.utils.logger import setup_logger
    from scraper.storage import JSONStorage
    
    setup_logger(level="INFO")
    
    config = {
        "max_concurrent": 5,
        "delay": 0.5,
        "selectors": {
            "title": "h1",
            "content": "p"
        }
    }
    
    urls = [
        "https://example.com",
        "https://example.com/page1",
        "https://example.com/page2",
    ]
    
    scraper = AsyncScraper(config)
    results = scraper.scrape(urls, parse=True)
    
    print(f"Scraped {len(results)} URLs")
    
    # Save results
    storage = JSONStorage("output/async_results.json")
    storage.save(results)
