import pytest
import tempfile
import os
from pathlib import Path
from scraper.storage import JSONStorage, CSVStorage, SQLiteStorage


class TestJSONStorage:
    """Test cases for JSONStorage"""
    
    def test_save_and_load(self):
        """Test saving and loading JSON data"""
        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = os.path.join(tmpdir, "test.json")
            storage = JSONStorage(filepath)
            
            data = [{"name": "Test", "value": 123}]
            storage.save(data)
            
            loaded = storage.load()
            assert len(loaded) == 1
            assert loaded[0]["name"] == "Test"


class TestCSVStorage:
    """Test cases for CSVStorage"""
    
    def test_save_and_load(self):
        """Test saving and loading CSV data"""
        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = os.path.join(tmpdir, "test.csv")
            storage = CSVStorage(filepath)
            
            data = [
                {"name": "Item1", "value": 100},
                {"name": "Item2", "value": 200}
            ]
            storage.save(data)
            
            loaded = storage.load()
            assert len(loaded) == 2
            assert loaded[0]["name"] == "Item1"


class TestSQLiteStorage:
    """Test cases for SQLiteStorage"""
    
    def test_save_and_query(self):
        """Test saving and querying SQLite data"""
        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = os.path.join(tmpdir, "test.db")
            storage = SQLiteStorage(filepath)
            
            data = [
                {
                    "url": "https://example.com",
                    "content": "Test content",
                    "data": {"title": "Test"},
                    "status": 200
                }
            ]
            storage.save(data)
            
            results = storage.query()
            assert len(results) == 1
            assert results[0]["url"] == "https://example.com"
            
            storage.close()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
