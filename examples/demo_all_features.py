#!/usr/bin/env python3
"""
Demo: Comprehensive showcase of all Web Scraper Pro features
"""

import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from scraper.core.scraper import Scraper
from scraper.core.async_scraper import AsyncScraper
from scraper.parsers.html_parser import HTMLParser
from scraper.parsers.json_parser import JSONParser
from scraper.storage import JSONStorage, CSVStorage, SQLiteStorage
from scraper.utils.logger import setup_logger
from scraper.utils.stats import StatsTracker
from scraper.utils.config_loader import ConfigLoader

console = Console()


def demo_basic_scraping():
    """Demo 1: Basic scraping with Requests"""
    console.print(Panel.fit("Demo 1: Basic Scraping", style="bold cyan"))
    
    config = {
        "strategy": "requests",
        "delay": 1,
        "selectors": {
            "title": "h1",
            "headings[]": "h1, h2, h3",
            "paragraphs[]": "p"
        }
    }
    
    scraper = Scraper(config)
    result = scraper.scrape("https://example.com", parse=True)
    
    console.print(f"[green]✓[/green] URL: {result['url']}")
    console.print(f"[green]✓[/green] Status: {result['status']}")
    console.print(f"[green]✓[/green] Data extracted: {len(result.get('data', {}))  } fields")
    
    scraper.close()
    console.print()


def demo_multiple_urls():
    """Demo 2: Scraping multiple URLs"""
    console.print(Panel.fit("Demo 2: Multiple URLs Scraping", style="bold cyan"))
    
    urls = [
        "https://example.com",
        "https://example.org",
        "https://example.net"
    ]
    
    config = {"strategy": "requests", "delay": 0.5}
    scraper = Scraper(config)
    
    with StatsTracker() as stats:
        for url in urls:
            try:
                result = scraper.scrape(url, parse=False)
                stats.record_success(url, len(result.get('content', '')))
                console.print(f"[green]✓[/green] Scraped: {url}")
            except Exception as e:
                stats.record_failure(url, str(e))
                console.print(f"[red]✗[/red] Failed: {url}")
    
    scraper.close()
    console.print()


def demo_html_parsing():
    """Demo 3: Advanced HTML parsing"""
    console.print(Panel.fit("Demo 3: HTML Parsing Features", style="bold cyan"))
    
    html = """
    <html>
        <head><title>Test Page</title></head>
        <body>
            <h1>Main Title</h1>
            <p>Paragraph 1</p>
            <p>Paragraph 2</p>
            <a href="/page1">Link 1</a>
            <a href="/page2">Link 2</a>
            <img src="/image1.jpg" alt="Image 1">
            <table>
                <tr><th>Name</th><th>Value</th></tr>
                <tr><td>Item 1</td><td>100</td></tr>
                <tr><td>Item 2</td><td>200</td></tr>
            </table>
        </body>
    </html>
    """
    
    parser = HTMLParser({
        "title": "h1",
        "paragraphs[]": "p",
        "links[]": "a"
    })
    
    # Parse with selectors
    data = parser.parse(html)
    console.print(f"[green]✓[/green] Title: {data.get('title')}")
    console.print(f"[green]✓[/green] Paragraphs: {len(data.get('paragraphs', []))}")
    console.print(f"[green]✓[/green] Links: {len(data.get('links', []))}")
    
    # Extract all links
    links = parser.extract_links(html, base_url="https://example.com")
    console.print(f"[green]✓[/green] Extracted links: {links}")
    
    # Extract tables
    tables = parser.extract_tables(html)
    console.print(f"[green]✓[/green] Tables found: {len(tables)}")
    
    console.print()


def demo_json_parsing():
    """Demo 4: JSON API parsing"""
    console.print(Panel.fit("Demo 4: JSON API Parsing", style="bold cyan"))
    
    json_data = '''
    {
        "status": "success",
        "data": {
            "user": {
                "name": "John Doe",
                "email": "john@example.com",
                "profile": {
                    "age": 30,
                    "location": "NYC"
                }
            },
            "posts": [
                {"title": "Post 1", "views": 100},
                {"title": "Post 2", "views": 200}
            ]
        }
    }
    '''
    
    # Parse with schema
    schema = {
        "username": "data.user.name",
        "email": "data.user.email",
        "age": "data.user.profile.age",
        "location": "data.user.profile.location"
    }
    
    parser = JSONParser(schema)
    result = parser.parse(json_data)
    
    console.print("[green]✓[/green] Parsed JSON with schema:")
    for key, value in result.items():
        console.print(f"  {key}: {value}")
    
    console.print()


