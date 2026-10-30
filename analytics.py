def display_analytics(data):
    print("\n=== LINK ANALYTICS ===")
    total_links = len(data)
    total_clicks = sum(info.get("clicks", 0) for info in data.values())
    
    print(f"Total links: {total_links}")
    print(f"Total recorded clicks: {total_clicks}")
    
    if total_links > 0:
        print("\nMost popular links:")
        sorted_links = sorted(data.items(), key=lambda x: x[1].get("clicks", 0), reverse=True)
        for alias, info in sorted_links[:5]:
            print(f"{alias:<12} {info.get('clicks', 0)} clicks")
            
        print("\nRecent activity:")
        active_links = [
            (alias, info) for alias, info in data.items() 
            if info.get("last_clicked") is not None
        ]
        active_links.sort(key=lambda x: x[1]["last_clicked"], reverse=True)
        
        if active_links:
            for alias, info in active_links[:5]:
                print(f"{alias:<12} {info['last_clicked']}")
        else:
            print("No activity recorded yet.")
    print()
