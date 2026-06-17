import logging
import json
from pathlib import Path
from typing import List, Dict, Any, Optional
from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

logger = logging.getLogger(__name__)

Base = declarative_base()


class ScrapedData(Base):
    """SQLAlchemy model for scraped data"""
    __tablename__ = "scraped_data"
    
    id = Column(Integer, primary_key=True)
    url = Column(String(500), nullable=False)
    content = Column(Text)
    data = Column(Text)  # JSON string
    status = Column(Integer)
    scraped_at = Column(DateTime, default=datetime.utcnow)
    meta_data = Column(Text)  # JSON string - renamed from metadata


class SQLiteStorage:
    """Store scraped data in SQLite database"""
    
    def __init__(self, filepath: str = "scraper.db"):
        self.filepath = Path(filepath)
        self.filepath.parent.mkdir(parents=True, exist_ok=True)
        
        self.engine = create_engine(f"sqlite:///{self.filepath}")
        Base.metadata.create_all(self.engine)
        
        Session = sessionmaker(bind=self.engine)
        self.session = Session()
    
    def save(self, data: List[Dict[str, Any]]):
        """Save scraped data to database"""
        try:
            for item in data:
                record = ScrapedData(
                    url=item.get("url", ""),
                    content=item.get("content", ""),
                    data=json.dumps(item.get("data", {})),
                    status=item.get("status", 200),
                    meta_data=json.dumps(item.get("metadata", {}))
                )
                self.session.add(record)
            
            self.session.commit()
            logger.info(f"Saved {len(data)} records to database")
        except Exception as e:
            self.session.rollback()
            logger.error(f"Error saving to database: {e}")
            raise
    
    def query(self, url: Optional[str] = None, limit: int = 100) -> List[Dict[str, Any]]:
        """Query scraped data"""
        try:
            query = self.session.query(ScrapedData)
            
            if url:
                query = query.filter(ScrapedData.url.like(f"%{url}%"))
            
            records = query.limit(limit).all()
            
            return [
                {
                    "id": r.id,
                    "url": r.url,
                    "data": json.loads(r.data) if r.data else {},
                    "status": r.status,
                    "scraped_at": r.scraped_at.isoformat(),
                    "metadata": json.loads(r.meta_data) if r.meta_data else {}
                }
                for r in records
            ]
        except Exception as e:
            logger.error(f"Error querying database: {e}")
            return []
    
    def close(self):
        """Close database connection"""
        self.session.close()
