import json
import os
import random
import re
import string
import tempfile
from datetime import datetime
from urllib.parse import urlparse
import qrcode

DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "urls.json")
QR_DIR = "qr_codes"

ALIAS_PATTERN = re.compile(r"[A-Za-z0-9_-]*[A-Za-z][A-Za-z0-9_-]*")
DOMAIN_LABEL = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?")
WINDOWS_DEVICE = re.compile(r"CON|PRN|AUX|NUL|COM[0-9]|LPT[0-9]", re.IGNORECASE)


class DataLoadError(Exception):
    """The existing link store could not be loaded."""


def ensure_directories():
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(QR_DIR, exist_ok=True)


def reject_json_constant(value):
    raise ValueError(f"Invalid JSON constant: {value}")


def load_data():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f, parse_constant=reject_json_constant)
    except FileNotFoundError:
        return {}
    except (OSError, ValueError, RecursionError) as error:
        raise DataLoadError(f"Cannot load {DATA_FILE}: {error}") from error

    if not isinstance(data, dict) or not all(
        isinstance(info, dict)
        and isinstance(info.get("url"), str)
        and type(info.get("clicks")) is int
        and (info.get("last_clicked") is None or isinstance(info["last_clicked"], str))
        for info in data.values()
    ):
        raise DataLoadError(f"Invalid link data in {DATA_FILE}.")
    return data

def save_data(data):
    ensure_directories()
    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=os.path.dirname(DATA_FILE) or ".", delete=False
        ) as f:
            temp_path = f.name
            json.dump(data, f, indent=4, ensure_ascii=False)
        os.replace(temp_path, DATA_FILE)
        temp_path = None
    finally:
        if temp_path is not None:
            os.unlink(temp_path)

def is_valid_url(url):
    if any(char.isspace() or ord(char) < 32 or ord(char) == 127 for char in url):
        return False
    try:
        parsed = urlparse(url)
        if parsed.scheme not in {"http", "https"} or not parsed.hostname:
            return False
        if parsed.port == 0 or any(char in parsed.netloc for char in "\\[]"):
            return False
        domain = parsed.hostname.encode("idna").decode("ascii").lower().removesuffix(".")
    except ValueError:
        return False
    labels = domain.split(".")
    return (
        len(domain) <= 253
        and len(labels) >= 2
        and all(DOMAIN_LABEL.fullmatch(label) for label in labels)
        and bool(re.fullmatch(r"[a-z]{2,}|xn--[a-z0-9-]+", labels[-1]))
    )

def normalize_url(url):
    url = url.strip()
    if not url:
        return url
    if not url.startswith(("http://", "https://", "ftp://", "ftps://")):
        url = "https://" + url
    return url

def generate_alias(length=6):
    if length < 1:
        raise ValueError("Alias length must be at least 1.")
    chars = string.ascii_letters + string.digits
    alias = random.choices(chars, k=length)
    alias[random.randrange(length)] = random.choice(string.ascii_letters)
    return "".join(alias)


def validate_alias(alias):
    if not ALIAS_PATTERN.fullmatch(alias):
        raise ValueError("Use only ASCII letters, digits, '-' or '_', including at least one letter.")

def shorten_url(data, url, custom_alias=None):
    url = normalize_url(url)
    if not is_valid_url(url):
        raise ValueError("Enter an HTTP or HTTPS URL with a valid domain, such as https://example.com.")
    
    if custom_alias is not None:
        alias = custom_alias
        validate_alias(alias)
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
    validate_alias(alias)
    ensure_directories()
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    filename = f"{alias}.png"
    if WINDOWS_DEVICE.fullmatch(alias):
        filename = f"{alias}~.png"
    filepath = os.path.join(QR_DIR, filename)
    img.save(filepath)
    return filepath
