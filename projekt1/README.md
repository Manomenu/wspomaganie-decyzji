# Projekt 1: pasze – zadanie i rozwiązanie w jednym miejscu

Ten plik zastępuje treść zadania (PDF „WD: Projekt 1”) i jest ściągą z przedmiotu w zakresie potrzebnym do projektu.
Czytasz go od góry: najpierw o co chodzi w przedmiocie, potem zadanie, potem odpowiedź na każdy punkt.
Pełne wyprowadzenia, tabele i wykresy są w raporcie: źródło [`raport/raport.tex`](raport/raport.tex), PDF budujesz lokalnie (krok 6 niżej).

---

## 1. Przedmiot w pigułce: czego dotyczy „wspomaganie decyzji”

Często chcemy naraz kilku rzeczy, które się wykluczają: dużo i tanio, szybko i bezpiecznie.
Przedmiot uczy, jak taki problem **zapisać jako model matematyczny** i jak **dać decydentowi rozsądny wybór**,
zamiast udawać, że istnieje jedno „najlepsze” rozwiązanie.

Pojęcia, które wystarczą do tego projektu:

| pojęcie | po ludzku | w tym projekcie |
|---|---|---|
| **zmienne decyzyjne** `x` | to, o czym decydujemy | ile kg K1 i K2 kupić dziennie |
| **zbiór dopuszczalny Q** | wszystkie decyzje zgodne z ograniczeniami | mieszanki spełniające minima i budżet |
| **kryteria (oceny)** `f1, f2` | to, co chcemy maksymalizować | energia i oszczędność |
| **zbiór ocen osiągalnych A** | decyzje widziane jako pary ocen | punkty (kcal, zł) |
| **dominacja** | B jest lepsze od A w jednym kryterium i nie gorsze w drugim | (800; 450) dominuje (600; 450) |
| **rozwiązanie efektywne** (Pareto) | nie da się nic poprawić bez pogorszenia czegoś innego | łamana P2 → P3 → P4 |
| **utopia** | najlepsza wartość każdego kryterium osobno, naraz nieosiągalna | (1466,7 kcal; 450 zł) |
| **nadir** | najgorsza wartość każdego kryterium wśród rozwiązań efektywnych | (800 kcal; 0 zł) |
| **skalaryzacja** | zamiana kilku kryteriów na jedno, żeby solwer mógł to policzyć | średnia ważona albo maksymin |
| **programowanie liniowe (LP)** | wszystko jest liniowe → solwer liczy szybko i dokładnie | cały projekt to LP |

Kluczowa myśl: model **nie wybiera** za decydenta. Wyznacza zbiór uczciwych kompromisów (rozwiązań efektywnych),
a skalaryzacja z wagami to „pokrętło”, którym decydent wybiera punkt z tego zbioru.
Projekt sprawdza, jak dobrze działają dwa takie pokrętła.

---

## 2. Zadanie (treść własnymi słowami, wszystkie dane)

Gospodarstwo ma własną paszę zieloną i mieszalnię. Żeby pasza była pełnowartościowa, trzeba dokupić
**koncentrat** (skoncentrowany dodatek z białkiem, solami mineralnymi, witaminami). Są dwa: K1 i K2.

| na 1 kg | K1 | K2 | dodatek dziennie musi dać |
|---|---:|---:|---:|
| białko [jedn.] | 60 | 50 | ≥ 150 |
| sole mineralne [jedn.] | 24 | 60 | ≥ 120 |
| witaminy [jedn.] | 0 | 10 | ≥ 10 |
| energia | 400 kcal | 200 kcal | jak najwięcej |
| cena | 300 zł | 250 zł | razem ≤ 1200 zł dziennie |

Cele decydenta, oba naraz:
- **maksymalna energia** paszy,
- **maksymalna oszczędność** = 1200 zł − faktyczne wydatki.

