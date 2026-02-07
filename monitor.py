import hashlib
import json
import os
from playwright.sync_api import sync_playwright
from notifier import push

MONITORED_PAGES_FILE = "monitored_pages.json"

def load_monitored_pages():
    if not os.path.exists(MONITORED_PAGES_FILE):
        return {}
    with open(MONITORED_PAGES_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

def save_monitored_pages(pages):
    with open(MONITORED_PAGES_FILE, "w") as f:
        json.dump(pages, f, indent=4)

def check_pages():
    pages = load_monitored_pages()
    updated_pages = pages.copy()
    
    if not pages:
        return

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
        
        for url, data in pages.items():
            try:
                print(f"Checking {url} with Playwright...")
                page = context.new_page()
                # Use networkidle to wait for JS to finish loading
                page.goto(url, wait_until="networkidle", timeout=60000)
                
                # Get the full rendered HTML
                content = page.content().encode('utf-8')
                current_hash = hashlib.sha256(content).hexdigest()
                
                last_hash = data.get("hash")
                
                if last_hash and current_hash != last_hash:
                    push(f"Change detected on page: {url}")
                    updated_pages[url]["hash"] = current_hash
                elif not last_hash:
                    updated_pages[url]["hash"] = current_hash
                
                page.close()
                
            except Exception as e:
                print(f"Error checking {url}: {e}")
                
        browser.close()
            
    save_monitored_pages(updated_pages)

def add_url(url: str):
    pages = load_monitored_pages()
    if url not in pages:
        pages[url] = {"hash": None}
        save_monitored_pages(pages)
        return True
    return False

def remove_url(url: str):
    pages = load_monitored_pages()
    if url in pages:
        del pages[url]
        save_monitored_pages(pages)
        return True
    return False

def get_urls():
    return load_monitored_pages()
