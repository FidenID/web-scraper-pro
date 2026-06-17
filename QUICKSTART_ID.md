# Panduan Cepat Web Scraper Pro 🚀

## Instalasi

### 1. Buat Virtual Environment

```bash
cd /mnt/hdd/Documents/web-scraper
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Package

```bash
pip install -e .
```

### 4. Setup Environment

```bash
cp .env.example .env
```

## Cara Penggunaan

### 1. Scraping Sederhana via CLI

```bash
# Scrape satu URL
scraper scrape https://example.com -o output.json

# Scrape ke CSV
scraper scrape https://example.com -o data.csv --format csv

# Gunakan Selenium untuk website dengan JavaScript
scraper scrape https://spa-website.com --strategy selenium -o data.json
```

### 2. Scraping Banyak URL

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

### 3. Menggunakan File Konfigurasi

```bash
# Buat konfigurasi
scraper config create my-scraper.yaml

# Edit sesuai kebutuhan
nano my-scraper.yaml

# Jalankan
scraper run my-scraper.yaml
```

### 4. Programmatic (Python Script)

```python
from scraper.core.scraper import Scraper
from scraper.storage import JSONStorage

# Konfigurasi
config = {
    "strategy": "requests",
    "delay": 1,
    "selectors": {
        "title": "h1",
        "content": "div.content",
        "links[]": "a"
    }
}

# Inisialisasi scraper
scraper = Scraper(config)

# Scrape
result = scraper.scrape("https://example.com", parse=True)
print(result["data"])

# Simpan
storage = JSONStorage("output.json")
storage.save([result])

# Cleanup
scraper.close()
```

## Contoh Konfigurasi YAML

```yaml
name: "Blog Scraper"

urls:
  - https://blog.example.com/post1
  - https://blog.example.com/post2

strategy: requests

selectors:
  title: "h1.post-title"
  author: "span.author"
  content: "div.content"
  tags[]: "a.tag"

storage:
  type: json
  path: output/blog_data.json

settings:
  delay: 2
  max_retries: 3
  timeout: 30
  respect_robots: true
```

## Fitur Utama

✅ **Multiple Strategies**
- Requests (cepat, untuk konten statis)
- Selenium (untuk website dengan JavaScript)
- Playwright (coming soon)

✅ **Smart Parsing**
- CSS selectors
- Ekstraksi otomatis links, images, tables
- Support multiple elements dengan `[]`

✅ **Multiple Storage**
- JSON (struktur data)
- CSV (data tabular)
- SQLite (database queryable)

✅ **Error Handling**
- Automatic retry dengan exponential backoff
- Respect robots.txt
- Rate limiting otomatis

✅ **Rich CLI**
- Progress bars
- Colored output
- Detailed logging

## Contoh Use Cases

### 1. Scraping E-commerce

```yaml
# configs/ecommerce.yaml
name: "Product Scraper"
strategy: selenium

selectors:
  product_name: "h1.product-title"
  price: "span.price"
  images[]: "img.product-image"
  description: "div.description"

storage:
  type: csv
  path: products.csv
```

### 2. Scraping Berita

```yaml
# configs/news.yaml
name: "News Scraper"
strategy: requests

selectors:
  headline: "h1.headline"
  author: "span.author"
  date: "time.published"
  content: "div.article-body"
  
storage:
  type: sqlite
  path: news.db
```

### 3. Scraping API

```python
from scraper.parsers.json_parser import JSONParser

config = {
    "strategy": "requests"
}

scraper = Scraper(config)
result = scraper.scrape("https://api.example.com/data", parse=False)

# Parse JSON
parser = JSONParser({
    "title": "data.title",
    "count": "data.results.count"
})
parsed = parser.parse(result["content"])
```

## Testing

```bash
# Run tests
pytest tests/ -v

# With coverage
pytest tests/ --cov=scraper --cov-report=html

# Run specific test
pytest tests/test_storage.py -v
```

## Troubleshooting

### Selenium tidak jalan
```bash
# Install ChromeDriver
sudo apt-get install chromium-chromedriver

# Atau gunakan webdriver-manager
pip install webdriver-manager
```

### Import error
```bash
# Pastikan package terinstall
pip install -e .

# Atau tambahkan ke PYTHONPATH
export PYTHONPATH="${PYTHONPATH}:/mnt/hdd/Documents/web-scraper"
```

## Tips

1. **Gunakan Requests dulu** - Lebih cepat untuk konten statis
2. **Selenium untuk JavaScript** - Jika konten dimuat dinamis
3. **Atur delay yang wajar** - Jangan overwhelm server
4. **Test selector dulu** - Gunakan browser DevTools
5. **Simpan raw HTML** - Bisa di-parse ulang nanti
6. **Gunakan config files** - Lebih terorganisir
7. **Enable logging** - Untuk debugging

## Resources

- README.md - Overview dan features
- DOCS.md - Dokumentasi lengkap arsitektur
- examples/ - Contoh-contoh script
- configs/ - Contoh konfigurasi
- tests/ - Test suite

## Support

Untuk pertanyaan atau issues, lihat:
- Documentation: DOCS.md
- Examples: examples/
- Tests: tests/

Selamat scraping! 🎉
