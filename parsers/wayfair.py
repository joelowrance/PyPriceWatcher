from bs4 import BeautifulSoup
from typing import Optional
from .base import BaseParser

class WayfairParser(BaseParser):
    def parse(self, html_content: str) -> Optional[float]:
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # Wayfair selectors can be tricky and change often.
        # Common classes or attributes:
        selectors = [
            '.StandardPriceBlock', # Older generic
            '[data-test-id="price-display"]', # React testing ID
            '.PriceBlock',
            'div[class*="Price"]' # Broad match attempt
        ]
        
        for selector in selectors:
            element = soup.select_one(selector)
            if element:
                # Sometimes prices are "From $123" or range, we just take the text
                price = self.clean_price(element.get_text())
                if price:
                    return price
        
        return None
