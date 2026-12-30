import json
import os
import re
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin

LOCAL_HTML = "carrefour_page.html"
BASE_URL = "https://www.carrefouregypt.com"
PRICE_RE = re.compile(r"(?:EGP|ج\.م\.?|LE)?\s*(\d[\d,]*(?:\.\d{1,2})?)\s*(?:EGP|ج\.م\.?)?", re.IGNORECASE)

def extract_from_json_ld(soup, default_category):
    products = []
    for script in soup.find_all("script", type="application/ld+json"):
        if not script.string:
            continue
        try:
            data = json.loads(script.string)
        except json.JSONDecodeError:
            continue
        items = data if isinstance(data, list) else [data]
        for entry in items:
            if not isinstance(entry, dict):
                continue
            if entry.get("@type") == "ItemList":
                for el in entry.get("itemListElement", []):
                    item = el.get("item", el) if isinstance(el, dict) else {}
                    if item.get("name"):
                        offers = item.get("offers") or {}
                        products.append({
                            "Product Name": item.get("name"),
                            "Product Price": offers.get("price", "N/A"),
                            "Product URL": urljoin(BASE_URL, item.get("url", "")),
                            "Product Image": item.get("image", "N/A"),
                            "Discount Price": "No Discount",
                            "Product Category": default_category,
                        })
    return products

def extract_from_html_cards(soup, default_category):
    products = []
    seen_urls = set()


    for link in soup.select('a[href*="/p/"]'):
        href = link.get("href", "").strip()
        full_url = urljoin(BASE_URL, href)
        if not href or full_url in seen_urls:
            continue

        card = link
        for _ in range(5):
            if card.parent and card.parent.name not in ("body", "html", "[document]"):
                card = card.parent
                if card.find("img") and ("EGP" in card.get_text() or "ج.م" in card.get_text()):
                    break

        name_el = (
            card.select_one('[data-testid="product_name"]')
            or link
        )
        name = name_el.get_text(" ", strip=True)
        if not name or len(name) < 3:
            img_for_alt = card.find("img", alt=True)
            name = img_for_alt["alt"].strip() if img_for_alt else ""
        if not name:
            continue

        card_text = card.get_text(" ", strip=True)
        prices = re.findall(r"\d[\d,]*\.\d{2}", card_text)
        if not prices:
            prices = [m.group(1) for m in PRICE_RE.finditer(card_text) if float(m.group(1).replace(",", "")) > 0]

        if len(prices) >= 2:
            nums = sorted({float(p.replace(",", "")) for p in prices})
            discount_price = f"{nums[0]:.2f} EGP" if len(nums) >= 2 else "No Discount"
            regular_price = f"{nums[-1]:.2f} EGP"
        elif len(prices) == 1:
            regular_price = f"{prices[0]} EGP"
            discount_price = "No Discount"
        else:
            regular_price = "N/A"
            discount_price = "No Discount"

        img_tag = card.find("img")
        img_url = img_tag.get("src") or img_tag.get("data-src") if img_tag else "N/A"

        seen_urls.add(full_url)
        products.append({
            "Product Name": name,
            "Product Price": regular_price,
            "Product URL": full_url,
            "Product Image": urljoin(BASE_URL, img_url) if img_url and img_url != "N/A" else "N/A",
            "Discount Price": discount_price,
            "Product Category": default_category,
        })

    return products

def scrape_carrefour():
    if not os.path.exists(LOCAL_HTML):
        print(f"File '{LOCAL_HTML}' not found. Save a Carrefour category page from Chrome (Webpage, Complete) as '{LOCAL_HTML}'.")
        return

    with open(LOCAL_HTML, "r", encoding="utf-8", errors="ignore") as f:
        soup = BeautifulSoup(f.read(), "html.parser")

    h1 = soup.find("h1")
    default_category = h1.get_text(" ", strip=True) if h1 else (soup.title.get_text(strip=True) if soup.title else "Carrefour Category")

    products = extract_from_json_ld(soup, default_category)
    if not products:
        products = extract_from_html_cards(soup, default_category)

    if not products:
        print("No products detected in the saved HTML. Make sure products were visible on screen before pressing Ctrl+S (Webpage, Complete).")
        return

    df = pd.DataFrame(products).drop_duplicates(subset=["Product URL"])
    df.to_csv("carrefour_products.csv", index=False, encoding="utf-8-sig")
    with open("carrefour_products.json", "w", encoding="utf-8") as f:
        json.dump(df.to_dict(orient="records"), f, ensure_ascii=False, indent=2)

    print(df[["Product Name", "Product Price", "Discount Price"]].head(10))
    print(f"\nSaved {len(df)} products to carrefour_products.csv and carrefour_products.json.")

if __name__ == "__main__":
    scrape_carrefour()