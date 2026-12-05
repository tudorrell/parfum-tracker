# Parfum Tracker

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

## Adaugarea unui parfum

Optiunea **5** din meniu: scrii numele, apoi magazinul si link-ul paginii produsului.
Ai grija ca link-urile sa fie pentru **aceeasi varianta** (ex. 100 ml EDT) la toate
magazinele, altfel comparatia nu e corecta.

## Limitari

- Unele site-uri pot bloca cererile automate (cod 403). Aplicatia afiseaza eroarea
  si merge mai departe cu celelalte magazine. Pentru prezentare foloseste modul demo.
- Programul face o pauza de 1 secunda intre cereri, ca sa nu incarce serverele.

## Autor

Tudor Lungu
