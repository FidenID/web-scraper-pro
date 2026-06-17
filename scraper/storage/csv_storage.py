import csv
import logging
from pathlib import Path
from typing import List, Dict, Any

logger = logging.getLogger(__name__)


class CSVStorage:
    """Store scraped data in CSV format"""
    
    def __init__(self, filepath: str):
        self.filepath = Path(filepath)
        self.filepath.parent.mkdir(parents=True, exist_ok=True)
    
    def save(self, data: List[Dict[str, Any]], append: bool = False):
        """Save data to CSV file"""
        if not data:
            logger.warning("No data to save")
            return
        
        try:
            mode = "a" if append and self.filepath.exists() else "w"
            write_header = not (append and self.filepath.exists())
            
            # Flatten nested dicts
            flattened_data = [self._flatten_dict(row) for row in data]
            
            fieldnames = set()
            for row in flattened_data:
                fieldnames.update(row.keys())
            fieldnames = sorted(fieldnames)
            
            with open(self.filepath, mode, newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                
                if write_header:
                    writer.writeheader()
                
                writer.writerows(flattened_data)
            
            logger.info(f"Data saved to {self.filepath}")
        except Exception as e:
            logger.error(f"Error saving to CSV: {e}")
            raise
    
    def _flatten_dict(self, d: Dict[str, Any], parent_key: str = "", sep: str = "_") -> Dict[str, Any]:
        """Flatten nested dictionary"""
        items = []
        for k, v in d.items():
            new_key = f"{parent_key}{sep}{k}" if parent_key else k
            if isinstance(v, dict):
                items.extend(self._flatten_dict(v, new_key, sep=sep).items())
            elif isinstance(v, list):
                items.append((new_key, ", ".join(str(x) for x in v)))
            else:
                items.append((new_key, v))
        return dict(items)
    
    def load(self) -> List[Dict[str, Any]]:
        """Load data from CSV file"""
        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                return list(reader)
        except FileNotFoundError:
            return []
        except Exception as e:
            logger.error(f"Error loading CSV: {e}")
            return []