Do zrobienia:
1. Model liniowy z dwoma kryteriami.
2. Model ze skalaryzacją średnią ważoną.
3. Analiza wpływu wag na wynik średniej ważonej (dowolny solwer, sugerowany AMPL).
4. Model z maksyminową skalaryzacją ważoną.
5. Analiza wyników maksyminu.
6. Ograniczenia modelu i możliwości jego rozszerzenia.

Raport (PDF) ma zawierać: sformułowanie modelu (zmienne, ograniczenia, funkcje celu),
rozwiązanie z interpretacją i model w postaci dla solwera, oraz dyskusję rozszerzeń i ich skutków obliczeniowych.
Ocenia się wszystkie punkty i jakość raportu.

---

## 3. Rozwiązanie punkt po punkcie

### Punkt 1: model dwukryterialny

Zmienne: `x1, x2 ≥ 0` – kg K1 i K2 dziennie.

```
max { (f1(x), f2(x)) : x ∈ Q }
f1(x) = 400 x1 + 200 x2              energia [kcal]
f2(x) = 1200 − 300 x1 − 250 x2       oszczędność [zł]
Q:  60 x1 + 50 x2 ≥ 150              białko
    24 x1 + 60 x2 ≥ 120              sole
         10 x2 ≥ 10                  witaminy
   300 x1 + 250 x2 ≤ 1200            budżet
```

Narożniki zbioru Q:

| punkt | x1 | x2 | energia | oszczędność | uwagi |
|---|---:|---:|---:|---:|---|
| P1 | 0 | 3 | 600 | 450 | zdominowany przez P2 |
| **P2** | 1,25 | 1,5 | 800 | 450 | najtaniej (efektywny) |
| **P3** | 2,5 | 1 | 1200 | 200 | kompromis (efektywny) |
| **P4** | 3,167 | 1 | 1466,7 | 0 | najwięcej energii (efektywny) |
| P5 | 0 | 4,8 | 960 | 0 | zdominowany |

Rozwiązania efektywne to łamana **P2 → P3 → P4**. Rezygnacja z 1 zł oszczędności daje 1,6 kcal na odcinku P2–P3
i już tylko 1,33 kcal na P3–P4 (malejący zysk).

Pułapka tego modelu: koszt to dokładnie 5 × białko, więc „najtaniej” (750 zł) spełnia cały odcinek P1–P2.
Solwer pytany tylko o oszczędność może zwrócić P1, choć P2 daje 200 kcal więcej za tę samą cenę.
Dlatego utopię i nadir wyznaczono **leksykograficznie**: najpierw jedno kryterium, potem drugie przy zachowaniu pierwszego.

### Punkt 2: średnia ważona

```
max  w1·f1(x) + w2·f2(x)    przy x ∈ Q,  w1, w2 > 0,  w1 + w2 = 1
```

Kcal i zł mają różne skale, więc jest też wariant **znormalizowany**: każdą ocenę przeliczamy na ułamek drogi
od nadiru do utopii (0 = najgorzej, 1 = najlepiej), dopiero potem ważymy.

### Punkt 3: co wychodzi przy różnych wagach

| w1 (waga energii) | oceny oryginalne | po normalizacji |
|---|---|---|
| 0 | P1 (600; 450) – zdominowany! | P1 |
| 0,05 – 0,38 | P2 (800; 450) | P2 |
| 0,39 – 0,42 | P3 (1200; 200) | P2 |
| 0,43 – 0,48 | P4 (1466,7; 0) | P2 |
| 0,49 – 0,52 | P4 | P3 |
| 0,53 – 1 | P4 | P4 |

Wnioski:
- Solwer daje **tylko narożniki** P2, P3, P4. Wynik **skacze**: progi to 5/13 ≈ 0,385 i 3/7 ≈ 0,429
  (po normalizacji 25/52 i 10/19). Kompromisów ze środka odcinków nie da się w praktyce uzyskać.
