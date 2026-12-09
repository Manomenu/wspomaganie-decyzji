"""Odpowiednik pasze.run dla darmowego GLPK (glpsol, GNU MathProg).
MathProg nie ma petli 'for ... solve', wiec skrypt dla kazdego zestawu
parametrow wywoluje glpsol na tym samym pasze.mod + pasze.dat, dopisujac
do modelu jedynie instrukcje 'solve; printf ...; end;'.
Wyniki zapisuje do wyniki.csv."""
import csv, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
AMPL = os.path.join(HERE, '..', 'ampl')
MOD = open(os.path.join(AMPL, 'pasze.mod')).read()
DAT = os.path.join(AMPL, 'pasze.dat')
TAIL = '\nsolve;\nprintf "WYNIK %.10f %.10f %.10f %.10f %.10f\\n", x["K1"], x["K2"], f1, f2, z;\nend;\n'

def solve(**p):
    with tempfile.TemporaryDirectory() as d:
        m = os.path.join(d, 'm.mod'); r = os.path.join(d, 'r.dat')
        open(m, 'w').write(MOD + TAIL)
        open(r, 'w').write(''.join(f'param {k} := {v};\n' for k, v in p.items()) + 'end;\n')
        out = subprocess.run(['glpsol', '-m', m, '-d', DAT, '-d', r], capture_output=True, text=True).stdout
    line = next((l for l in out.splitlines() if l.startswith('WYNIK')), None)
    if line is None:
        sys.exit('glpsol nie zwrocil wyniku:\n' + out)
    return [float(v) for v in line.split()[1:]]

def main():
    rows = []
    def rec(seria, w1, res, **extra):
        x1, x2, f1, f2, z = res
        rows.append(dict(seria=seria, w1=round(w1, 6), w2=round(1 - w1, 6), x1=x1, x2=x2, f1=f1, f2=f2, z=z, **extra))
        print(f'{seria:14s} w1={w1:7.4f}  x=({x1:7.4f},{x2:7.4f})  f=({f1:9.2f},{f2:8.2f})  z={z:9.4f}')

    # 1. tabela wyplat - podejscie sekwencyjne (zadanie leksykograficzne)
    F1 = solve(tryb=1)[2]
    a = solve(tryb=2, lo1=F1 - 1e-6); rec('lex(f1,f2)', 1, a)
    F2 = solve(tryb=2)[3]
    b = solve(tryb=1, lo2=F2 - 1e-6); rec('lex(f2,f1)', 0, b)
    rec('max f2 (6.2)', 0, solve(tryb=2))   # bez drugiego poziomu
    U1, U2, N1, N2 = a[2], b[3], b[2], a[3]
    print(f'utopia=({U1:.4f},{U2:.4f})  nadir=({N1:.4f},{N2:.4f})')
    norm = dict(yd1=N1, r1=U1 - N1, yd2=N2, r2=U2 - N2)

    grid = [k / 20 for k in range(21)]
    # progi przelaczania wyznaczone analitycznie (rozdz. 3 raportu)
    thr_raw = [5 / 13, 3 / 7]; thr_norm = [25 / 52, 10 / 19]
    for w in grid + [t + d for t in thr_raw for d in (-1e-3, 1e-3)]:
        rec('wazona-surowa', w, solve(tryb=3, w1=w, w2=1 - w))
    for w in grid + [t + d for t in thr_norm for d in (-1e-3, 1e-3)]:
        rec('wazona-norm', w, solve(tryb=3, w1=w, w2=1 - w, **norm))
    for w in grid[1:-1] + [0.36, 0.4, 0.42, 0.45]:
        rec('maksymin-surowy', w, solve(tryb=4, w1=w, w2=1 - w))
        rec('maksymin-bez-eps', w, solve(tryb=4, w1=w, w2=1 - w, eps=0))
    for w in grid[1:-1]:
        rec('maksymin-norm', w, solve(tryb=4, w1=w, w2=1 - w, **norm))

    # Twierdzenie 6.1 / 6.2: dowolny punkt efektywny jako rozwiazanie maksyminu
    for y1, y2 in [(1000, 325), (1333.3333, 100)]:
        s1, s2 = (y1 - N1) / (U1 - N1), (y2 - N2) / (U2 - N2)
        w = (1 / s1) / (1 / s1 + 1 / s2)
        rec('tw6.1-cel', w, solve(tryb=4, w1=w, w2=1 - w, **norm), cel=f'({y1:.1f};{y2:.1f})')
        rec('tw6.1-wazona', w, solve(tryb=3, w1=w, w2=1 - w, **norm), cel=f'({y1:.1f};{y2:.1f})')

    with open(os.path.join(HERE, 'wyniki.csv'), 'w', newline='') as fh:
        keys = ['seria', 'w1', 'w2', 'x1', 'x2', 'f1', 'f2', 'z', 'cel']
        wr = csv.DictWriter(fh, keys); wr.writeheader(); wr.writerows(rows)


if __name__ == '__main__':
    main()
