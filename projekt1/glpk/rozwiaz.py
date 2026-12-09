"""Rozwiaz model dla wlasnych wag i zobacz wynik.
Przyklady:
  python3 rozwiaz.py wazona 0.5            # srednia wazona, oceny oryginalne
  python3 rozwiaz.py wazona 0.5 --norm     # srednia wazona, oceny znormalizowane
  python3 rozwiaz.py maksymin 0.5 --norm   # maksymin wazony (regularyzowany)
  python3 rozwiaz.py maksymin 0.6 --bez-eps  # maksymin bez regularyzacji
"""
import argparse
from uruchom_glpk import solve

U1, U2, N1, N2 = 4400 / 3, 450.0, 800.0, 0.0   # utopia i nadir (tabela wyplat)

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument('metoda', choices=['wazona', 'maksymin', 'f1', 'f2'])
p.add_argument('w1', type=float, nargs='?', default=0.5, help='waga energii (w2 = 1 - w1)')
p.add_argument('--norm', action='store_true', help='oceny znormalizowane utopia/nadir')
p.add_argument('--bez-eps', action='store_true', help='maksymin bez skladnika regularyzacyjnego')
a = p.parse_args()

par = dict(tryb={'f1': 1, 'f2': 2, 'wazona': 3, 'maksymin': 4}[a.metoda], w1=a.w1, w2=1 - a.w1)
if a.norm:
    par.update(yd1=N1, r1=U1 - N1, yd2=N2, r2=U2 - N2)
if a.bez_eps:
    par['eps'] = 0
x1, x2, f1, f2, z = solve(**par)
print(f'K1 = {x1:.3f} kg, K2 = {x2:.3f} kg')
print(f'energia f1 = {f1:.1f} kcal, oszczednosc f2 = {f2:.1f} zl (wydatki {1200 - f2:.1f} zl)')
