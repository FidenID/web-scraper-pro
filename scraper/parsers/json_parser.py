import json
import logging
from typing import Dict, Any, List, Optional

logger = logging.getLogger(__name__)


class JSONParser:
    """Parser for JSON APIs"""
    
    def __init__(self, schema: Optional[Dict[str, str]] = None):
        self.schema = schema or {}
    
    def parse(self, content: str) -> Dict[str, Any]:
        """Parse JSON content"""
        try:
            data = json.loads(content)
            
            if self.schema:
                return self._extract_with_schema(data)
            
            return data
        except json.JSONDecodeError as e:
            logger.error(f"JSON decode error: {e}")
            return {"error": str(e)}
    
    def _extract_with_schema(self, data: Any) -> Dict[str, Any]:
        """Extract data using schema (JSONPath-like)"""
        result = {}
        
        for key, path in self.schema.items():
            result[key] = self._get_nested_value(data, path)
        
        return result
    
    def _get_nested_value(self, data: Any, path: str) -> Any:
        """Get value from nested structure using dot notation"""
        keys = path.split(".")
        value = data
        
        for key in keys:
            if isinstance(value, dict):
                value = value.get(key)
            elif isinstance(value, list):
                try:
                    index = int(key)
                    value = value[index]
                except (ValueError, IndexError):
                    return None
            else:
                return None
        
        return value
