AVAILABILITY_RO = {
    "InStock": "In stoc",
    "OutOfStock": "Stoc epuizat",
    "SoldOut": "Stoc epuizat",
    "LimitedAvailability": "Stoc limitat",
    "PreOrder": "Precomanda",
    "BackOrder": "La comanda",
    "Discontinued": "Nu se mai fabrica",
}


class Offer:
    def __init__(self, perfume, store, price, availability="Necunoscut", url="", reading=0):
        self.perfume = perfume
        self.store = store
        self.price = price
        self.availability = availability
        self.url = url
        self.reading = reading

    def is_in_stock(self):
        return self.availability == "In stoc" or self.availability == "Stoc limitat"

    def to_list(self):
        return [self.reading, self.perfume, self.store, self.price, self.availability, self.url]

    def __str__(self):
        if self.price == None:
            price = "pret indisponibil"
        else:
            price = str(self.price) + " RON"
        return f"{self.store} | {price} | {self.availability}"

    def __lt__(self, other):
        if self.price == None:
            return False
        if other.price == None:
            return True
        return self.price < other.price

    def __eq__(self, other):
        if type(other) != Offer:
            return False
        return self.perfume == other.perfume and self.store == other.store and self.price == other.price


class Perfume:
    def __init__(self, name, links):
        self.name = name
        self.links = links

    def add_link(self, store, url):
        self.links[store] = url

    def to_dict(self):
        return {"name": self.name, "links": self.links}

    def __str__(self):
        stores = ""
        for store in self.links.keys():
            stores = stores + store + " "
        return f"{self.name} ( {stores})"


def offer_from_list(data):
    return Offer(data[1], data[2], data[3], data[4], data[5], data[0])


def perfume_from_dict(data):
    return Perfume(data["name"], data["links"])
