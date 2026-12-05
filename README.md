# Parfum Tracker 🧴

Aplicatie Python care urmareste preturile la parfumuri in mai multe magazine online
(Notino, Douglas, ...) si arata:

- **pretul actual si disponibilitatea** (in stoc / stoc epuizat / stoc limitat)
- **unde e cel mai ieftin si unde e cel mai scump** + cat economisesti
- **cu cat s-a scumpit sau ieftinit** fiecare parfum fata de prima citire
- **grafic cu istoricul pretului** (matplotlib)
- **monitorizare automata** la un interval ales

## Instalare si rulare

Cel mai simplu: dublu-click pe **PORNESTE_DEMO.bat** (demo) sau **PORNESTE.bat** (preturi reale).
Prima data instaleaza automat bibliotecile.

Manual, din folderul proiectului:

```bash
pip install -r requirements.txt
python main.py --demo    # mod demo: pagini salvate local, merge si fara internet
python main.py           # mod real: citeste preturile de pe site-uri
```

In modul demo, optiunea **9** genereaza 14 citiri, ca sa ai imediat ce arata
la optiunile 2, 3 si 4. Preturile din demo sunt simulate.

## Cum functioneaza scraping-ul

Magazinele pun in pagina fiecarui produs un bloc `<script type="application/ld+json">`
cu date standard **schema.org/Product** (pret, moneda, disponibilitate).
Aplicatia descarca pagina cu `requests.get`, gaseste blocul cu `find` si slicing,
il transforma in dictionar cu `json.loads` si citeste pretul. Titlul paginii il
citeste cu `BeautifulSoup` (`soup.title.string`).

## Structura proiectului

```
parfum-tracker/
├── main.py                 meniul aplicatiei
├── products.json           parfumurile urmarite + link-urile lor
├── PORNESTE.bat / PORNESTE_DEMO.bat
├── requirements.txt
├── tracker/
│   ├── models.py           clasele Offer si Perfume
│   ├── scraper.py          descarcarea paginilor si extragerea pretului
│   ├── storage.py          salvare JSON + export CSV
│   ├── analysis.py         cel mai ieftin / scump, scumpiri si ieftiniri
│   └── charts.py           grafic matplotlib
└── demo/                   pagini HTML salvate + lista demo
```

## Ce din curs folosim (si doar atat)

| Curs | Unde apare |
|---|---|
| 1 – Bazele | `if/elif/else`, `for`, `while`, `break`, `continue`, `range`, `input`, `print`, f-strings, conversii `int/float/str`, `type()`, operatii pe string-uri (`in`, `find`, `replace`, `lower`, slicing), liste, tupluri, dictionare (`keys/values/items`), list comprehension, `sorted` |
| 3 – OOP | clase, `__init__`, `self`, metode, atribute statice, `__str__`, `__eq__`, `__lt__` (pentru `sorted`), mostenire, suprascriere, `super()` |
| 4 – Module | pachetul `tracker/`, `import / from / as`, `__name__ == "__main__"`, `sys.argv`, `random.randrange`, `time.sleep`, `matplotlib` (`plot`, `legend`, `savefig`, `show`), fisiere cu `open`, `readlines`, `writelines`, `with`, `strip` |
| 5 – Web scraping | `requests.get`, `status_code`, `.text`, `BeautifulSoup`, `soup.title.string`, `json.loads/dumps`, `csv.writer`, `writerow` |
| NetAcad PE1 | functii, `return`, parametri impliciti, `try/except` (`ValueError`, `FileNotFoundError`) |

## Adaugarea unui parfum

Optiunea **5** din meniu: scrii numele, apoi magazinul si link-ul paginii produsului.
Ai grija ca link-urile sa fie pentru **aceeasi varianta** (ex. 100 ml EDT) la toate
magazinele, altfel comparatia nu e corecta.

## Limitari

- Unele site-uri pot bloca cererile automate (cod 403). Aplicatia afiseaza eroarea
  si merge mai departe cu celelalte magazine. Pentru prezentare foloseste modul demo.
- Facem o pauza de 1 secunda intre cereri, ca sa nu incarcam serverele.

## Echipa

| Membru | Partea din proiect / prezentare |
|---|---|
| ... | scraper (`scraper.py`) |
| ... | modele + salvare date (`models.py`, `storage.py`) |
| ... | analiza + grafic (`analysis.py`, `charts.py`) |
| ... | meniul + demo (`main.py`) |
