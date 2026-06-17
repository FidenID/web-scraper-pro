import time
import threading
import logging
from typing import Optional

logger = logging.getLogger(__name__)


class RateLimiter:
    """Simple rate limiter using token bucket algorithm"""
    
    def __init__(self, delay: float = 1.0, max_concurrent: int = 1):
        self.delay = delay
        self.max_concurrent = max_concurrent
        self.last_request = 0
        self.lock = threading.Lock()
        self.semaphore = threading.Semaphore(max_concurrent)
    
    def __enter__(self):
        """Context manager entry - acquire lock"""
        self.semaphore.acquire()
        
        with self.lock:
            now = time.time()
            elapsed = now - self.last_request
            
            if elapsed < self.delay:
                sleep_time = self.delay - elapsed
                logger.debug(f"Rate limiting: sleeping {sleep_time:.2f}s")
                time.sleep(sleep_time)
            
            self.last_request = time.time()
        
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit - release lock"""
        self.semaphore.release()
