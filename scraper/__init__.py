"""
Web Scraper Pro - A professional web scraping framework
"""

__version__ = "1.0.0"
__author__ = "Your Name"

from scraper.core.scraper import Scraper
from scraper.core.strategies import RequestsStrategy, SeleniumStrategy

__all__ = ["Scraper", "RequestsStrategy", "SeleniumStrategy"]
