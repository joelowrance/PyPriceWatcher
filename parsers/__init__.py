from urllib.parse import urlparse
from .amazon import AmazonParser
from .newegg import NewEggParser
from .books import BooksToScrapeParser
from .base import BaseParser

def get_parser(url: str) -> BaseParser:
    domain = urlparse(url).netloc
    
    if "amazon" in domain:
        return AmazonParser()
    elif "newegg" in domain:
        return NewEggParser()
    elif "books.toscrape" in domain:
        return BooksToScrapeParser()
    else:
        # Default fallback or error
        raise ValueError(f"No parser found for domain: {domain}")
