# Polite Quotes Scraper

A small Python web scraper that collects quotes, authors and tags from
[quotes.toscrape.com](https://quotes.toscrape.com), a site built for
scraping practice.

## Data source
- Site: https://quotes.toscrape.com (intended for scraping practice)
- Fields collected: quote text, author, tags
- Pages: all (about 10 pages, 100 quotes)

## Politeness rules
- Descriptive `User-Agent` header identifying the project
- 1-second `time.sleep()` between requests
- 10-second request timeout
- `raise_for_status()` error checking; the scraper stops cleanly on failure
- Sequential requests only, no parallel hammering
- For any other site: read its Terms of Service and `robots.txt` first,
  and keep to a few pages

## Setup
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Usage
```bash
python scraper.py
```

## Output
- `quotes.json`: structured data (UTF-8, indented)
- `quotes.txt`: human-readable list
- Console summary: total quotes, most quoted author, most common tag

## Tech
Python 3, requests, BeautifulSoup4
