from urllib.parse import urlparse
from .amazon import AmazonParser
from .wayfair import WayfairParser
from .newegg import NewEggParser
from .base import BaseParser

def get_parser(url: str) -> BaseParser:
    domain = urlparse(url).netloc
    
    if "amazon" in domain:
        return AmazonParser()
    elif "wayfair" in domain:
        return WayfairParser()
    elif "newegg" in domain:
        return NewEggParser()
    else:
        # Default fallback or error? For now, let's treat unknown as generic if we had one, 
        # but here we'll raise an error or return a generic one if we implement it.
        # For this task, we assume supported sites.
        raise ValueError(f"No parser found for domain: {domain}")
