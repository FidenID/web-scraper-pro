import time
import logging
from typing import Optional, Dict, Any
from urllib.parse import urljoin, urlparse

import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.support.ui import WebDriverWait
from fake_useragent import UserAgent

from scraper.core.base_strategy import BaseStrategy, ScraperResponse

logger = logging.getLogger(__name__)


class RequestsStrategy(BaseStrategy):
    """HTTP requests-based scraping strategy"""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        super().__init__(config)
        self.session = requests.Session()
        self.ua = UserAgent() if config.get("rotate_user_agent") else None
        
        # Set default headers
        if not self.ua:
            self.session.headers.update({
                "User-Agent": config.get("user_agent", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
            })
    
    def fetch(self, url: str, **kwargs) -> ScraperResponse:
        """Fetch content using requests"""
        headers = kwargs.get("headers", {})
        
        if self.ua:
            headers["User-Agent"] = self.ua.random
            
        timeout = kwargs.get("timeout", self.config.get("timeout", 30))
        
        try:
            response = requests.get(url, headers=headers, timeout=timeout)
            response.raise_for_status()
            
            return ScraperResponse(
                url=url,
                content=response.text,
                status_code=response.status_code,
                headers=dict(response.headers),
                metadata={"method": "requests"}
            )
        except requests.RequestException as e:
            logger.error(f"Request failed for {url}: {e}")
            raise
    
    def close(self):
        """Close session"""
        self.session.close()


class SeleniumStrategy(BaseStrategy):
    """Selenium-based scraping for JavaScript-heavy sites"""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        super().__init__(config)
        self.driver = None
        self._init_driver()
    
    def _init_driver(self):
        """Initialize Selenium WebDriver"""
        browser = self.config.get("browser", "chrome").lower()
        headless = self.config.get("headless", True)
        
        if browser == "chrome":
            options = ChromeOptions()
            if headless:
                options.add_argument("--headless")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--disable-gpu")
            self.driver = webdriver.Chrome(options=options)
        elif browser == "firefox":
            options = FirefoxOptions()
            if headless:
                options.add_argument("--headless")
            self.driver = webdriver.Firefox(options=options)
        else:
            raise ValueError(f"Unsupported browser: {browser}")
        
        self.driver.set_page_load_timeout(self.config.get("timeout", 30))
    
    def fetch(self, url: str, **kwargs) -> ScraperResponse:
        """Fetch content using Selenium"""
        wait_for = kwargs.get("wait_for")
        wait_time = kwargs.get("wait_time", 10)
        
        try:
            self.driver.get(url)
            
            if wait_for:
                WebDriverWait(self.driver, wait_time).until(
                    lambda d: d.find_element("css selector", wait_for)
                )
            else:
                time.sleep(2)  # Default wait for JS execution
            
            content = self.driver.page_source
            
            return ScraperResponse(
                url=url,
                content=content,
                status_code=200,
                headers={},
                metadata={
                    "method": "selenium",
                    "browser": self.config.get("browser", "chrome")
                }
            )
        except Exception as e:
            logger.error(f"Selenium fetch failed for {url}: {e}")
            raise
    
    def close(self):
        """Close browser"""
        if self.driver:
            self.driver.quit()


class PlaywrightStrategy(BaseStrategy):
    """Playwright-based scraping (async-ready)"""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        super().__init__(config)
        # Placeholder for Playwright implementation
        logger.warning("PlaywrightStrategy not fully implemented yet")
    
    def fetch(self, url: str, **kwargs) -> ScraperResponse:
        raise NotImplementedError("Playwright strategy not implemented")
    
    def close(self):
        pass
