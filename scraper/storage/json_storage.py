import json
import logging
from pathlib import Path
from typing import Any, Dict, List

logger = logging.getLogger(__name__)


class JSONStorage:
    """Store scraped data in JSON format"""
    
    def __init__(self, filepath: str):
        self.filepath = Path(filepath)
        self.filepath.parent.mkdir(parents=True, exist_ok=True)
    
    def save(self, data: Any, append: bool = False):
        """Save data to JSON file"""
        try:
            if append and self.filepath.exists():
                existing = self.load()
                if isinstance(existing, list) and isinstance(data, list):
                    data = existing + data
                elif isinstance(existing, list):
                    existing.append(data)
                    data = existing
            
            with open(self.filepath, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            logger.info(f"Data saved to {self.filepath}")
        except Exception as e:
            logger.error(f"Error saving to JSON: {e}")
            raise
    
    def load(self) -> Any:
        """Load data from JSON file"""
        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return []
        except Exception as e:
            logger.error(f"Error loading JSON: {e}")
            return []
