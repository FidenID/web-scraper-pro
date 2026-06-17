# 🚀 Getting Started - Web Scraper Pro

## Instalasi Cepat (5 Menit)

### Opsi 1: Automatic Installation (Recommended)

```bash
cd /mnt/hdd/Documents/web-scraper
./install.sh
```

Script ini akan:
- ✅ Membuat virtual environment
- ✅ Install semua dependencies
- ✅ Setup configuration files
- ✅ Test installation

### Opsi 2: Manual Installation

```bash
# 1. Navigate ke project
cd /mnt/hdd/Documents/web-scraper

# 2. Buat virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Install package
pip install -e .

# 5. Setup environment
cp .env.example .env
```

## Verifikasi Installation

```bash
# Test import
python -c "from scraper import Scraper; print('✓ Installation OK')"

# Test CLI
scraper --version

# Run demo
python examples/demo_all_features.py
```

## Quick Examples

### 1. Scrape URL Sederhana (CLI)

```bash
scraper scrape https://example.com -o output.json
```

### 2. Scrape Banyak URL (CLI)

```bash
# Buat file URLs
cat > urls.txt << EOF
https://example.com/page1
https://example.com/page2
https://example.com/page3
EOF

# Scrape semua
scraper batch urls.txt -o results.json
```

### 3. Python Script Sederhana

```python
from scraper import Scraper

# Setup
scraper = Scraper({
    "strategy": "requests",
    "selectors": {
        "title": "h1",
        "content": "p"
    }
})

# Scrape
result = scraper.scrape("https://example.com")
print(result["data"])

# Cleanup
scraper.close()
```

### 4. Menggunakan Configuration File

```bash
# Buat config
scraper config create my-scraper.yaml

# Edit sesuai kebutuhan
nano my-scraper.yaml

# Run
scraper run my-scraper.yaml
```

## Contoh Configuration (YAML)

```yaml
name: "My Scraper"

urls:
  - https://example.com/page1
  - https://example.com/page2

strategy: requests  # atau 'selenium' untuk JavaScript sites

selectors:
  title: "h1.main-title"
  author: "span.author"
  content: "div.content"
  tags[]: "a.tag"  # [] untuk multiple elements

storage:
  type: json  # atau 'csv', 'sqlite'
  path: output/data.json

settings:
  delay: 2          # Delay antar request (detik)
  max_retries: 3    # Max retry on error
  timeout: 30       # Request timeout (detik)
  respect_robots: true
```

## Fitur-Fitur Utama

### ✅ Multiple Scraping Strategies
```python
# Fast - untuk konten statis
config = {"strategy": "requests"}

# Powerful - untuk JavaScript sites
config = {"strategy": "selenium"}

# High-performance - async concurrent
from scraper.core.async_scraper import AsyncScraper
scraper = AsyncScraper(config)
```

### ✅ Smart Parsing
```python
from scraper.parsers.html_parser import HTMLParser

parser = HTMLParser()

# Extract links
links = parser.extract_links(html, base_url="https://example.com")

# Extract images
images = parser.extract_images(html)

# Extract tables
tables = parser.extract_tables(html)
```

### ✅ Multiple Storage Formats
```python
from scraper.storage import JSONStorage, CSVStorage, SQLiteStorage

# JSON
JSONStorage("output.json").save(data)

# CSV
CSVStorage("output.csv").save(data)

# SQLite Database
db = SQLiteStorage("output.db")
db.save(data)
db.close()
```

### ✅ Error Handling & Stats
```python
from scraper.utils.stats import StatsTracker

with StatsTracker() as stats:
    for url in urls:
        try:
            result = scraper.scrape(url)
            stats.record_success(url, len(result['content']))
        except Exception as e:
            stats.record_failure(url, str(e))

# Auto-print statistics at the end
```

## Examples Directory

Project ini sudah include 5 contoh lengkap:

1. **basic_scraping.py** - Penggunaan dasar
2. **advanced_scraping.py** - Fitur advanced (Selenium, custom parsing)
3. **news_scraping.py** - Real-world example scraping news
4. **test_selectors.py** - Test CSS selectors
5. **demo_all_features.py** - Demo semua fitur

