# Wspomaganie decyzji – projekty (OKNO PW, 2026/27)

## Projekt 1: ile kupić dwóch koncentratów, żeby pasza miała dużo energii, a portfel ucierpiał jak najmniej

### O co chodzi w historii

Gospodarstwo ma własną paszę zieloną (trawa, kiszonka). Sama zielonka ma za mało białka, soli mineralnych i witamin, więc dosypuje się do niej **koncentrat**: kupny, skoncentrowany dodatek paszowy, coś jak odżywka białkowa dla krów. Na rynku są dwa, K1 i K2:

| na 1 kg | K1 | K2 | dzienna dawka musi dać |
|---|---:|---:|---:|
| białko | 60 | 50 | ≥ 150 |
| sole mineralne | 24 | 60 | ≥ 120 |
| witaminy | 0 | 10 | ≥ 10 |
| energia | 400 kcal | 200 kcal | jak najwięcej |
| cena | 300 zł | 250 zł | razem ≤ 1200 zł |

- **Energia (kcal)** to wartość energetyczna paszy, czyli ile „paliwa” dostaje zwierzę. Chcemy jej jak najwięcej.
- **Oszczędność** = 1200 zł − to, co faktycznie wydasz. Też chcemy jej jak najwięcej.

K1 jest energetyczny (1,33 kcal za złotówkę), K2 tańszy w przeliczeniu na białko i jako jedyny ma witaminy. Dwa cele się gryzą: więcej energii kosztuje więcej pieniędzy. Nie ma jednej „najlepszej” mieszanki, jest cała linia uczciwych kompromisów. Projekt pokazuje, jak dwie metody z wykładu wybierają punkt z tej linii zależnie od wag.

### Model w jednym ekranie

Zmienne: `x1`, `x2` ≥ 0, kilogramy K1 i K2 dziennie.

```
max { (f1(x), f2(x)) : x ∈ Q }
f1(x) = 400 x1 + 200 x2                (energia)
f2(x) = 1200 − (300 x1 + 250 x2)       (oszczędność)
Q:  60 x1 + 50 x2 ≥ 150   (białko)
    24 x1 + 60 x2 ≥ 120   (sole)
    10 x2 ≥ 10            (witaminy)
    300 x1 + 250 x2 ≤ 1200 (budżet)
```

### Słowniczek (za wykładem)

- **Zbiór dopuszczalny Q**: wszystkie mieszanki spełniające minima i budżet.
- **Zbiór ocen osiągalnych A**: te same mieszanki jako pary (energia, oszczędność).
- **Rozwiązanie efektywne**: nie da się go poprawić w jednym kryterium bez pogorszenia drugiego. Tu jest to łamana P2 (800 kcal; 450 zł) → P3 (1200; 200) → P4 (1466,7; 0).
- **Utopia** (1466,7; 450): najlepsze wartości każdego kryterium osobno, nieosiągalne naraz. **Nadir** (800; 0): najgorsze wartości na linii efektywnej. Służą do normalizacji ocen.

### Dwie metody, dwa zachowania

| | średnia ważona `max w1·f1 + w2·f2` | ważony maksymin `max min(w1·f1, w2·f2)` |
|---|---|---|
| co robi | sumuje oceny z wagami | podciąga najsłabsze kryterium |
| co zwraca solwer | tylko narożniki P2, P3, P4; wynik skacze przy progach wag (5/13 i 3/7) | dowolny punkt linii, płynnie, łącznie z kompromisami |
| znaczenie wagi | większe `w1` = więcej energii | odwrotnie: większe `w1` = więcej oszczędności (wagi ∝ 1/ocena, tw. 6.1) |
| pułapka | `w1 = 0` daje mieszankę zdominowaną (600 kcal za tę samą cenę co 800) | bez małego składnika ε (regularyzacja) też potrafi zwrócić mieszankę zdominowaną |

Wynik: przy równym traktowaniu znormalizowanych kryteriów maksymin wskazuje **2,33 kg K1 + 1,07 kg K2** dziennie, czyli 1146 kcal przy wydatkach 966 zł (oszczędność 234 zł).

Szczegóły, tabele i wykresy są w [`projekt1/raport/raport.pdf`](projekt1/raport/raport.pdf).

## Pliki

| plik | co to jest |
|---|---|
| `projekt1/raport/raport.pdf` | raport (źródło: `raport.tex`) |
| `projekt1/ampl/pasze.mod`, `pasze.dat` | model i dane w składni AMPL, czytane też przez GLPK |
| `projekt1/ampl/pasze.run` | skrypt analizy wag dla AMPL (gdy ktoś ma AMPL) |
| `projekt1/glpk/uruchom_glpk.py` | pełna analiza w darmowym GLPK, zapisuje `wyniki.csv` |
| `projekt1/glpk/rozwiaz.py` | rozwiązanie dla własnych wag, do zabawy |
| `projekt1/wykresy/wykresy.py` | odtwarza wykresy raportu z `wyniki.csv` |

## Jak uruchomić (bez rejestracji, bez licencji)

Wymagania: Python 3 (bez dodatkowych pakietów) i GLPK, mały program z linii poleceń (ok. 1–2,5 MB zależnie od dystrybucji).

```bash
sudo dnf install glpk-utils     # Fedora
sudo apt install glpk-utils     # Ubuntu/Debian
brew install glpk               # macOS
# Nix / Home Manager: dodaj `glpk` do home.packages
```

```bash
cd projekt1/glpk
python3 uruchom_glpk.py          # cała analiza z raportu -> wyniki.csv
```

Bezpośrednio w GLPK: `cd projekt1/ampl && glpsol -m pasze.mod -d pasze.dat -o wynik.txt`.

Odinstalowanie: `sudo dnf remove glpk-utils` / `sudo apt remove --autoremove glpk-utils` / `brew uninstall glpk`.

## Pobaw się wagami

```bash
cd projekt1/glpk
python3 rozwiaz.py wazona 0.38            # 800 kcal...
python3 rozwiaz.py wazona 0.39            # ...a teraz 1200 kcal: próg 5/13
python3 rozwiaz.py wazona 0.5 --norm      # po normalizacji utopia–nadir
python3 rozwiaz.py maksymin 0.5 --norm    # kompromis 1146 kcal / 234 zł
python3 rozwiaz.py maksymin 0.6 --bez-eps # bez regularyzacji: mieszanka zdominowana
python3 rozwiaz.py maksymin 0.7065 --norm # trafia dokładnie w (1000 kcal; 325 zł), tw. 6.1
```

## Wykresy i raport

```bash
pip install matplotlib   # tylko do odtworzenia wykresów
python3 projekt1/wykresy/wykresy.py projekt1/raport/fig projekt1/glpk/wyniki.csv
cd projekt1/raport && pdflatex raport.tex && pdflatex raport.tex
```

Liczby w raporcie pochodzą z GLPK 5.0 i zostały sprawdzone solwerem HiGHS.
