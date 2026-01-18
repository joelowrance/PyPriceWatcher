from abc import ABC, abstractmethod
from typing import Optional

class BaseParser(ABC):
    @abstractmethod
    def parse(self, html_content: str) -> Optional[float]:
        """
        Parses the HTML content to extract the price.
        Returns the price as a float, or None if not found.
        """
        pass

    def clean_price(self, price_text: str) -> Optional[float]:
        """
        Helper to clean price text and convert to float.
        Removes currency symbols and extra whitespace.
        """
        if not price_text:
            return None
        
        # Keep only digits and dots
        clean_text = ''.join(c for c in price_text if c.isdigit() or c == '.')
        try:
            return float(clean_text)
        except ValueError:
            return None

    def get_headers(self) -> dict:
        """
        Returns headers to be used for the request.
        """
        return {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
            "Accept-Language": "en-US,en;q=0.9",
            "Accept-Encoding": "gzip, deflate, br",
            "Referer": "https://www.google.com/",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1",
            "Sec-Fetch-Dest": "document",
            "Sec-Fetch-Mode": "navigate",
            "Sec-Fetch-Site": "cross-site",
            "Sec-Fetch-User": "?1",
            "DNT": "1"
        }
