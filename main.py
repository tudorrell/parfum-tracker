import sys
import time

from tracker import analysis, charts, storage
from tracker.models import Perfume
from tracker.scraper import get_scraper, SCRAPERS

DEMO = "--demo" in sys.argv

if DEMO:
    PRODUCTS_FILE = "demo/products_demo.json"
    HISTORY_FILE = "demo/history_demo.json"
else:
    PRODUCTS_FILE = "products.json"
    HISTORY_FILE = "history.json"


def check_prices(perfumes, show=True):
    history = storage.load_history(HISTORY_FILE)
    reading = 1
    if len(history) > 0:
        reading = history[-1].reading + 1

    count = 0
    for perfume in perfumes:
        if show:
            print("\n" + perfume.name)
        for store, url in perfume.links.items():
            scraper = get_scraper(store, DEMO)
            offer = scraper.get_offer(perfume.name, url)
            if offer == None:
                if show:
                    print("   ", store, "| EROARE:", scraper.error)
            else:
                offer.reading = reading
                history.append(offer)
                count += 1
                if show:
                    print("   ", offer, "   [pagina:", scraper.page_title, "]")
            if not DEMO:
                time.sleep(1)

    storage.save_history(HISTORY_FILE, history)
    if show:
        print(f"\nCitirea nr. {reading}: am salvat {count} preturi.")


def report_cheapest():
    history = storage.load_history(HISTORY_FILE)
    if len(history) == 0:
        print("Istoricul e gol. Alege intai optiunea 1.")
        return
    for perfume, offers in analysis.latest_offers(history).items():
        print(f"\n=== {perfume} ===")
        for offer in sorted(offers):
            print("   ", offer)
        cheapest, expensive, diff = analysis.compare_stores(offers)
        if cheapest == None:
            print("    -> Nu e in stoc nicaieri momentan.")
        else:
            print(f"    -> Cel mai ieftin: {cheapest.store} ({cheapest.price} RON)")
            print(f"    -> Cel mai scump:  {expensive.store} ({expensive.price} RON)")
            print(f"    -> Economisesti {diff} RON daca il iei de la {cheapest.store}")


def report_changes():
    history = storage.load_history(HISTORY_FILE)
    changes = analysis.price_changes(history)
    if len(changes) == 0:
        print("Istoricul e gol. Alege intai optiunea 1.")
        return
    print("\nParfum | Magazin | Primul pret | Ultimul pret | Diferenta | %")
    print("-" * 70)
    for percent, perfume, store, first, last, diff in changes:
        if diff > 0:
            trend = "SCUMPIT"
            sign = "+"
        elif diff < 0:
            trend = "IEFTINIT"
            sign = ""
        else:
            trend = "LA FEL"
            sign = ""
        print(f"{perfume} | {store} | {first} | {last} | {sign}{diff} RON | {sign}{percent}%  {trend}")


def show_chart(perfumes):
    history = storage.load_history(HISTORY_FILE)
    perfume = pick_perfume(perfumes)
    if perfume == None:
        return
    file_name = "grafic_" + perfume.name.replace(" ", "_") + ".png"
    if charts.plot_history(history, perfume.name, file_name):
        print("Grafic salvat in", file_name)
    else:
        print("Nu exista date pentru acest parfum.")


def add_perfume(perfumes):
    name = input("Numele parfumului (ex: Dior Sauvage EDT 100ml): ").strip()
    if name == "":
        return

    perfume = None
    for p in perfumes:
        if p.name.lower() == name.lower():
            perfume = p
            break
    if perfume == None:
        perfume = Perfume(name, {})
        perfumes.append(perfume)

    print("Magazine cunoscute:", list(SCRAPERS.keys()), "(sau scrie alt nume)")
    while True:
        store = input("Magazin (Enter pentru a termina): ").strip()
        if store == "":
            break
        url = input(f"Link-ul produsului pe {store}: ").strip()
        perfume.add_link(store, url)

    storage.save_perfumes(PRODUCTS_FILE, perfumes)
    print("Salvat:", perfume)


def monitor(perfumes):
    try:
        rounds = int(input("Cate verificari sa fac? "))
        seconds = int(input("La cate secunde una de alta? "))
    except ValueError:
        print("Trebuie sa scrii un numar intreg.")
        return
    for i in range(rounds):
        print(f"\n--- Verificarea {i + 1} din {rounds} ---")
        check_prices(perfumes)
        if i < rounds - 1:
            time.sleep(seconds)
    print("Monitorizare terminata.")


def export_history():
    history = storage.load_history(HISTORY_FILE)
    file_name = HISTORY_FILE.replace(".json", ".csv")
    storage.export_csv(file_name, history)
    print(f"Am exportat {len(history)} randuri in {file_name} (se deschide in Excel).")


def generate_demo_history(perfumes, days=14):
    for i in range(days):
        check_prices(perfumes, show=False)
    print(f"Am generat {days} citiri demo.")


def pick_perfume(perfumes):
    for i in range(len(perfumes)):
        print(f"  {i + 1}. {perfumes[i].name}")
    try:
        index = int(input("Alege numarul: ")) - 1
    except ValueError:
        print("Trebuie sa scrii un numar.")
        return None
    if index < 0 or index >= len(perfumes):
        print("Nu exista parfumul cu numarul asta.")
        return None
    return perfumes[index]


def print_menu():
    print("\n" + "=" * 44)
    if DEMO:
        print("  PARFUM TRACKER  [MOD DEMO]")
    else:
        print("  PARFUM TRACKER")
    print("=" * 44)
    print("  1. Verifica preturile acum")
    print("  2. Unde e cel mai ieftin / cel mai scump")
    print("  3. Scumpiri si ieftiniri")
    print("  4. Grafic cu istoricul unui parfum")
    print("  5. Adauga parfum / link")
    print("  6. Lista parfumurilor urmarite")
    print("  7. Monitorizare automata")
    print("  8. Exporta istoricul in CSV (Excel)")
    if DEMO:
        print("  9. Genereaza istoric demo (14 citiri)")
    print("  0. Iesire")


def main():
    perfumes = storage.load_perfumes(PRODUCTS_FILE)

    while True:
        print_menu()
        choice = input("> ").strip()
        if choice == "1":
            check_prices(perfumes)
        elif choice == "2":
            report_cheapest()
        elif choice == "3":
            report_changes()
        elif choice == "4":
            show_chart(perfumes)
        elif choice == "5":
            add_perfume(perfumes)
        elif choice == "6":
            for p in perfumes:
                print("  -", p)
        elif choice == "7":
            monitor(perfumes)
        elif choice == "8":
            export_history()
        elif choice == "9" and DEMO:
            generate_demo_history(perfumes)
        elif choice == "0":
            print("La revedere!")
            break
        else:
            print("Optiune invalida.")


if __name__ == "__main__":
    main()
