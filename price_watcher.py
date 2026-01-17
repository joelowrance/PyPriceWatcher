import requests
from parsers import get_parser
import sys

# Constants
# Example URLs (User can swap these or pass as args)
DEFAULT_URL = "http://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
TARGET_PRICE = 60.00 

def check_price(url: str = DEFAULT_URL, target_price: float = TARGET_PRICE):
    print(f"Checking price for: {url}")
    
    try:
        # Get the appropriate parser for the URL
        parser = get_parser(url)
        headers = parser.get_headers()
        
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        
        price = parser.parse(response.content)
        
        if price is not None:
            print(f"Current Price: {price}")
            
            if price < target_price:
                print("Deal found! The price is below your target.")
            else:
                print("Price is still too high.")
        else:
            print("Could not find price element on the page.")
            
    except ValueError as ve:
        print(f"Configuration Error: {ve}")
    except requests.exceptions.RequestException as e:
        print(f"Error fetching the page: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    url_to_check = DEFAULT_URL
    if len(sys.argv) > 1:
        url_to_check = sys.argv[1]
        
    check_price(url_to_check)
