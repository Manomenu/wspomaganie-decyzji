# ==============================================================
#  WD Projekt 1 - mieszanie koncentratow paszowych K1, K2
#  Model dwukryterialny + skalaryzacje (wyklad 6)
#  Skladnia AMPL; plik czytany takze przez GLPK (GNU MathProg).
# ==============================================================

set K;                       # koncentraty
set S;                       # skladniki odzywcze

param a {S, K} >= 0;         # zawartosc skladnika s w 1 kg koncentratu k
param bmin {S} >= 0;         # wymagany minimalny dodatek skladnika s
param e {K} >= 0;            # wartosc energetyczna 1 kg [kcal]
param c {K} >= 0;            # cena 1 kg [zl]
param B >= 0;                # dzienny limit wydatkow [zl]

# --- parametry sterujace skalaryzacja --------------------------
# tryb: 1 = max f1, 2 = max f2 (pojedyncze oceny, (6.2)),
#       3 = srednia wazona (6.3), 4 = maksymin wazony (regularyzowany)
param tryb integer default 3;
param w1 >= 0 default 0.5;   # waga oceny f1 (energia)
param w2 >= 0 default 0.5;   # waga oceny f2 (oszczednosc)
# funkcje osiagniecia s_i(y_i) = w_i * (y_i - yd_i) / r_i  (wyklad 6.2, 7.2)
# yd = 0, r = 1  -> oceny w oryginalnych jednostkach
# yd = nadir, r = utopia - nadir -> oceny znormalizowane
param yd1 default 0;  param r1 > 0 default 1;
param yd2 default 0;  param r2 > 0 default 1;
param eps >= 0 default 0.00005;   # eps = rho/m, rho = 1e-4, m = 2 (wyklad 6.3)
# dolne ograniczenia ocen - drugi poziom zadania leksykograficznego
param lo1 default -1e9;
param lo2 default -1e9;

# --- zmienne decyzyjne -----------------------------------------
var x {K} >= 0;              # dzienny zakup koncentratu k [kg]
var f1;                      # ocena 1: energia [kcal]
var f2;                      # ocena 2: oszczednosc [zl]
var z;                       # zmienna pomocnicza maksyminu

# --- zbior dopuszczalny Q --------------------------------------
s.t. Skladnik {s in S}: sum {k in K} a[s,k] * x[k] >= bmin[s];
s.t. Budzet:            sum {k in K} c[k] * x[k] <= B;

# --- definicje ocen --------------------------------------------
s.t. DefF1: f1 = sum {k in K} e[k] * x[k];
s.t. DefF2: f2 = B - sum {k in K} c[k] * x[k];

# --- liniowa postac maksyminu: z <= s_i(f_i(x)) ------------------
s.t. MM1: z <= w1 * (f1 - yd1) / r1;
s.t. MM2: z <= w2 * (f2 - yd2) / r2;

# --- poziomy leksykograficzne (podejscie sekwencyjne, wyklad 6.1)
s.t. Lex1: f1 >= lo1;
s.t. Lex2: f2 >= lo2;

# --- funkcja celu skalaryzacji ---------------------------------
maximize Cel:
    if tryb = 1 then f1
    else if tryb = 2 then f2
    else if tryb = 3 then w1 * (f1 - yd1) / r1 + w2 * (f2 - yd2) / r2
    else z + eps * ( w1 * (f1 - yd1) / r1 + w2 * (f2 - yd2) / r2 );
