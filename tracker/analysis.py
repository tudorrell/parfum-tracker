def round2(x):
    return int(x * 100) / 100


def latest_offers(history):
    last = {}
    for offer in history:
        last[(offer.perfume, offer.store)] = offer

    result = {}
    for offer in last.values():
        if offer.perfume not in result:
            result[offer.perfume] = []
        result[offer.perfume].append(offer)
    return result


def compare_stores(offers):
    priced = sorted([o for o in offers if o.price != None and o.is_in_stock()])
    if len(priced) == 0:
        return None, None, 0
    cheapest = priced[0]
    most_expensive = priced[-1]
    return cheapest, most_expensive, round2(most_expensive.price - cheapest.price)


def price_changes(history):
    series = {}
    for offer in history:
        if offer.price != None:
            key = (offer.perfume, offer.store)
            if key not in series:
                series[key] = []
            series[key].append(offer.price)

    changes = []
    for key, prices in series.items():
        first = prices[0]
        last = prices[-1]
        diff = round2(last - first)
        percent = int(diff / first * 1000) / 10
        changes.append((percent, key[0], key[1], first, last, diff))
    return sorted(changes)


def series_for(history, perfume):
    data = {}
    for offer in history:
        if offer.perfume == perfume and offer.price != None:
            if offer.store not in data:
                data[offer.store] = ([], [])
            data[offer.store][0].append(offer.reading)
            data[offer.store][1].append(offer.price)
    return data