def demo_storage_backends():
    """Demo 5: Different storage backends"""
    console.print(Panel.fit("Demo 5: Storage Backends", style="bold cyan"))
    
    sample_data = [
        {"url": "https://example.com", "title": "Example", "score": 100},
        {"url": "https://test.com", "title": "Test", "score": 200}
    ]
    
    # JSON Storage
    json_storage = JSONStorage("output/demo_output.json")
    json_storage.save(sample_data)
    console.print("[green]✓[/green] Saved to JSON: output/demo_output.json")
    
    # CSV Storage
    csv_storage = CSVStorage("output/demo_output.csv")
    csv_storage.save(sample_data)
    console.print("[green]✓[/green] Saved to CSV: output/demo_output.csv")
    
    # SQLite Storage
    db_storage = SQLiteStorage("output/demo_output.db")
    db_records = [
        {
            "url": item["url"],
            "content": str(item),
            "data": item,
            "status": 200
        }
        for item in sample_data
    ]
    db_storage.save(db_records)
    console.print("[green]✓[/green] Saved to SQLite: output/demo_output.db")
    
    # Query from database
    results = db_storage.query(limit=10)
    console.print(f"[green]✓[/green] Queried {len(results)} records from database")
    
    db_storage.close()
    console.print()


def demo_async_scraping():
    """Demo 6: Async high-performance scraping"""
    console.print(Panel.fit("Demo 6: Async Scraping (High Performance)", style="bold cyan"))
    
    urls = [
        "https://example.com",
        "https://example.org",
        "https://example.net",
    ]
    
    config = {
        "max_concurrent": 3,
        "delay": 0.2,
        "selectors": {
            "title": "h1"
        }
    }
    
    scraper = AsyncScraper(config)
    
    console.print(f"Scraping {len(urls)} URLs concurrently...")
    results = scraper.scrape(urls, parse=True)
    
    successful = [r for r in results if "error" not in r]
    console.print(f"[green]✓[/green] Successfully scraped: {len(successful)}/{len(urls)}")
    
    console.print()


def demo_config_based():
    """Demo 7: Configuration-based scraping"""
    console.print(Panel.fit("Demo 7: Config-Based Scraping", style="bold cyan"))
    
    # Create a temporary config
    sample_config = {
        "name": "Demo Scraper",
        "urls": ["https://example.com"],
        "strategy": "requests",
        "selectors": {
            "title": "h1",
            "content": "p"
        },
        "storage": {
            "type": "json",
            "path": "output/demo_config_output.json"
        },
        "settings": {
            "delay": 1,
            "max_retries": 3
        }
    }
    
    # Save config
    ConfigLoader.save(sample_config, "output/demo_config.yaml")
    console.print("[green]✓[/green] Created config: output/demo_config.yaml")
    
    # Load and validate
    loaded_config = ConfigLoader.load("output/demo_config.yaml")
    is_valid = ConfigLoader.validate(loaded_config)
    console.print(f"[green]✓[/green] Config validation: {'passed' if is_valid else 'failed'}")
    
    console.print()


def print_feature_summary():
    """Print feature summary table"""
    console.print(Panel.fit("Web Scraper Pro - Feature Summary", style="bold green"))
    
    table = Table(title="✨ Features Demonstrated")
    table.add_column("Feature", style="cyan", width=30)
    table.add_column("Status", style="green")
    table.add_column("Description", style="white", width=40)
    
    features = [
        ("Basic Scraping", "✓", "Requests-based scraping"),
        ("Multiple URLs", "✓", "Batch scraping with stats"),
        ("HTML Parsing", "✓", "CSS selectors, links, tables"),
        ("JSON Parsing", "✓", "API scraping with schema"),
        ("Storage Backends", "✓", "JSON, CSV, SQLite"),
        ("Async Scraping", "✓", "High-performance concurrent"),
        ("Config Management", "✓", "YAML-based configuration"),
        ("Rate Limiting", "✓", "Smart delay management"),
        ("Error Handling", "✓", "Retry logic, logging"),
        ("Statistics", "✓", "Performance tracking"),
    ]
    
    for feature, status, desc in features:
        table.add_row(feature, status, desc)
    
    console.print(table)
    console.print()


def main():
    """Run all demos"""
    setup_logger(level="ERROR")  # Suppress logs for demo
    
    console.print("\n")
    console.print(Panel.fit(
        "[bold cyan]Web Scraper Pro[/bold cyan]\n"
        "Comprehensive Feature Demonstration",
        style="bold white on blue"
    ))
    console.print("\n")
    
    try:
        # Run all demos
        demo_basic_scraping()
        demo_multiple_urls()
        demo_html_parsing()
        demo_json_parsing()
        demo_storage_backends()
        demo_async_scraping()
        demo_config_based()
        
        # Show summary
        print_feature_summary()
        
        console.print(Panel.fit(
            "[bold green]✓ All demos completed successfully![/bold green]\n\n"
            "Check output/ directory for generated files:\n"
            "  • demo_output.json\n"
            "  • demo_output.csv\n"
            "  • demo_output.db\n"
            "  • demo_config.yaml\n",
            style="green"
        ))
        
    except KeyboardInterrupt:
        console.print("\n[yellow]Demo interrupted by user[/yellow]")
        sys.exit(0)
    except Exception as e:
        console.print(f"\n[red]Error during demo: {e}[/red]")
        sys.exit(1)


if __name__ == "__main__":
    main()
