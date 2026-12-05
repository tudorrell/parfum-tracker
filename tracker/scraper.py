import json
import random as rd

import requests
from bs4 import BeautifulSoup

from tracker.models import Offer, AVAILABILITY_RO

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/131.0 Safari/537.36",
    "Accept-Language": "ro-RO,ro;q=0.9",
}

LD_START = 'application/ld+json'
SCRIPT_END = '</script>'


def parse_price(value):
    if value == None:
        return None
    text = str(value)
    if "," in text:
        text = text.replace(".", "")
        text = text.replace(",", ".")
    number = ""
    for c in text:
        if c in "0123456789.":
            number = number + c
    if number == "":
        return None
    return float(number)


def parse_availability(value):
    if value == None:
        return "Necunoscut"
    text = str(value)
    for key in AVAILABILITY_RO.keys():
        if key in text:
            return AVAILABILITY_RO[key]
    return "Necunoscut"


def find_json_ld_blocks(html):
    blocks = []
    position = html.find(LD_START)
    while position != -1:
        html = html[position:]
        start = html.find(">") + 1
        end = html.find(SCRIPT_END)
        blocks.append(html[start:end])
        html = html[end:]
        position = html.find(LD_START)
    return blocks


def find_products(html):
    products = []
    for block in find_json_ld_blocks(html):
        try:
            data = json.loads(block)
        except ValueError:
            continue
        if type(data) != list:
            data = [data]
        for item in data:
            if type(item) == dict and "@type" in item and item["@type"] == "Product":
                products.append(item)
    return products


class Scraper:
    store_name = "Generic"

    def __init__(self):
        self.error = ""
        self.page_title = ""

    def fetch_html(self, url):
        try:
            r = requests.get(url, headers=HEADERS, timeout=15)
        except:
            self.error = "nu s-a putut accesa pagina"
            return None
        if r.status_code != 200:
            self.error = f"serverul a raspuns cu codul {r.status_code}"
            return None
        return r.text

    def choose_offer(self, product, url):
        if "offers" not in product:
            return None
        offers = product["offers"]
        if type(offers) == list:
            if len(offers) == 0:
                return None
            return offers[0]
        return offers

    def get_offer(self, perfume_name, url):
        html = self.fetch_html(url)
        if html == None:
            return None

        soup = BeautifulSoup(html, "html.parser")
        if soup.title != None:
            self.page_title = soup.title.string

        products = find_products(html)
        if len(products) == 0:
            self.error = "pagina nu contine date de produs (JSON-LD)"
            return None

        offer = self.choose_offer(products[0], url)
        if offer == None:
            self.error = "produsul nu are nicio oferta de pret"
            return None

        price = None
        if "price" in offer:
            price = parse_price(offer["price"])
        elif "lowPrice" in offer:
            price = parse_price(offer["lowPrice"])

        availability = "Necunoscut"
        if "availability" in offer:
            availability = parse_availability(offer["availability"])

        return Offer(perfume_name, self.store_name, price, availability, url)


class NotinoScraper(Scraper):
    store_name = "Notino"

    def choose_offer(self, product, url):
        offers = product["offers"]
        position = url.find("/p-")
        if type(offers) == list and position != -1:
            code = url[position:]
            code = code.replace("/", "")
            for offer in offers:
                if "url" in offer and code in offer["url"]:
                    return offer
        return super().choose_offer(product, url)


class DouglasScraper(Scraper):
    store_name = "Douglas"


class DemoScraper(Scraper):

    last_prices = {}

    def __init__(self, store_name):
        super().__init__()
        self.store_name = store_name

    def fetch_html(self, url):
        try:
            with open("demo/pages/" + url, encoding="utf-8") as f:
                lines = f.readlines()
        except FileNotFoundError:
            self.error = f"fisierul demo {url} nu exista"
            return None
        html = ""
        for line in lines:
            html = html + line
        return html

    def get_offer(self, perfume_name, url):
        offer = super().get_offer(perfume_name, url)
        if offer == None:
            return None

        previous = offer.price
        if url in DemoScraper.last_prices:
            previous = DemoScraper.last_prices[url]
        change = rd.randrange(-3, 4)
        offer.price = int(previous * (100 + change)) / 100
        DemoScraper.last_prices[url] = offer.price

        if rd.randrange(100) < 8:
            offer.availability = "Stoc epuizat"
        return offer


SCRAPERS = {
    "Notino": NotinoScraper,
    "Douglas": DouglasScraper,
}


def get_scraper(store, demo=False):
    if demo:
        return DemoScraper(store)
    if store in SCRAPERS:
        return SCRAPERS[store]()
    return Scraper()
