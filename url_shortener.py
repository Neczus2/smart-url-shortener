import json
import os
import random
import string
from datetime import datetime
from urllib.parse import urlparse
import qrcode

DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "urls.json")
QR_DIR = "qr_codes"

def ensure_directories():
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(QR_DIR, exist_ok=True)

def load_data():
    ensure_directories()
    if not os.path.exists(DATA_FILE):
        return {}
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_data(data):
    ensure_directories()
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def is_valid_url(url):
    try:
        parsed = urlparse(url)
        return bool(parsed.scheme and parsed.netloc)
    except Exception:
        return False

def normalize_url(url):
    url = url.strip()
    if not url:
        return url
    if not url.startswith(("http://", "https://", "ftp://", "ftps://")):
        url = "https://" + url
    return url

def generate_alias(length=6):
    chars = string.ascii_letters + string.digits
    return "".join(random.choices(chars, k=length))

def shorten_url(data, url, custom_alias=None):
    url = normalize_url(url)
    if not is_valid_url(url):
        raise ValueError("Invalid URL.")
    
    if custom_alias:
        alias = custom_alias.strip()
        if not alias:
            raise ValueError("Alias cannot be empty.")
        if alias in data:
            raise ValueError("This alias is already taken.")
    else:
        while True:
            alias = generate_alias()
            if alias not in data:
                break
                
    data[alias] = {
        "url": url,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "clicks": 0,
        "last_clicked": None
    }
    return alias

def record_click(data, alias):
    if alias in data:
        data[alias]["clicks"] += 1
        data[alias]["last_clicked"] = datetime.now().strftime("%Y-%m-%d %H:%M")
        return data[alias]["url"]
    return None

def generate_qr(url, alias):
    ensure_directories()
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    filepath = os.path.join(QR_DIR, f"{alias}.png")
    img.save(filepath)
    return filepath
