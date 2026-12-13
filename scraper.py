"""
Polite quotes scraper for https://quotes.toscrape.com
Collects text, author and tags for every quote across all pages,
saves them to quotes.json and quotes.txt, and prints a summary.
"""

import json
import time
from collections import Counter
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com/"
HEADERS = {
    "User-Agent": "PoliteQuotesScraper/1.0 (student project; learning web scraping)"
}
DELAY_SECONDS = 1      # pause between requests
TIMEOUT = 10           # seconds before giving up on a request


def fetch_page(url):
    """Download one page and return its HTML, or None if it failed."""
    try:
        response = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
        print(f"GET {url} -> {response.status_code}")
        response.raise_for_status()          # raises on 4xx / 5xx
        return response.text
    except requests.exceptions.RequestException as error:
        print(f"Request failed for {url}: {error}")
        return None


def parse_quotes(html):
    """Extract all quotes from one page's HTML."""
    soup = BeautifulSoup(html, "html.parser")
    quotes = []

    for block in soup.select("div.quote"):
        text = block.select_one("span.text").get_text(strip=True)
        author = block.select_one("small.author").get_text(strip=True)
        tags = [tag.get_text(strip=True) for tag in block.select("div.tags a.tag")]
        quotes.append({"text": text, "author": author, "tags": tags})

    return quotes, soup


def get_next_url(soup, current_url):
    """Return the absolute URL of the Next page, or None on the last page."""
    next_link = soup.select_one("li.next > a")
    if next_link is None:
        return None
    return urljoin(current_url, next_link["href"])


def scrape_all():
    """Follow the Next link until it disappears."""
    all_quotes = []
    url = BASE_URL

    while url:
        html = fetch_page(url)
        if html is None:
            break                            # stop cleanly on an error

        page_quotes, soup = parse_quotes(html)
        all_quotes.extend(page_quotes)
        print(f"  Found {len(page_quotes)} quotes (total {len(all_quotes)})")

        url = get_next_url(soup, url)
        if url:
            time.sleep(DELAY_SECONDS)        # be polite

    return all_quotes


def save_json(quotes, filename="quotes.json"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(quotes, f, indent=2, ensure_ascii=False)


def save_txt(quotes, filename="quotes.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        for i, q in enumerate(quotes, start=1):
            f.write(f"{i}. {q['text']}\n")
            f.write(f"   Author: {q['author']}\n")
            f.write(f"   Tags:   {', '.join(q['tags']) if q['tags'] else '(none)'}\n\n")


def report(quotes):
    """Print the number of quotes, top author and top tag."""
    if not quotes:
        print("No quotes collected.")
        return

    author_counts = Counter(q["author"] for q in quotes)
    tag_counts = Counter(tag for q in quotes for tag in q["tags"])

    top_author, author_n = author_counts.most_common(1)[0]
    top_tag, tag_n = tag_counts.most_common(1)[0]

    print("\n===== SUMMARY =====")
    print(f"Total quotes       : {len(quotes)}")
    print(f"Unique authors     : {len(author_counts)}")
    print(f"Most quoted author : {top_author} ({author_n} quotes)")
    print(f"Most common tag    : {top_tag} ({tag_n} times)")


def main():
    quotes = scrape_all()
    if quotes:
        save_json(quotes)
        save_txt(quotes)
        print("\nSaved quotes.json and quotes.txt")
    report(quotes)


if __name__ == "__main__":
    main()
