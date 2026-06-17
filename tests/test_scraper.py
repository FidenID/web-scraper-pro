import pytest
from unittest.mock import Mock, patch
from scraper.core.scraper import Scraper
from scraper.core.base_strategy import ScraperResponse


class TestScraper:
    """Test cases for Scraper class"""
    
    def test_scraper_initialization(self):
        """Test scraper initialization with config"""
        config = {"strategy": "requests", "delay": 2}
        scraper = Scraper(config)
        
        assert scraper.strategy_name == "requests"
        assert scraper.config["delay"] == 2
        
        scraper.close()
    
    def test_scraper_default_strategy(self):
        """Test default strategy is requests"""
        scraper = Scraper()
        assert scraper.strategy_name == "requests"
        scraper.close()
    
    @patch("scraper.core.scraper.RequestsStrategy")
    def test_scrape_single_url(self, mock_strategy):
        """Test scraping a single URL"""
        # Mock response
        mock_response = ScraperResponse(
            url="https://example.com",
            content="<html><h1>Test</h1></html>",
            status_code=200,
            headers={},
            metadata={}
        )
        
        mock_strategy_instance = Mock()
        mock_strategy_instance.fetch.return_value = mock_response
        mock_strategy.return_value = mock_strategy_instance
        
        config = {"strategy": "requests", "selectors": {"title": "h1"}}
        scraper = Scraper(config)
        
        result = scraper.scrape("https://example.com", parse=True)
        
        assert result["url"] == "https://example.com"
        assert result["status"] == 200
        assert "data" in result
        
        scraper.close()
    
    def test_robots_txt_blocking(self):
        """Test robots.txt blocking"""
        config = {"respect_robots": True}
        scraper = Scraper(config)
        
        # This would require mocking robots.txt parser
        # For now, just test that the method exists
        assert hasattr(scraper, "_can_fetch")
        
        scraper.close()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
