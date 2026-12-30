import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

URL = "https://en.wikipedia.org/wiki/Web_scraping"
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; StudentScraper/1.0)"}

def scrape_website(url):
    response = requests.get(url, headers=HEADERS, timeout=15)
    response.raise_for_status() 

    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.title.get_text(strip=True) if soup.title else "No Title"

    headings = [
        h.get_text(" ", strip=True)
        for h in soup.find_all(["h1", "h2", "h3"])
        if h.get_text(strip=True)
    ]

    paragraphs = [
        p.get_text(" ", strip=True)
        for p in soup.find_all("p")
        if p.get_text(strip=True)
    ]

    links = []
    seen = set()
    for a in soup.find_all("a", href=True):
        full_url = urljoin(url, a["href"])
        if full_url.startswith(("http://", "https://")) and full_url not in seen:
            seen.add(full_url)
            links.append({
                "text": a.get_text(strip=True) or "No Text",
                "url": full_url,
            })

    print(f"Page Title: {title}\n")

    print(f"Headings (showing first 5 of {len(headings)}):")
    for i, h in enumerate(headings[:5], 1):
        print(f"  {i}. {h}")

    print(f"\nParagraphs (showing first 3 of {len(paragraphs)}):")
    for i, p in enumerate(paragraphs[:3], 1):
        print(f"  {i}. {p[:180]}...")

    print(f"\nLinks (showing first 5 of {len(links)}):")
    for i, link in enumerate(links[:5], 1):
        print(f"  {i}. {link['text']} -> {link['url']}")

if __name__ == "__main__":
    scrape_website(URL)