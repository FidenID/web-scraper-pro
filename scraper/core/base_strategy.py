from abc import ABC, abstractmethod
from typing import Optional, Dict, Any
from dataclasses import dataclass


@dataclass
class ScraperResponse:
    """Response from scraper"""
    url: str
    content: str
    status_code: int
    headers: Dict[str, str]
    metadata: Dict[str, Any]


class BaseStrategy(ABC):
    """Base class for scraping strategies"""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        self.config = config or {}
        
    @abstractmethod
    def fetch(self, url: str, **kwargs) -> ScraperResponse:
        """Fetch content from URL"""
        pass
    
    @abstractmethod
    def close(self):
        """Cleanup resources"""
        pass