Jalankan contoh:
```bash
python examples/basic_scraping.py
python examples/demo_all_features.py
```

## Common Use Cases

### Use Case 1: Scraping E-commerce Products

```python
config = {
    "strategy": "selenium",  # Untuk JavaScript-rendered prices
    "selectors": {
        "product_name": "h1.product-title",
        "price": "span.price",
        "images[]": "img.product-image",
        "description": "div.description"
    }
}

scraper = Scraper(config)
products = []

for url in product_urls:
    result = scraper.scrape(url)
    products.append(result["data"])

# Save to CSV
CSVStorage("products.csv").save(products)
```

### Use Case 2: Scraping News Articles

```python
config = {
    "strategy": "requests",
    "selectors": {
        "headline": "h1.article-title",
        "author": "span.author",
        "date": "time.published",
        "content": "div.article-body",
        "tags[]": "a.tag"
    }
}

scraper = Scraper(config)
articles = scraper.scrape_multiple(article_urls)

# Save to database
SQLiteStorage("news.db").save(articles)
```

### Use Case 3: Scraping API (JSON)

```python
from scraper.parsers.json_parser import JSONParser

scraper = Scraper({"strategy": "requests"})
result = scraper.scrape("https://api.example.com/data", parse=False)

# Parse JSON with schema
parser = JSONParser({
    "user_name": "data.user.name",
    "user_age": "data.user.profile.age"
})

data = parser.parse(result["content"])
```

## Troubleshooting

### Selenium tidak berjalan?

```bash
# Install ChromeDriver
sudo apt-get update
sudo apt-get install chromium-chromedriver

# Atau untuk Firefox
sudo apt-get install firefox-geckodriver
```

### Import Error?

```bash
# Pastikan package terinstall
pip install -e .

# Atau set PYTHONPATH
export PYTHONPATH="${PYTHONPATH}:/mnt/hdd/Documents/web-scraper"
```

### Selector tidak match?

```bash
# Test selector terlebih dahulu
python examples/test_selectors.py https://your-url.com

# Atau gunakan browser DevTools untuk verify selector
```

## Testing

```bash
# Run all tests
pytest tests/ -v

# With coverage report
pytest tests/ --cov=scraper --cov-report=html

# View coverage
firefox htmlcov/index.html
```

## Documentation

📚 Dokumentasi lengkap tersedia di:

- **README.md** - Overview
- **QUICKSTART_ID.md** - Panduan cepat (Bahasa Indonesia) 
- **DOCS.md** - Dokumentasi arsitektur lengkap
- **PROJECT_SUMMARY.md** - Summary project
- **examples/** - 5 working examples
- **configs/** - Configuration templates

## Next Steps

1. ✅ Run demo: `python examples/demo_all_features.py`
2. ✅ Baca dokumentasi: `QUICKSTART_ID.md`
3. ✅ Coba examples yang lain
4. ✅ Buat config sendiri: `scraper config create my-config.yaml`
5. ✅ Start scraping! 🚀

## Support & Resources

- Example scripts: `examples/`
- Configuration templates: `configs/`
- Test suite: `tests/`
- Full documentation: `DOCS.md`

## Performance Tips

1. **Gunakan Requests** untuk konten statis (10-50x lebih cepat)
2. **Selenium hanya** jika benar-benar perlu JavaScript
3. **AsyncScraper** untuk scraping skala besar
4. **Atur delay** yang wajar (1-3 detik)
5. **Enable caching** untuk avoid duplicate requests
6. **Monitor resources** saat menggunakan Selenium

## Best Practices

✅ Respect robots.txt  
✅ Use appropriate delays  
✅ Handle errors gracefully  
✅ Log all activities  
✅ Validate scraped data  
✅ Test selectors first  
✅ Save raw HTML  
✅ Use config files  
✅ Monitor performance  
✅ Clean up resources  

---

**Happy Scraping!** 🎉

Jika ada pertanyaan, lihat dokumentasi lengkap di `DOCS.md` atau check examples di `examples/`.
