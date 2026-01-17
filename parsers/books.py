from bs4 import BeautifulSoup
from typing import Optional
from .base import BaseParser

class BooksToScrapeParser(BaseParser):
    def parse(self, html_content: str) -> Optional[float]:
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # Selector for books.toscrape.com
        element = soup.select_one('.price_color')
        
        if element:
            return self.clean_price(element.get_text())
                    
        return None