- Przy równych wagach bez normalizacji wygrywa skrajność P4, bo liczby w kcal są większe niż w zł.
  Normalizacja daje wtedy kompromis P3.
- Waga równa 0 jest zakazana: daje rozwiązanie zdominowane.

### Punkt 4: maksymin ważony

Idea: zamiast sumować, **podciągamy najsłabsze kryterium**.

```
max  min( w1·f1(x), w2·f2(x) )
```

Minimum nie jest liniowe, więc zapisujemy je z pomocniczą zmienną `z`, plus mały składnik ε (regularyzacja):

```
max  z + ε·(w1·f1 + w2·f2)
     z ≤ w1·f1(x),   z ≤ w2·f2(x),   x ∈ Q
```

Dalej jest to zwykłe LP: jedna zmienna i dwie nierówności więcej. Składnik ε (tu 0,00005) rozstrzyga remisy
na korzyść rozwiązania efektywnego. Liczymy też wariant znormalizowany.

### Punkt 5: co wychodzi w maksyminie

| w1 | po normalizacji: x1, x2 | energia | oszczędność |
|---:|---|---:|---:|
| 0,1 | 3,015; 1,000 | 1406 | 46 |
| 0,3 | 2,703; 1,000 | 1281 | 139 |
| **0,5** | **2,332; 1,067** | **1146** | **234** |
| 0,7 | 1,889; 1,244 | 1005 | 322 |
| 0,9 | 1,460; 1,416 | 867 | 408 |

Wnioski:
- Wynik przesuwa się **płynnie** po całej linii efektywnej, także pomiędzy narożnikami.
- **Wagi działają odwrotnie** niż w średniej ważonej: większe `w1` daje więcej oszczędności.
  Twierdzenie 6.1 z wykładu: żeby trafić w wybrany punkt, bierzemy wagi odwrotnie proporcjonalne do jego ocen.
  Sprawdzone: dla punktu (1000 kcal; 325 zł) wagi w1 = 0,7065 dają dokładnie ten punkt, a średnia ważona z tymi samymi wagami daje P4.
- **Bez ε** solwer zwracał mieszanki gorsze, np. (600; 450) zamiast (800; 450). Regularyzacja jest potrzebna.
- Skrajny punkt P4 (oszczędność 0) nie jest osiągany, bo minimum wynosi tam 0.
  Można do niego tylko dojść w granicy przy w1 → 0.

**Rekomendacja:** przy równym traktowaniu znormalizowanych kryteriów kupować dziennie **2,33 kg K1 i 1,07 kg K2**,
co daje 1146 kcal przy wydatkach 966 zł (oszczędność 234 zł). Każde kryterium osiąga wtedy ok. 52% drogi od nadiru do utopii.

### Punkt 6: ograniczenia i rozszerzenia

| czego model nie uwzględnia | jak rozszerzyć | co to robi z obliczeniami |
|---|---|---|
| tylko 2 koncentraty, 3 składniki | więcej koncentratów i składników (model już ma zbiory) | dalej LP, rośnie liniowo |
| nadmiar składnika bywa szkodliwy | górne limity składników | dalej LP, Q może się zmniejszyć lub zniknąć |
| zakup w workach (np. 25 kg) | zmienne całkowite | zadanie całkowitoliczbowe, trudniejsze; średnia ważona gubi część kompromisów, maksymin nie |
| koszt dostawy, minimalne zamówienie | zmienne 0–1 | model mieszany 0–1, trudniejszy |
| rabaty, malejąca korzyść z energii | funkcje przedziałami liniowe | wypukłe – dalej LP; niewypukłe – zmienne binarne |
| ceny i skład znane dokładnie | scenariusze (np. maksymin po scenariuszach) | rozmiar rośnie z liczbą scenariuszy, dalej LP |
| tylko jeden dzień | model wielookresowy z magazynem | LP proporcjonalnie większe |
| tylko 2 kryteria | np. białko ponad minimum, ślad węglowy | brak analizy graficznej; lepsza interaktywna metoda punktu odniesienia |

