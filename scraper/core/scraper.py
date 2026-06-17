import time
import logging
from typing import Optional, Dict, Any, List
from urllib.parse import urlparse, urljoin
from urllib.robotparser import RobotFileParser

from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
import requests

from scraper.core.base_strategy import BaseStrategy, ScraperResponse
from scraper.core.strategies import RequestsStrategy, SeleniumStrategy
from scraper.parsers.html_parser import HTMLParser
from scraper.utils.rate_limiter import RateLimiter

logger = logging.getLogger(__name__)


class Scraper:
    """Main scraper orchestrator"""
    
    STRATEGIES = {
        "requests": RequestsStrategy,
        "selenium": SeleniumStrategy,
    }
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        self.config = config or {}
        self.strategy_name = self.config.get("strategy", "requests")
        self.strategy: BaseStrategy = self._init_strategy()
        self.parser = HTMLParser(self.config.get("selectors", {}))
        self.rate_limiter = RateLimiter(
            delay=self.config.get("delay", 1),
            max_concurrent=self.config.get("concurrent_requests", 1)
        )
        self.respect_robots = self.config.get("respect_robots", True)
        self.robots_cache: Dict[str, RobotFileParser] = {}
    
    def _init_strategy(self) -> BaseStrategy:
        """Initialize scraping strategy"""
        strategy_class = self.STRATEGIES.get(self.strategy_name)
        if not strategy_class:
            raise ValueError(f"Unknown strategy: {self.strategy_name}")
        return strategy_class(self.config)
    
    def _get_robots_parser(self, url: str) -> Optional[RobotFileParser]:
        """Get robots.txt parser for domain"""
        if not self.respect_robots:
            return None
            
        parsed = urlparse(url)
        domain = f"{parsed.scheme}://{parsed.netloc}"
        
        if domain in self.robots_cache:
            return self.robots_cache[domain]
        
        robots_url = urljoin(domain, "/robots.txt")
        rp = RobotFileParser()
        rp.set_url(robots_url)
        
        try:
            rp.read()
            self.robots_cache[domain] = rp
            return rp
        except Exception as e:
            logger.warning(f"Could not read robots.txt from {domain}: {e}")
            return None
    
    def _can_fetch(self, url: str) -> bool:
        """Check if URL can be fetched according to robots.txt"""
        rp = self._get_robots_parser(url)
        if not rp:
            return True
        
        user_agent = self.config.get("user_agent", "*")
        return rp.can_fetch(user_agent, url)
    
    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type((requests.RequestException, TimeoutError))
    )
    def scrape(self, url: str, parse: bool = True, **kwargs) -> Dict[str, Any]:
        """
        Scrape a single URL
        
        Args:
            url: URL to scrape
            parse: Whether to parse the content
            **kwargs: Additional arguments for strategy
            
        Returns:
            Dict with scraped data
        """
        if not self._can_fetch(url):
            logger.warning(f"Skipping {url} due to robots.txt")
            return {"url": url, "error": "Blocked by robots.txt"}
        
        logger.info(f"Scraping {url}")
        
        with self.rate_limiter:
            try:
                response = self.strategy.fetch(url, **kwargs)
                
                result = {
                    "url": url,
                    "status": response.status_code,
                    "content": response.content,
                    "metadata": response.metadata
                }
                
                if parse:
                    parsed_data = self.parser.parse(response.content, base_url=url)
                    result["data"] = parsed_data
                
                return result
                
            except Exception as e:
                logger.error(f"Error scraping {url}: {e}")
                raise
    
    def scrape_multiple(self, urls: List[str], **kwargs) -> List[Dict[str, Any]]:
        """Scrape multiple URLs"""
        results = []
        
        for url in urls:
            try:
                result = self.scrape(url, **kwargs)
                results.append(result)
            except Exception as e:
                logger.error(f"Failed to scrape {url}: {e}")
                results.append({
                    "url": url,
                    "error": str(e)
                })
        
        return results
    
    def close(self):
        """Cleanup resources"""
        self.strategy.close()
