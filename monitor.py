import hashlib
import json
import os
import requests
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
    
    for url, data in pages.items():
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            current_hash = hashlib.sha256(response.content).hexdigest()
            
            last_hash = data.get("hash")
            
            if last_hash and current_hash != last_hash:
                push(f"Change detected on page: {url}")
                updated_pages[url]["hash"] = current_hash
            elif not last_hash:
                updated_pages[url]["hash"] = current_hash
                
        except requests.RequestException as e:
            print(f"Error checking {url}: {e}")
            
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
