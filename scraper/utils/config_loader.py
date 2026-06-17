import yaml
import logging
from pathlib import Path
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)


class ConfigLoader:
    """Load and validate scraping configuration from YAML files"""
    
    @staticmethod
    def load(filepath: str) -> Dict[str, Any]:
        """Load configuration from YAML file"""
        try:
            path = Path(filepath)
            if not path.exists():
                raise FileNotFoundError(f"Config file not found: {filepath}")
            
            with open(path, "r", encoding="utf-8") as f:
                config = yaml.safe_load(f)
            
            logger.info(f"Loaded config from {filepath}")
            return config
        except Exception as e:
            logger.error(f"Error loading config: {e}")
            raise
    
    @staticmethod
    def validate(config: Dict[str, Any]) -> bool:
        """Validate configuration structure"""
        required_fields = ["urls", "strategy"]
        
        for field in required_fields:
            if field not in config:
                logger.error(f"Missing required field: {field}")
                return False
        
        if not isinstance(config["urls"], list):
            logger.error("'urls' must be a list")
            return False
        
        valid_strategies = ["requests", "selenium", "playwright"]
        if config["strategy"] not in valid_strategies:
            logger.error(f"Invalid strategy: {config['strategy']}")
            return False
        
        return True
    
    @staticmethod
    def save(config: Dict[str, Any], filepath: str):
        """Save configuration to YAML file"""
        try:
            path = Path(filepath)
            path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(path, "w", encoding="utf-8") as f:
                yaml.dump(config, f, default_flow_style=False)
            
            logger.info(f"Config saved to {filepath}")
        except Exception as e:
            logger.error(f"Error saving config: {e}")
            raise
