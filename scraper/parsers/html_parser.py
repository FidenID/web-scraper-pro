import logging
from typing import Dict, Any, List, Optional
from urllib.parse import urljoin

from bs4 import BeautifulSoup
# from selectolax.parser import HTMLParser as FastHTMLParser  # Optional

logger = logging.getLogger(__name__)


class HTMLParser:
    """HTML parser with CSS selector support"""
    
    def __init__(self, selectors: Optional[Dict[str, str]] = None):
        self.selectors = selectors or {}
        self.use_fast_parser = True  # Use selectolax for speed
    
    def parse(self, html: str, base_url: Optional[str] = None) -> Dict[str, Any]:
        """
        Parse HTML content using configured selectors
        
        Args:
            html: HTML content
            base_url: Base URL for resolving relative links
            
        Returns:
            Dictionary with extracted data
        """
        if not self.selectors:
            return {"raw_html": html}
        
        soup = BeautifulSoup(html, "lxml")
        data = {}
        
        for key, selector in self.selectors.items():
            try:
                if key.endswith("[]"):  # Multiple elements
                    clean_key = key[:-2]  # Remove [] from key
                    elements = soup.select(selector)
                    data[clean_key] = [self._extract_value(el, base_url) for el in elements]
                else:  # Single element
                    element = soup.select_one(selector)
                    data[key] = self._extract_value(element, base_url) if element else None
            except Exception as e:
                logger.error(f"Error parsing selector '{selector}': {e}")
                data[key] = None
        
        return data
    
    def _extract_value(self, element, base_url: Optional[str] = None) -> Any:
        """Extract value from element"""
        if not element:
            return None
        
        # Check for specific attributes
        if element.name == "a" and element.get("href"):
            href = element.get("href")
            if base_url:
                href = urljoin(base_url, href)
            return {
                "text": element.get_text(strip=True),
                "href": href
            }
        elif element.name == "img" and element.get("src"):
            src = element.get("src")
            if base_url:
                src = urljoin(base_url, src)
            return {
                "alt": element.get("alt", ""),
                "src": src
            }
        else:
            return element.get_text(strip=True)
    
    def extract_links(self, html: str, base_url: Optional[str] = None) -> List[str]:
        """Extract all links from HTML"""
        soup = BeautifulSoup(html, "lxml")
        links = []
        
        for a in soup.find_all("a", href=True):
            href = a["href"]
            if base_url:
                href = urljoin(base_url, href)
            links.append(href)
        
        return links
    
    def extract_images(self, html: str, base_url: Optional[str] = None) -> List[Dict[str, str]]:
        """Extract all images from HTML"""
        soup = BeautifulSoup(html, "lxml")
        images = []
        
        for img in soup.find_all("img", src=True):
            src = img["src"]
            if base_url:
                src = urljoin(base_url, src)
            images.append({
                "src": src,
                "alt": img.get("alt", "")
            })
        
        return images
    
    def extract_tables(self, html: str) -> List[List[Dict[str, str]]]:
        """Extract tables from HTML"""
        soup = BeautifulSoup(html, "lxml")
        tables_data = []
        
        for table in soup.find_all("table"):
            rows = []
            headers = [th.get_text(strip=True) for th in table.find_all("th")]
            
            for tr in table.find_all("tr"):
                cells = [td.get_text(strip=True) for td in tr.find_all("td")]
                if cells:
                    if headers:
                        rows.append(dict(zip(headers, cells)))
                    else:
                        rows.append({"col_" + str(i): cell for i, cell in enumerate(cells)})
            
            if rows:
                tables_data.append(rows)
        
        return tables_data
