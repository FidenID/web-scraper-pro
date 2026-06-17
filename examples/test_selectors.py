#!/usr/bin/env python3
"""
Utility: Test CSS selectors on a webpage
"""

import sys
from rich.console import Console
from rich.table import Table
from bs4 import BeautifulSoup

from scraper.core.scraper import Scraper
from scraper.parsers.html_parser import HTMLParser

console = Console()


def test_selectors(url: str, selectors: dict):
    """
    Test CSS selectors on a webpage and show results
    
    Args:
        url: URL to test
        selectors: Dictionary of selector name -> CSS selector
    """
    console.print(f"\n[cyan]Testing selectors on:[/cyan] {url}\n")
    
    # Fetch the page
    config = {"strategy": "requests"}
    scraper = Scraper(config)
    
    try:
        result = scraper.scrape(url, parse=False)
        html = result["content"]
        
        # Test each selector
        soup = BeautifulSoup(html, "lxml")
        
        table = Table(title="Selector Test Results")
        table.add_column("Selector Name", style="cyan")
        table.add_column("CSS Selector", style="yellow")
        table.add_column("Matches", style="green")
        table.add_column("Sample Value", style="white")
        
        for name, selector in selectors.items():
            # Handle multiple elements
            is_multiple = selector.endswith("[]")
            clean_selector = selector[:-2] if is_multiple else selector
            
            elements = soup.select(clean_selector)
            count = len(elements)
            
            if count > 0:
                sample = elements[0].get_text(strip=True)[:50]
                if len(sample) == 50:
                    sample += "..."
            else:
                sample = "[red]No matches[/red]"
            
            table.add_row(
                name,
                selector,
                str(count),
                sample
            )
        
        console.print(table)
        
        # Show HTML preview
        console.print("\n[cyan]HTML Preview (first 500 chars):[/cyan]")
        console.print(html[:500] + "..." if len(html) > 500 else html)
        
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
        sys.exit(1)
    
    finally:
        scraper.close()


if __name__ == "__main__":
    # Example usage
    if len(sys.argv) < 2:
        console.print("Usage: python test_selectors.py <url>")
        console.print("\nExample:")
        console.print("  python test_selectors.py https://example.com")
        sys.exit(1)
    
    url = sys.argv[1]
    
    # Example selectors - modify these for your use case
    selectors = {
        "title": "h1",
        "paragraphs[]": "p",
        "links[]": "a",
        "images[]": "img",
        "headings[]": "h1, h2, h3"
    }
    
    test_selectors(url, selectors)
