# Smart URL Shortener

A Python command-line tool that assigns local aliases to URLs. Select an alias in the menu to open its destination in your browser, or generate a QR code for the destination.

## Features

- **URL Shortening** – Generate short, unique aliases for long URLs or create custom ones.
- **Direct Browser Opening** – Open shortened URLs directly in your web browser from the application.
- **Link Management** – View saved links in a clean table and delete unwanted ones.
- **Data Persistence** – Store links and statistics automatically in a JSON file.
- **Link Analytics** – Count clicks and view popular links or recent activity.
- **QR Code Generator** – Generate QR codes for saved URLs and save them as PNG images.

## Project Structure

```text
smart-url-shortener/
├── main.py            # CLI interface and user interaction logic
├── url_shortener.py   # Core shortening, data persistence, and QR generation
├── analytics.py       # Link analytics and statistics display
├── requirements.txt   # Project dependencies
├── .gitignore         # Git ignore rules
└── README.md          # Project documentation
```

## Installation and usage

Requires Python 3.9 or later.

```bash
git clone https://github.com/Neczus2/smart-url-shortener.git
cd smart-url-shortener
python -m pip install -r requirements.txt
python main.py
```

## URLs and aliases

- Enter a full HTTP or HTTPS URL, for example `https://example.com/docs`. Use a qualified domain name. Single-label names such as `localhost` and IP addresses are rejected.
- Custom aliases accept ASCII letters, digits, hyphens and underscores, with at least one letter. Press Enter to generate an alias automatically.
- Click counts track links opened through the CLI. QR codes point directly to the destination URL.

## Local files

The app stores links and analytics in `data/urls.json` and saves PNG images in `qr_codes/`, relative to the working directory. If the JSON file is unreadable or invalid, the app exits with an error and preserves the original file. Restore a backup or repair the file before restarting.

## Screenshots

Here are some screenshots of the application in action:

![Screenshot 1](1.png)
![Screenshot 2](2.png)
![Screenshot 3](3.png)
![Screenshot 4](4.png)
![Screenshot 5](5.png)
