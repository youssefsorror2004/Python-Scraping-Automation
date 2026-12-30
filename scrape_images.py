import os
import re
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

URL = "https://books.toscrape.com/"
OUTPUT_DIR = "downloaded_images"
MAX_IMAGES = 10

def sanitize_filename(name):
    clean = re.sub(r"[^a-zA-Z0-9_\-\u0600-\u06FF]+", "_", name).strip("_")
    return clean[:50] or "image"

def download_images(url, output_dir, max_images=10):
    os.makedirs(output_dir, exist_ok=True)

    response = requests.get(url, timeout=15)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    img_tags = soup.find_all("img")
    print(f"Found {len(img_tags)} images on the page.")

    downloaded = 0
    for idx, img in enumerate(img_tags, 1):
        if downloaded >= max_images:
            break

        src = img.get("src")
        if not src:
            continue

        full_img_url = urljoin(url, src)
        ext = os.path.splitext(urlparse(full_img_url).path)[1] or ".jpg"
        alt_text = img.get("alt") or f"image_{idx}"
        filename = f"{downloaded + 1:02d}_{sanitize_filename(alt_text)}{ext}"
        filepath = os.path.join(output_dir, filename)

        img_resp = requests.get(full_img_url, timeout=15)
        img_resp.raise_for_status()

        with open(filepath, "wb") as f:
            f.write(img_resp.content)

        downloaded += 1
        print(f"Saved: {filepath}")

    print(f"\nDone! Downloaded {downloaded} images into '{output_dir}/'.")

if __name__ == "__main__":
    download_images(URL, OUTPUT_DIR, MAX_IMAGES)