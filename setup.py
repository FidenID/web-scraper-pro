from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="web-scraper-pro",
    version="1.0.0",
    author="Your Name",
    description="A professional web scraping framework",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        "requests>=2.31.0",
        "beautifulsoup4>=4.12.3",
        "lxml>=5.1.0",
        "selenium>=4.18.1",
        "click>=8.1.7",
        "rich>=13.7.1",
        "pyyaml>=6.0.1",
        "pydantic>=2.6.3",
        "sqlalchemy>=2.0.27",
        "tenacity>=8.2.3",
    ],
    entry_points={
        "console_scripts": [
            "scraper=scraper.cli:main",
        ],
    },
)
