# Python Web Scraping, Browser Automation, Scheduling & RPA Toolkit

A collection of Python scripts, research notes, and automation workflows covering web scraping, image downloading, structured data extraction, browser automation with Selenium, scheduled execution, Robotic Process Automation (RPA), and Cron Jobs.

## Setup & Requirements

Install the required dependencies:

```bash
pip install -r requirements.txt
```

`requirements.txt`:

```text
requests
beautifulsoup4
pandas
selenium
```

## 1. Website Content Scraper

- **Overview:** Fetches a public webpage (`https://en.wikipedia.org/wiki/Web_scraping`), extracts its title, headings, paragraphs, and hyperlinks, cleans the text, and prints an organized summary.
- **Libraries:** `requests`, `beautifulsoup4`, `urllib.parse`
- **Run:**
  ```bash
  python scrape_website.py
  ```
- **How It Works:** Sends an HTTP `GET` request with a custom `User-Agent`, parses the HTML with `BeautifulSoup`, strips extra whitespace, resolves relative links with `urljoin`, removes duplicates, and displays the results.
- **Example Output:**
  ```text
  Page Title: Web scraping - Wikipedia
  Headings (showing first 5 of 20): Contents, Web scraping, History, Techniques, Human copy-and-paste
  Paragraphs (showing first 3 of 35): ...
  Links (showing first 5 of 444): ...
  ```
- **Screenshot:**
  <img width="1597" height="437" alt="Screenshot 2026-12-30 022620" src="https://github.com/user-attachments/assets/db98cbb3-d528-4af4-9b6d-b0761ab37219" />



## 2. Webpage Image Downloader

- **Overview:** Extracts image URLs from `https://books.toscrape.com/`, handles both relative and absolute paths, and downloads 10 images with clean, descriptive filenames into a local folder.
- **Libraries:** `requests`, `beautifulsoup4`, `urllib.parse`, `os`, `re`
- **Run:**
  ```bash
  python scrape_images.py
  ```
- **How It Works:** Locates all `<img>` tags, converts relative URLs into absolute links via `urljoin`, sanitizes each image's `alt` text for the filename, and saves the first 10 images into `downloaded_images/`.
- **Example Output:**
  ```text
  Found 20 images on the page.
  Saved: downloaded_images\01_A_Light_in_the_Attic.jpg
  ...
  Saved: downloaded_images\10_The_Black_Maria.jpg
  Done! Downloaded 10 images into 'downloaded_images/'.
  ```
- **Screenshots:**
  <img width="1585" height="368" alt="Screenshot 2026-12-30 023041" src="https://github.com/user-attachments/assets/cbeed2ba-d04f-42a0-a562-47a755ace07e" />
  <img width="1431" height="222" alt="Screenshot 2026-12-30 023050" src="https://github.com/user-attachments/assets/7b8900b1-4923-44b1-b9c5-c2e600d4deae" />
ئ

## 3. YouTube Subscriptions Extractor

- **Overview:** Parses an authorized local snapshot of a YouTube subscriptions page (`subscriptions.html`), extracts channel names, URLs, and publicly available subscriber counts, and exports the dataset to CSV.
- **Libraries:** `beautifulsoup4`, `pandas`, `urllib.parse`
- **Run:**
  1. Save your YouTube subscriptions page (`youtube.com/feed/channels`) as `subscriptions.html` in the project directory.
  2. Execute:
     ```bash
     python youtube_subscriptions.py
     ```
- **How It Works:** Finds `ytd-channel-renderer` elements using `BeautifulSoup`, extracts channel metadata, stores records in a Pandas DataFrame, removes duplicates, and exports `youtube_subscriptions.csv` using `utf-8-sig` encoding.
- **Output:** `youtube_subscriptions.csv`
- **Screenshot:**
  <img width="1591" height="372" alt="Screenshot 2026-12-30 023623" src="https://github.com/user-attachments/assets/2234793d-8964-40dc-a590-b26b58f7b6ba" />
  <img width="1605" height="885" alt="Screenshot 2026-12-30 023644" src="https://github.com/user-attachments/assets/5f8c9b46-28a0-4dbc-984e-51f69b4b72e9" />



## 4. Carrefour Product & Price Scraper

- **Overview:** Extracts product names, regular prices, URLs, product images, discount prices, and categories from a saved Carrefour Egypt category page, exporting the structured data to both CSV and JSON.
- **Libraries:** `beautifulsoup4`, `pandas`, `json`, `re`, `urllib.parse`
- **Run:**
  1. Save a Carrefour category page from Chrome (`Webpage, Complete`) as `carrefour_page.html` in the project directory.
  2. Execute:
     ```bash
     python carrefour_scraper.py
     ```
