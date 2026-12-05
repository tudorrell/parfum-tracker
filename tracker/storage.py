import csv
import json

from tracker.models import offer_from_list, perfume_from_dict

CSV_HEADER = ["citire", "parfum", "magazin", "pret", "disponibilitate", "link"]


def read_json(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        return default
    text = ""
    for line in lines:
        text = text + line
    return json.loads(text)


def write_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        f.writelines(json.dumps(data))


def load_perfumes(path):
    return [perfume_from_dict(item) for item in read_json(path, [])]


def save_perfumes(path, perfumes):
    write_json(path, [p.to_dict() for p in perfumes])


def load_history(path):
    return [offer_from_list(row) for row in read_json(path, [])]


def save_history(path, offers):
    write_json(path, [o.to_list() for o in offers])


def export_csv(path, offers):
    file = open(path, "w", newline="", encoding="utf-8")
    writer = csv.writer(file)
    writer.writerow(CSV_HEADER)
    for offer in offers:
        writer.writerow(offer.to_list())
    file.close()
