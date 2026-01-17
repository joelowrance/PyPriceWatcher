from bs4 import BeautifulSoup
from typing import Optional
from .base import BaseParser

class NewEggParser(BaseParser):
    def parse(self, html_content: str) -> Optional[float]:
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # NewEgg usually has .price-current
        element = soup.select_one('.price-current')
        if element:
            # Newegg formatting often separates symbol, strong, sup
            # e.g. <strong>123</strong><sup>.99</sup>
            # get_text might return " $ 123 .99 " or similar, clean_price handles it.
            return self.clean_price(element.get_text())
            
        return None
