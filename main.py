import sys
import webbrowser
from url_shortener import DataLoadError, load_data, save_data, shorten_url, record_click, generate_qr
from analytics import display_analytics

def list_aliases(data):
    if not data:
        print("\nNo saved URLs.")
        return False
    
    print("\n" + "=" * 80)
    print(f"{'No.':<4} | {'Alias':<15} | {'Clicks':<8} | {'URL'}")
    print("-" * 80)
    
    for idx, (alias, info) in enumerate(data.items(), 1):
        url = info['url']
        if len(url) > 45:
            url = url[:42] + "..."
        print(f"{idx:<4} | {alias:<15} | {info['clicks']:<8} | {url}")
    
    print("=" * 80)
    return True

def resolve_alias(data, text):
    if text.isdigit() and 1 <= int(text) <= len(data):
        return list(data.keys())[int(text) - 1]
    return text if text in data else None

def main():
    try:
        data = load_data()
    except DataLoadError as error:
        print(f"Error: {error} The application stopped. The data file was left unchanged.", file=sys.stderr)
        return 1
    
    while True:
        print("\n=== SMART URL SHORTENER ===")
        print("1. Shorten URL")
        print("2. Open shortened URL")
        print("3. Delete URL")
        print("4. Link analytics")
        print("5. Generate QR code")
        print("6. Exit")
        
        choice = input("\nChoose option: ").strip()
        
        if choice == "1":
            url = input("Enter URL: ").strip()
            custom = input("Enter custom alias (optional, press Enter to skip): ")
            try:
                alias = shorten_url(data, url, custom if custom else None)
                save_data(data)
                print(f"\nSuccess! Generated alias: {alias}")
            except ValueError as e:
                print(f"\nError: {e}")
                
        elif choice == "2":
            if not list_aliases(data):
                continue
            text = input("\nEnter alias or number from the table to open (or press Enter to return to menu): ").strip()
            if not text:
                continue
            alias = resolve_alias(data, text)
            if alias:
                url = record_click(data, alias)
                save_data(data)
                print(f"\nOpening in browser: {url}")
                webbrowser.open(url)
            else:
                print("\nError: Alias not found.")
                
        elif choice == "3":
            if not list_aliases(data):
                continue
            text = input("\nEnter alias or number from the table to delete (or press Enter to return to menu): ").strip()
            if not text:
                continue
            alias = resolve_alias(data, text)
            if alias:
                del data[alias]
                save_data(data)
                print(f"\nAlias '{alias}' deleted successfully.")
            else:
                print("\nError: Alias not found.")
                
        elif choice == "4":
            display_analytics(data)
            
        elif choice == "5":
            if not list_aliases(data):
                continue
            text = input("\nEnter alias or number from the table for QR code (or press Enter to return to menu): ").strip()
            if not text:
                continue
            alias = resolve_alias(data, text)
            if alias:
                try:
                    path = generate_qr(data[alias]['url'], alias)
                    print(f"\nQR code successfully saved to: {path}")
                except Exception as e:
                    print(f"\nError generating QR code: {e}")
            else:
                print("\nError: Alias not found.")
                
        elif choice == "6":
            print("\nExiting. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please choose between 1 and 6.")

if __name__ == "__main__":
    sys.exit(main())
