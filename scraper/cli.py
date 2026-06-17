#!/usr/bin/env python3
import os
import sys
from pathlib import Path
from typing import Optional

import click
from rich.console import Console
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn
from dotenv import load_dotenv

from scraper.core.scraper import Scraper
from scraper.storage import JSONStorage, CSVStorage, SQLiteStorage
from scraper.utils.config_loader import ConfigLoader
from scraper.utils.logger import setup_logger

# Load environment variables
load_dotenv()

console = Console()
logger = setup_logger(
    level=os.getenv("LOG_LEVEL", "INFO"),
    log_file=os.getenv("LOG_FILE", "logs/scraper.log")
)


@click.group()
@click.version_option(version="1.0.0")
def main():
    """
    Web Scraper Pro - Professional web scraping framework
    
    Examples:
      scraper scrape https://example.com -o output.json
      scraper batch urls.txt --strategy selenium
      scraper config create my-scraper.yaml
    """
    pass


@main.command()
@click.argument("url")
@click.option("-o", "--output", help="Output file path")
@click.option("-f", "--format", type=click.Choice(["json", "csv", "sqlite"]), default="json", help="Output format")
@click.option("-s", "--strategy", type=click.Choice(["requests", "selenium"]), default="requests", help="Scraping strategy")
@click.option("-c", "--config", help="Config YAML file")
@click.option("--no-parse", is_flag=True, help="Don't parse HTML, just save raw content")
def scrape(url: str, output: Optional[str], format: str, strategy: str, config: Optional[str], no_parse: bool):
    """Scrape a single URL"""
    try:
        # Load config if provided
        scraper_config = {}
        if config:
            scraper_config = ConfigLoader.load(config)
        else:
            scraper_config = {"strategy": strategy}
        
        # Initialize scraper
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console
        ) as progress:
            task = progress.add_task(f"Scraping {url}...", total=None)
            
            scraper = Scraper(scraper_config)
            result = scraper.scrape(url, parse=not no_parse)
            scraper.close()
            
            progress.update(task, completed=True)
        
        # Display results
        console.print(f"[green]✓[/green] Successfully scraped {url}")
        console.print(f"Status: {result.get('status', 'N/A')}")
        
        if result.get("data"):
            table = Table(title="Extracted Data")
            table.add_column("Field", style="cyan")
            table.add_column("Value", style="green")
            
            for key, value in result["data"].items():
                table.add_row(key, str(value)[:100])
            
            console.print(table)
        
        # Save to file
        if output:
            save_results([result], output, format)
        
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
        logger.exception("Scraping failed")
        sys.exit(1)


@main.command()
@click.argument("urls_file", type=click.Path(exists=True))
@click.option("-o", "--output", required=True, help="Output file path")
@click.option("-f", "--format", type=click.Choice(["json", "csv", "sqlite"]), default="json", help="Output format")
@click.option("-c", "--config", help="Config YAML file")
def batch(urls_file: str, output: str, format: str, config: Optional[str]):
    """Scrape multiple URLs from a file"""
    try:
        # Load URLs
        with open(urls_file, "r") as f:
            urls = [line.strip() for line in f if line.strip()]
        
        console.print(f"Loaded {len(urls)} URLs from {urls_file}")
        
        # Load config
        scraper_config = {}
        if config:
            scraper_config = ConfigLoader.load(config)
        
        # Scrape
        scraper = Scraper(scraper_config)
        
        with Progress(console=console) as progress:
            task = progress.add_task("[cyan]Scraping URLs...", total=len(urls))
            
            results = []
            for url in urls:
                try:
                    result = scraper.scrape(url)
                    results.append(result)
                    progress.update(task, advance=1)
                except Exception as e:
                    logger.error(f"Failed to scrape {url}: {e}")
                    progress.update(task, advance=1)
        
        scraper.close()
        
        # Save results
        save_results(results, output, format)
        console.print(f"[green]✓[/green] Scraped {len(results)} URLs and saved to {output}")
        
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
        logger.exception("Batch scraping failed")
        sys.exit(1)


@main.command()
@click.argument("config_file")
def run(config_file: str):
    """Run scraper with a configuration file"""
    try:
        # Load and validate config
        config = ConfigLoader.load(config_file)
        
        if not ConfigLoader.validate(config):
            console.print("[red]Invalid configuration[/red]")
            sys.exit(1)
        
        console.print(f"[cyan]Running scraper:[/cyan] {config.get('name', 'Unnamed')}")
        
        # Initialize scraper
        scraper = Scraper(config)
        
        # Scrape URLs
        urls = config["urls"]
        with Progress(console=console) as progress:
            task = progress.add_task("[cyan]Scraping...", total=len(urls))
            
            results = []
            for url in urls:
                result = scraper.scrape(url)
                results.append(result)
                progress.update(task, advance=1)
        
        scraper.close()
        
        # Save results
        storage_config = config.get("storage", {})
        output_path = storage_config.get("path", "output.json")
        output_format = storage_config.get("type", "json")
        
        save_results(results, output_path, output_format)
        console.print(f"[green]✓[/green] Completed! Results saved to {output_path}")
        
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
        logger.exception("Run failed")
        sys.exit(1)


@main.group()
def config():
    """Configuration management commands"""
    pass


@config.command("create")
@click.argument("filename")
def config_create(filename: str):
    """Create a sample configuration file"""
    sample_config = {
        "name": "Example Scraper",
        "urls": ["https://example.com"],
        "strategy": "requests",
        "parser": "generic",
        "selectors": {
            "title": "h1",
            "content": "p",
            "links[]": "a"
        },
        "storage": {
            "type": "json",
            "path": "output.json"
        },
        "settings": {
            "delay": 2,
            "max_retries": 3,
            "timeout": 30,
            "respect_robots": True
        }
    }
    
    try:
        ConfigLoader.save(sample_config, filename)
        console.print(f"[green]✓[/green] Created config file: {filename}")
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
        sys.exit(1)


def save_results(results, output_path: str, format: str):
    """Save scraping results to file"""
    try:
        if format == "json":
            storage = JSONStorage(output_path)
            storage.save(results)
        elif format == "csv":
            storage = CSVStorage(output_path)
            storage.save(results)
        elif format == "sqlite":
            storage = SQLiteStorage(output_path)
            storage.save(results)
            storage.close()
    except Exception as e:
        logger.error(f"Failed to save results: {e}")
        raise


if __name__ == "__main__":
    main()
