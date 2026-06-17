import time
from typing import Dict, Any, List
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class ScraperStats:
    """Statistics tracking for scraper"""
    
    start_time: float = field(default_factory=time.time)
    total_requests: int = 0
    successful_requests: int = 0
    failed_requests: int = 0
    total_bytes: int = 0
    urls_scraped: List[str] = field(default_factory=list)
    errors: List[Dict[str, Any]] = field(default_factory=list)
    
    def record_success(self, url: str, size: int):
        """Record a successful request"""
        self.total_requests += 1
        self.successful_requests += 1
        self.total_bytes += size
        self.urls_scraped.append(url)
    
    def record_failure(self, url: str, error: str):
        """Record a failed request"""
        self.total_requests += 1
        self.failed_requests += 1
        self.errors.append({
            "url": url,
            "error": error,
            "timestamp": datetime.now().isoformat()
        })
    
    @property
    def success_rate(self) -> float:
        """Calculate success rate"""
        if self.total_requests == 0:
            return 0.0
        return (self.successful_requests / self.total_requests) * 100
    
    @property
    def elapsed_time(self) -> float:
        """Calculate elapsed time in seconds"""
        return time.time() - self.start_time
    
    @property
    def requests_per_second(self) -> float:
        """Calculate requests per second"""
        elapsed = self.elapsed_time
        if elapsed == 0:
            return 0.0
        return self.total_requests / elapsed
    
    def get_summary(self) -> Dict[str, Any]:
        """Get statistics summary"""
        return {
            "total_requests": self.total_requests,
            "successful": self.successful_requests,
            "failed": self.failed_requests,
            "success_rate": f"{self.success_rate:.2f}%",
            "total_bytes": self.total_bytes,
            "total_mb": f"{self.total_bytes / 1024 / 1024:.2f} MB",
            "elapsed_time": f"{self.elapsed_time:.2f}s",
            "requests_per_second": f"{self.requests_per_second:.2f}",
            "urls_scraped": len(self.urls_scraped),
            "errors": len(self.errors)
        }
    
    def print_summary(self):
        """Print formatted summary"""
        summary = self.get_summary()
        
        print("\n" + "="*50)
        print("SCRAPER STATISTICS")
        print("="*50)
        print(f"Total Requests:     {summary['total_requests']}")
        print(f"Successful:         {summary['successful']}")
        print(f"Failed:             {summary['failed']}")
        print(f"Success Rate:       {summary['success_rate']}")
        print(f"Total Data:         {summary['total_mb']}")
        print(f"Elapsed Time:       {summary['elapsed_time']}")
        print(f"Requests/Second:    {summary['requests_per_second']}")
        print("="*50)
        
        if self.errors:
            print("\nERRORS:")
            for err in self.errors[:5]:  # Show first 5 errors
                print(f"  - {err['url']}: {err['error']}")
            if len(self.errors) > 5:
                print(f"  ... and {len(self.errors) - 5} more")


class StatsTracker:
    """Context manager for tracking scraper statistics"""
    
    def __init__(self):
        self.stats = ScraperStats()
    
    def __enter__(self):
        return self.stats
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.stats.print_summary()
