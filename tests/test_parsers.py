import pytest
from parsers import get_parser, AmazonParser, WayfairParser, NewEggParser

# Mock HTML content
AMAZON_HTML = '<html><body><span class="a-price"><span class="a-offscreen">$19.99</span></span></body></html>'
WAYFAIR_HTML = '<html><body><div class="StandardPriceBlock">$250.00</div></body></html>'
NEWEGG_HTML = '<html><body><div class="price-current"><strong>$499</strong><sup>.99</sup></div></body></html>'

def test_get_parser_amazon():
    url = "https://www.amazon.com/dp/B08XYZ123"
    parser = get_parser(url)
    assert isinstance(parser, AmazonParser)

def test_get_parser_wayfair():
    url = "https://www.wayfair.com/furniture/pdp/chair.html"
    parser = get_parser(url)
    assert isinstance(parser, WayfairParser)

def test_get_parser_newegg():
    url = "https://www.newegg.com/p/N82E168123456"
    parser = get_parser(url)
    assert isinstance(parser, NewEggParser)

def test_amazon_parsing():
    parser = AmazonParser()
    price = parser.parse(AMAZON_HTML)
    assert price == 19.99

def test_wayfair_parsing():
    parser = WayfairParser()
    price = parser.parse(WAYFAIR_HTML)
    assert price == 250.00

def test_newegg_parsing():
    parser = NewEggParser()
    price = parser.parse(NEWEGG_HTML)
    assert price == 499.99

def test_clean_price():
    parser = AmazonParser() # BaseParser method
    assert parser.clean_price("$1,234.56") == 1234.56
    assert parser.clean_price("USD 50.00") == 50.00
    assert parser.clean_price("Nothing here") is None
