import pytest
from scraper.parsers.html_parser import HTMLParser
from scraper.parsers.json_parser import JSONParser


class TestHTMLParser:
    """Test cases for HTMLParser"""
    
    def test_parse_simple_html(self):
        """Test parsing simple HTML"""
        html = """
        <html>
            <h1>Title</h1>
            <p>Paragraph 1</p>
            <p>Paragraph 2</p>
        </html>
        """
        
        selectors = {
            "title": "h1",
            "paragraphs[]": "p"
        }
        
        parser = HTMLParser(selectors)
        result = parser.parse(html)
        
        assert result["title"] == "Title"
        assert len(result["paragraphs"]) == 2
        assert result["paragraphs"][0] == "Paragraph 1"
    
    def test_extract_links(self):
        """Test link extraction"""
        html = """
        <html>
            <a href="/page1">Link 1</a>
            <a href="/page2">Link 2</a>
        </html>
        """
        
        parser = HTMLParser()
        links = parser.extract_links(html, base_url="https://example.com")
        
        assert len(links) == 2
        assert "https://example.com/page1" in links
    
    def test_extract_images(self):
        """Test image extraction"""
        html = """
        <html>
            <img src="/image1.jpg" alt="Image 1">
            <img src="/image2.jpg" alt="Image 2">
        </html>
        """
        
        parser = HTMLParser()
        images = parser.extract_images(html, base_url="https://example.com")
        
        assert len(images) == 2
        assert images[0]["alt"] == "Image 1"


class TestJSONParser:
    """Test cases for JSONParser"""
    
    def test_parse_simple_json(self):
        """Test parsing simple JSON"""
        json_str = '{"name": "John", "age": 30}'
        
        parser = JSONParser()
        result = parser.parse(json_str)
        
        assert result["name"] == "John"
        assert result["age"] == 30
    
    def test_parse_with_schema(self):
        """Test parsing with schema"""
        json_str = '{"user": {"name": "John", "profile": {"age": 30}}}'
        
        schema = {
            "username": "user.name",
            "user_age": "user.profile.age"
        }
        
        parser = JSONParser(schema)
        result = parser.parse(json_str)
        
        assert result["username"] == "John"
        assert result["user_age"] == 30


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
