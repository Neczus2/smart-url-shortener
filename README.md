# Smart URL Shortener

A clean, feature-rich command-line URL shortener built in Python. This tool allows you to shorten long URLs, create custom aliases, track link analytics, generate QR codes, and manage your links seamlessly with local data persistence.

## Features

- URL Shortening – Generate short, unique aliases or define custom ones.
- Direct Browser Opening – Open shortened URLs straight from the CLI (automatically records click analytics).
- Link Management & Navigation – View all saved links in a formatted table with quick selection by index or alias, and delete links when no longer needed.
- Link Analytics – Track click counts and monitor link activity.
- QR Code Generator – Instantly generate and save QR code PNG images for any saved URL.
- Data Persistence – Automatically saves links and metadata to a local JSON file.

## Project Structure

smart-url-shortener/

├── main.py            # CLI interface and user interaction logic

├── url_shortener.py   # Core shortening, data persistence, and QR generation

├── analytics.py       # Link analytics and statistics display

├── requirements.txt   # Project dependencies

├── .gitignore         # Git ignore rules

└── README.md          # Project documentation


## Installation & Running

1. Clone the repository
  
   git clone https://github.com/Neczus2/smart-url-shortener.git
   cd smart-url-shortener


2. Install dependencies:
  
   pip install -r requirements.txt
   

3. Run the application:
   
   python main.py
   

## Screenshots

Here are some screenshots of the application in action:

![Screenshot 1](1.png)
![Screenshot 2](2.png)
![Screenshot 3](3.png)
![Screenshot 4](4.png)
![Screenshot 5](5.png)
  

