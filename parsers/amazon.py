from bs4 import BeautifulSoup
from typing import Optional
from .base import BaseParser

class AmazonParser(BaseParser):
    def parse(self, html_content: str) -> Optional[float]:
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # Priority list of selectors
        selectors = [
            '.a-price .a-offscreen',
            '#priceblock_ourprice',
            '#priceblock_dealprice',
            '#price_inside_buybox'
        ]
        
        for selector in selectors:
            element = soup.select_one(selector)
            if element:
                price = self.clean_price(element.get_text())
                if price:
                    return price
                    
        return None
