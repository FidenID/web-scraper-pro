from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, HttpUrl, validator, Field


class ScrapedArticle(BaseModel):
    """Validation model for scraped article"""
    
    url: HttpUrl
    title: str = Field(..., min_length=1, max_length=500)
    author: Optional[str] = None
    published_date: Optional[str] = None
    content: str = Field(..., min_length=10)
    tags: List[str] = []
    scraped_at: datetime = Field(default_factory=datetime.now)
    
    @validator('title')
    def title_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError('Title cannot be empty')
        return v.strip()
    
    @validator('tags')
    def tags_must_be_unique(cls, v):
        return list(set(v))


class ScrapedProduct(BaseModel):
    """Validation model for scraped product"""
    
    url: HttpUrl
    name: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)
    currency: str = Field(default="USD", max_length=3)
    description: Optional[str] = None
    rating: Optional[float] = Field(None, ge=0, le=5)
    reviews_count: int = Field(default=0, ge=0)
    availability: Optional[str] = None
    images: List[str] = []
    scraped_at: datetime = Field(default_factory=datetime.now)
    
    @validator('currency')
    def currency_must_be_uppercase(cls, v):
        return v.upper()


class ScrapedLink(BaseModel):
    """Validation model for scraped link"""
    
    url: HttpUrl
    text: str
    source_url: HttpUrl
    
    @validator('text')
    def text_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError('Link text cannot be empty')
        return v.strip()


def validate_scraped_data(data: dict, model_class: type[BaseModel]) -> Optional[BaseModel]:
    """
    Validate scraped data against a Pydantic model
    
    Args:
        data: Dictionary of scraped data
        model_class: Pydantic model class to validate against
        
    Returns:
        Validated model instance or None if validation fails
    """
    try:
        return model_class(**data)
    except Exception as e:
        print(f"Validation error: {e}")
        return None


# Example usage
if __name__ == "__main__":
    # Valid article
    article_data = {
        "url": "https://example.com/article",
        "title": "Test Article",
        "content": "This is the article content with sufficient length.",
        "tags": ["python", "scraping", "python"]  # Will be deduplicated
    }
    
    article = validate_scraped_data(article_data, ScrapedArticle)
    if article:
        print("✓ Article validated successfully")
        print(f"  Tags: {article.tags}")  # ['python', 'scraping']
    
    # Valid product
    product_data = {
        "url": "https://shop.example.com/product",
        "name": "Sample Product",
        "price": 29.99,
        "currency": "usd",  # Will be converted to uppercase
        "rating": 4.5
    }
    
    product = validate_scraped_data(product_data, ScrapedProduct)
    if product:
        print("✓ Product validated successfully")
        print(f"  Currency: {product.currency}")  # 'USD'
    
    # Invalid data
    invalid_data = {
        "url": "not-a-url",
        "title": "",
        "content": "short"
    }
    
    invalid = validate_scraped_data(invalid_data, ScrapedArticle)
    if not invalid:
        print("✗ Validation failed as expected")