### Podsumowanie w trzech zdaniach

Zadanie to dwukryterialne LP z wyraźnym konfliktem: każda złotówka oszczędności kosztuje 1,33–1,6 kcal.
Średnia ważona umie wskazać tylko trzy narożniki i jest wrażliwa na skale.
Maksymin ważony z regularyzacją i normalizacją pozwala płynnie wybrać dowolny kompromis i dlatego jest rekomendowany.

---

## 4. Jak używać projektu

### Krok 1: zainstaluj GLPK (jednorazowo)

Potrzebujesz Pythona 3 (jest w każdym Linuksie i macOS) i darmowego solwera GLPK, czyli małego programu
z linii poleceń (ok. 1–2,5 MB, bez konta, licencji ani usług w tle). Wybierz swój system:

```bash
sudo dnf install glpk-utils     # Fedora
sudo apt install glpk-utils     # Ubuntu/Debian
brew install glpk               # macOS
# Nix / Home Manager: dopisz `glpk` do home.packages i zastosuj konfigurację
```

Sprawdzenie: `glpsol --version` powinno wypisać `GLPSOL--GLPK LP/MIP Solver 5.0` (lub nowszy).

### Krok 2: pobierz projekt

```bash
git clone https://github.com/Manomenu/wspomaganie-decyzji.git
cd wspomaganie-decyzji/projekt1/glpk
```

### Krok 3: policz jedną decyzję dla wybranych wag (`rozwiaz.py`)

To najwygodniejszy sposób, żeby „pokręcić” wagami i zobaczyć, jak zmienia się decyzja.

```
python3 rozwiaz.py METODA [W1] [--norm] [--bez-eps]
```

| argument | znaczenie |
|---|---|
| `METODA` | `wazona` (średnia ważona), `maksymin` (maksymin ważony), `f1` (sama energia), `f2` (sama oszczędność) |
| `W1` | waga energii od 0 do 1 (domyślnie 0,5); waga oszczędności to automatycznie `1 − W1` |
| `--norm` | oceny znormalizowane: kcal i zł przeliczone na ułamek drogi od nadiru do utopii |
| `--bez-eps` | maksymin bez regularyzacji (żeby zobaczyć, po co ona jest) |

Przykład i jak czytać wynik:

```
$ python3 rozwiaz.py maksymin 0.5 --norm
K1 = 2.332 kg, K2 = 1.067 kg
energia f1 = 1146.2 kcal, oszczednosc f2 = 233.7 zl (wydatki 966.3 zl)
```

Pierwsza linia to decyzja (ile kupić dziennie), druga to jej oceny: energia paszy i ile złotych z limitu 1200 zł zostaje.

Gotowe eksperymenty z raportu:

```bash
python3 rozwiaz.py wazona 0.38             # 800 kcal...
python3 rozwiaz.py wazona 0.39             # ...a teraz 1200 kcal: wynik skacze na progu 5/13
python3 rozwiaz.py wazona 0.5              # bez normalizacji równe wagi dają skrajność 1466,7 kcal
python3 rozwiaz.py wazona 0.5 --norm       # po normalizacji równe wagi dają kompromis 1200 kcal
python3 rozwiaz.py wazona 0                # waga 0: mieszanka zdominowana (600 kcal)
python3 rozwiaz.py maksymin 0.5 --norm     # rekomendacja: 1146 kcal / 234 zł
python3 rozwiaz.py maksymin 0.7 --norm     # większe W1 = WIĘCEJ oszczędności (wagi działają odwrotnie)
python3 rozwiaz.py maksymin 0.6 --bez-eps  # bez regularyzacji: znowu 600 kcal
python3 rozwiaz.py maksymin 0.7065 --norm  # trafia dokładnie w (1000 kcal; 325 zł), tw. 6.1
```