- **How It Works:** Reads the rendered HTML, parses structured `JSON-LD` data first with an automatic DOM-card fallback, extracts regular and discounted prices, deduplicates by product URL, and saves `carrefour_products.csv` and `carrefour_products.json`.
- **Outputs:** `carrefour_products.csv`, `carrefour_products.json`
- **Screenshot:**
  <img width="1611" height="263" alt="Screenshot 2026-12-30 024420" src="https://github.com/user-attachments/assets/cc32772b-83cc-4d6c-a528-6245309c6c21" />
  <img width="1868" height="670" alt="Screenshot 2026-12-30 024223" src="https://github.com/user-attachments/assets/c8fde545-238f-4bc9-ae11-52acb623b9a7" />



## 5. Facebook Auto-Poster (Selenium)

- **Overview:** Automates Google Chrome using Selenium to open Facebook, navigate the feed interface, create a text post, and publish it on an authorized account.
- **Libraries:** `selenium`
- **Run:**
  ```bash
  python facebook_post_selenium.py
  ```
- **How It Works:** Opens `facebook.com` in Chrome with notifications disabled, waits for manual login (keeping credentials out of the source code), then uses `WebDriverWait` and XPath selectors to open the post composer, enter text, and click **Post**.
- **Output:** `Post published successfully!`
- **Screenshot:**
- <img width="1633" height="172" alt="Screenshot 2026-12-30 025516" src="https://github.com/user-attachments/assets/92867a66-2828-403f-8ef0-01c0e08ecd50" />

  <img width="707" height="183" alt="Screenshot 2026-12-30 025456" src="https://github.com/user-attachments/assets/075b65dc-d6fb-44b3-8960-7e73ad484c84" />


## 6. Scheduled System Health Logger

- **Overview:** Automatically runs a Python script every day at **15:00 (3:00 PM)** via **Windows Task Scheduler** and logs timestamped OS and disk-usage metrics to a local log file.
- **Libraries:** Python Standard Library (`os`, `sys`, `shutil`, `platform`, `datetime`)
- **Run Manually:**
  ```bash
  python daily_system_report.py
  ```
- **How It Works:** Detects the operating system (identifying Windows 11 via build number `>= 22000`) and disk capacity, then appends a formatted report to `execution_log.txt` in the script's directory.
- **Output:** `execution_log.txt`
- **Screenshots:**
  <img width="1612" height="105" alt="Screenshot 2026-12-30 025916" src="https://github.com/user-attachments/assets/9ad46c91-99b8-447c-9e79-394f2a733027" />

  <img width="1623" height="180" alt="Screenshot 2026-12-30 025943" src="https://github.com/user-attachments/assets/3dd3dbe6-7472-46c8-acb9-c0d0685585d7" />


## 7. RPA Research & CSV Automation Workflow

- **Overview:**
  - **Research (`RPA_Research.md`):** Explains RPA, the problems it solves, key characteristics, RPA vs. traditional automation, real-world use cases, pros and cons, and leading platforms (UiPath, Microsoft Power Automate, Automation Anywhere, Blue Prism).
  - **Workflow (`rpa_organize_csv.py`):** Automates reading raw order records, cleaning and standardizing text fields, removing duplicates and invalid rows, sorting by category and amount, and generating an organized CSV and summary report.
- **Libraries:** `pandas`, `os`
- **Run:**
  ```bash
  python rpa_organize_csv.py
  ```
- **Outputs:** `raw_orders.csv`, `organized_orders.csv`, `summary_report.txt`
- **Screenshot:**
  <img width="1615" height="135" alt="Screenshot 2026-12-30 030352" src="https://github.com/user-attachments/assets/bbbee71e-b06c-4d43-9859-a82b42925449" />
  
  <img width="1596" height="380" alt="Screenshot 2026-12-30 030403" src="https://github.com/user-attachments/assets/c630fab5-a149-44cb-a1ad-8ad70c9369fc" />



## 8. Cron Jobs Research & Automated Scheduling

- **Overview:**
  - **Research (`Cron_Jobs_Research.md`):** Covers what a Cron Job is, why it is used, how it differs from a normal script, what `crontab` is, the five fields of a Cron expression, and three real-world examples.
  - **Implementation (`log_timestamp.py` & `.github/workflows/cron_job.yml`):** Schedules a Python timestamp logger automatically via GitHub Actions using standard Cron syntax.
- **Cron Expression:** `*/5 * * * *`
  - `*/5` (Minute): Every 5 minutes
  - `*` (Hour): Every hour
  - `*` (Day of Month): Every day of the month
  - `*` (Month): Every month
  - `*` (Day of Week): Every day of the week
- **Libraries:** Python Standard Library (`datetime`)
- **Output:** `cron_log.txt` and GitHub Actions execution logs

## Notes & Security
- No passwords, API keys, authentication tokens, or sensitive credentials are stored in this repository.
- All scripts operate strictly on public pages or authorized personal accounts in compliance with website terms of service.
