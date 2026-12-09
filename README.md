# Wspomaganie decyzji – projekty (OKNO PW, 2026/27)

## Projekt 1: dwukryterialny dobór koncentratów paszowych

Model liniowy z dwoma kryteriami (energia paszy, oszczędność) i dwie skalaryzacje z lekcji 6:
średnia ważona oraz maksyminowa skalaryzacja ważona (z regularyzacją, w wersji z ocenami
oryginalnymi i znormalizowanymi utopia–nadir).

| plik | co to jest |
|---|---|
| `projekt1/raport/raport.pdf` | raport do oddania (źródło: `raport.tex`) |
| `projekt1/ampl/pasze.mod`, `pasze.dat` | model i dane w składni AMPL, czytane też przez GLPK |
| `projekt1/ampl/pasze.run` | skrypt analizy wag dla AMPL (opcjonalnie, gdy ktoś ma AMPL) |
| `projekt1/glpk/uruchom_glpk.py` | pełna analiza w darmowym GLPK, zapisuje `wyniki.csv` |
| `projekt1/glpk/rozwiaz.py` | rozwiązanie dla własnych wag, do zabawy |
| `projekt1/wykresy/wykresy.py` | odtwarza wykresy raportu z `wyniki.csv` |

### Jak uruchomić (bez rejestracji, bez licencji)

Wymagania: Python 3 (bez dodatkowych pakietów) i GLPK. GLPK to mały program z linii poleceń:
ok. 1–2,5 MB zależnie od dystrybucji, bez konta, licencji ani usług w tle.

```bash
sudo apt install glpk-utils        # Ubuntu/Debian
sudo dnf install glpk-utils        # Fedora
brew install glpk                  # macOS
# Nix/Home Manager: dopisz `glpk` do home.packages i zastosuj konfigurację
cd projekt1/glpk
python3 uruchom_glpk.py            # cała analiza z raportu -> wyniki.csv
```

Pojedyncze rozwiązanie, bezpośrednio w GLPK:

```bash
cd projekt1/ampl
glpsol -m pasze.mod -d pasze.dat -o wynik.txt   # domyślnie średnia ważona, w1 = w2 = 0,5
```

Odinstalowanie: `sudo apt remove --autoremove glpk-utils` (Fedora: `sudo dnf remove glpk-utils`, macOS: `brew uninstall glpk`, Nix: usuń `glpk` z home.packages).

### Pobaw się wagami

```bash
cd projekt1/glpk
python3 rozwiaz.py wazona 0.40            # średnia ważona, oceny w kcal i zł
python3 rozwiaz.py wazona 0.50 --norm     # po normalizacji utopia–nadir
python3 rozwiaz.py maksymin 0.50 --norm   # maksymin ważony: kompromis 1146 kcal / 234 zł
python3 rozwiaz.py maksymin 0.60 --bez-eps  # bez regularyzacji: solwer zwraca rozwiązanie zdominowane
python3 rozwiaz.py f2                     # max oszczędności bez drugiego poziomu: znowu punkt zdominowany
```

Co sprawdzić samemu:
1. Średnia ważona: przesuwaj `w1` od 0,05 do 0,95. Wynik skacze między trzema mieszankami,
   a progi to 5/13 i 3/7 (po normalizacji 25/52 i 10/19).
2. Maksymin: ten sam ruch wag przesuwa wynik płynnie. Większe `w1` daje **więcej oszczędności**,
   bo wagi maksyminu są odwrotnie proporcjonalne do ocen (twierdzenie 6.1).
3. `--bez-eps`: dla `w1 ≥ 0,4` solwer bez regularyzacji zwraca mieszankę gorszą (600 kcal zamiast 800 przy tej samej cenie).

### Wykresy i raport

```bash
pip install matplotlib   # tylko jeśli chcesz odtworzyć wykresy
python3 projekt1/wykresy/wykresy.py projekt1/raport/fig projekt1/glpk/wyniki.csv
cd projekt1/raport && pdflatex raport.tex && pdflatex raport.tex
```

Liczby w raporcie pochodzą z GLPK 5.0 i zostały sprawdzone solwerem HiGHS.