### Krok 4: odtwórz całą analizę z raportu (`uruchom_glpk.py`)

```bash
python3 uruchom_glpk.py
```

Skrypt kilkaset razy uruchamia GLPK na tym samym modelu z różnymi wagami (siatka co 0,05 plus punkty wokół progów),
wypisuje każdy wynik na ekran i zapisuje wszystko do `wyniki.csv`. Z tego pliku pochodzą tabele i wykresy raportu.
Trwa kilka sekund.

### Krok 5 (opcjonalnie): model bezpośrednio w GLPK

Model i dane są w składni AMPL, którą GLPK też czyta:

```bash
cd ../ampl
glpsol -m pasze.mod -d pasze.dat -o wynik.txt   # domyślnie średnia ważona, w1 = w2 = 0,5
```

W `wynik.txt` szukaj linii `Objective` i `x[K1]`, `x[K2]`. Żeby zmienić wariant bez edycji modelu, dopisz własny
plik z parametrami, np. `moje.dat`:

```
param tryb := 4;     # 1 = max energia, 2 = max oszczędność, 3 = średnia ważona, 4 = maksymin
param w1 := 0.5;
param w2 := 0.5;
end;
```

i uruchom `glpsol -m pasze.mod -d pasze.dat -d moje.dat -o wynik.txt`. Kto ma AMPL, może uruchomić `pasze.run`
(pętla po wagach).

### Krok 6 (opcjonalnie): wykresy i PDF raportu

```bash
cd ../..                                   # katalog główny repo
pip install matplotlib                     # tylko do wykresów
python3 projekt1/wykresy/wykresy.py projekt1/raport/fig projekt1/glpk/wyniki.csv
cd projekt1/raport && pdflatex raport.tex && pdflatex raport.tex   # wymaga LaTeX-a (np. TeX Live)
```

PDF raportu nie jest trzymany w repozytorium: budujesz go lokalnie z `raport.tex`. Wykresy (`raport/fig/*.pdf`) są w repo, więc ich odtwarzanie jest potrzebne tylko po zmianie modelu lub danych.

### Zmiana danych zadania

Wszystkie liczby z treści (składniki, ceny, budżet, minima) są w `ampl/pasze.dat`. Po zmianie uruchom znowu
`uruchom_glpk.py`. Uwaga: `rozwiaz.py --norm` ma wpisane na stałe utopię i nadir dla oryginalnych danych
(linia `U1, U2, N1, N2` na górze pliku); po zmianie danych przepisz je z wyniku `uruchom_glpk.py` (linia `utopia=... nadir=...`).

### Odinstalowanie GLPK

`sudo dnf remove glpk-utils` (Fedora), `sudo apt remove --autoremove glpk-utils` (Ubuntu),
`brew uninstall glpk` (macOS) albo usuń `glpk` z home.packages (Nix).

## 5. Pliki

| plik | co to jest |
|---|---|
| [`raport/raport.tex`](raport/raport.tex) | raport do oddania (PDF budujesz lokalnie: `cd projekt1/raport && pdflatex raport.tex`; wykresy w `raport/fig/`) |
| `ampl/pasze.mod`, `ampl/pasze.dat` | model i dane w składni AMPL, czytane też przez GLPK |
| `ampl/pasze.run` | pętla po wagach dla AMPL |
| `glpk/rozwiaz.py` | jedna decyzja dla wybranych wag (krok 3) |
| `glpk/uruchom_glpk.py` | pełna analiza, zapisuje `glpk/wyniki.csv` (krok 4) |
| `glpk/wyniki.csv` | wszystkie wyniki obliczeń użyte w raporcie |
| `wykresy/wykresy.py` | odtwarza wykresy raportu z `wyniki.csv` (krok 6) |

Liczby pochodzą z GLPK 5.0 i zostały sprawdzone solwerem HiGHS.
