import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin

HTML_FILE = "subscriptions.html"
OUTPUT_CSV = "youtube_subscriptions.csv"
BASE_URL = "https://www.youtube.com"

def parse_youtube_subscriptions(html_file, output_csv):
    with open(html_file, "r", encoding="utf-8") as f:
        soup = BeautifulSoup(f.read(), "html.parser")

    channels = []
    for card in soup.find_all("ytd-channel-renderer"):
        name_tag = card.select_one("#text.ytd-channel-name") or card.select_one("yt-formatted-string#text")
        link_tag = card.select_one("a#main-link[href]")
        subs_tag = card.select_one("#subscribers") or card.select_one("#video-count")

        name = name_tag.get_text(strip=True) if name_tag else None
        url = urljoin(BASE_URL, link_tag["href"]) if link_tag else None
        subscribers = subs_tag.get_text(strip=True) if subs_tag else "N/A"

        if name and url:
            channels.append({
                "Channel Name": name,
                "Channel URL": url,
                "Subscriber Count": subscribers,
            })

    df = pd.DataFrame(channels).drop_duplicates(subset=["Channel URL"])
    df.to_csv(output_csv, index=False, encoding="utf-8-sig")

    print(df.head(10))
    print(f"\nExported {len(df)} channels to '{output_csv}'.")

if __name__ == "__main__":
    parse_youtube_subscriptions(HTML_FILE, OUTPUT_CSV)