# Wspomaganie decyzji – projekty (OKNO PW, 2026/27)

Każdy projekt ma swój folder z plikiem README: treść zadania, potrzebna teoria z przedmiotu,
rozwiązanie punkt po punkcie i instrukcja uruchomienia. Nie trzeba zaglądać do oryginalnych PDF-ów z zadaniami.

| projekt | temat | start |
|---|---|---|
| 1 | Pasze: ile kupić dwóch koncentratów, żeby było dużo energii i jak najtaniej (model dwukryterialny, średnia ważona vs maksymin) | [`projekt1/README.md`](projekt1/README.md) |

Narzędzia: Python 3 i darmowy solwer GLPK (ok. 1–2,5 MB), bez kont i licencji.

```bash
sudo dnf install glpk-utils     # Fedora
sudo apt install glpk-utils     # Ubuntu/Debian
brew install glpk               # macOS
# Nix / Home Manager: dodaj `glpk` do home.packages
```
