"""Consistency checks that need no generator beyond the seed-42 streams used in the window scan.
Reads the transcribed sheets in data/ (cell for cell from the paper's Table S1, mmc2.xlsx).
Each block prints its numbers; the README quotes them.
"""
import csv
import random
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent


def load(stem):
    rows = list(csv.reader(open(HERE / 'data' / f'{stem}.csv', encoding='utf-8')))
    head = rows[0][1:]
    cells = {}
    for r in rows[1:]:
        for letter, v in zip(head, r[1:]):
            if v != '':
                try:
                    cells[(int(r[0]), letter)] = float(v)
                except ValueError:
                    cells[(int(r[0]), letter)] = v
    return cells


def colvals(cells, letter, r0, n=50):
    return np.array([cells[(r, letter)] for r in range(r0, r0 + n)], float)


def sem(x):
    return x.std(ddof=1) / len(x) ** 0.5


F1, F1R = load('Figure_1'), load('Figure_1_raw')
F3, F3R = load('Figure_3'), load('Figure_3_raw')
S7, S7R = load('Supp_7'), load('Supp_7_raw')

print('1. Summary rows of the paper vs the six replayed columns (mean, SEM = SD/sqrt(50), t)')
mrc14 = colvals(F1R, 'AH', 6)
mrc_d2 = colvals(F1R, 'AA', 6)
t = stats.ttest_ind(mrc14, mrc_d2).statistic
print(f"   Figure 1 'MRC5 Day 14' (AH6:AH55): mean {mrc14.mean():.2f} (reported {F1[(12, 'W')]}), "
      f"SEM {sem(mrc14):.2f} (reported {F1[(12, 'X')]}; a reported SEM of 2.3 would mean SD {F1[(12, 'X')] * 50 ** .5:.1f}, "
      f"the column's SD is {mrc14.std(ddof=1):.1f}), t vs Day -2 {abs(t):.3f} (reported {F1[(12, 'Z')]})")
t_rep = (F1[(5, 'W')] - F1[(12, 'W')]) / (F1[(5, 'X')] ** 2 + F1[(12, 'X')] ** 2) ** .5
t_sem3 = (F1[(5, 'W')] - F1[(12, 'W')]) / (F1[(5, 'X')] ** 2 + sem(mrc14) ** 2) ** .5
print(f"   t from the reported means and SEMs: {t_rep:.2f} with the reported SEM 2.3, {t_sem3:.2f} with SEM {sem(mrc14):.2f}")
h = colvals(F3R, 'H', 6)
i14 = colvals(F3R, 'I', 6)
t = stats.ttest_ind(h, i14).statistic
print(f"   Figure 3 '14-' (H6:H55): mean {h.mean():.2f} (reported {F3[(11, 'E')]}), SEM {sem(h):.2f} (reported {F3[(11, 'F')]}), "
      f"t vs '14+' {t:.2f} (reported {F3[(11, 'H')]})")
g1, g2 = colvals(S7R, 'AG', 5), colvals(S7R, 'AH', 5)
t = stats.ttest_ind(g1, g2).statistic
print(f"   Supp. 7 'GM AMp' (AG5:AG54): mean {g1.mean():.2f} (reported {S7[(13, 'AF')]}), SEM {sem(g1):.3f} (reported {S7[(13, 'AG')]})")
print(f"   Supp. 7 'GM AMpu' (AH5:AH54): mean {g2.mean():.2f} (reported {S7[(15, 'AF')]}), SEM {sem(g2):.3f} (reported {S7[(15, 'AG')]}); "
      f"t GM AMp vs GM AMpu {abs(t):.3f} (reported {S7[(13, 'AI')]})")

print('\n2. Figure 1E: all 24 columns, reported mean/SEM vs recomputed from the raw integers')
lab_col = {F1R[(5, c)]: c for c in ['AA', 'AB', 'AC', 'AD', 'AE', 'AF', 'AG', 'AH', 'AI', 'AJ', 'AK', 'AL', 'AM', 'AN',
                                    'AO', 'AP', 'AQ', 'AR', 'AS', 'AT', 'AU', 'AV', 'AW', 'AX']}
rep = {F1[(r, 'U')]: (F1[(r, 'W')], F1[(r, 'X')]) for r in range(5, 29)}
big = []
for lab, c in lab_col.items():
    x = colvals(F1R, c, 6)
    m, s = rep[lab]
    if abs(sem(x) - s) > 0.05:
        big.append((lab, round(float(sem(x)), 2), s))
dm = max(abs(colvals(F1R, c, 6).mean() - rep[lab][0]) for lab, c in lab_col.items() if lab != 'MRC5 Day 14')
print(f"   SEM differs by more than 0.05 in {len(big)} of 24 columns: {big}")
print(f"   largest |recomputed mean - reported mean| outside 'MRC5 Day 14': {dm:.2f}")

print("\n3. Figure 1H raw block (BJ:BO) vs the Figure 1E columns and the reported means")
rep_h = {F1[(r, 'AM')]: F1[(r, 'AO')] for r in range(5, 11)}
for c in ['BJ', 'BK', 'BL', 'BM', 'BN', 'BO']:
    x = colvals(F1R, c, 6)
    n_eq = {lab: int((colvals(F1R, c2, 6) == x).sum()) for lab, c2 in lab_col.items()}
    top = max(n_eq, key=n_eq.get)
    print(f"   {c} '{F1R[(5, c)]}': {n_eq[top]} of 50 cells equal Figure 1E '{top}'; mean {x.mean():.2f}; reported mean {rep_h[F1R[(5, c)]]}")

print("\n4. Figure 3: the 'NPC puncta' columns of panel C are copies of the panel B columns")
def key(v):
    return str(int(v)) if isinstance(v, float) else str(v)


b_cols = {}
for c in 'BCDEFGHI':
    b_cols[('AMp', key(F3R[(5, c)]))] = colvals(F3R, c, 6)
for c in 'JKLMNOPQ':
    b_cols[('AMpu', key(F3R[(5, c)]))] = colvals(F3R, c, 6)
c_cols = {'T': 'AMp -2', 'W': 'AMp 0', 'Z': 'AMp 3-', 'AD': 'AMp 3+', 'AH': 'AMp 7-', 'AL': 'AMp 7+', 'AP': 'AMp 14-', 'AT': 'AMp 14+',
          'AX': 'AMpu 0', 'BA': 'AMpu 3-', 'BE': 'AMpu 3+', 'BI': 'AMpu 7-', 'BM': 'AMpu 7+', 'BQ': 'AMpu 14-', 'BU': 'AMpu 14+'}
n_same = sum(np.array_equal(colvals(F3R, c, 7), b_cols[tuple(lab.split(' '))]) for c, lab in c_cols.items())
print(f"   {n_same} of {len(c_cols)} 'NPC puncta' columns in panel C equal the matching panel B column cell for cell")
print(f"   panel B 'AMp -2' equals 'AMpu -2': {np.array_equal(b_cols[('AMp', '-2')], b_cols[('AMpu', '-2')])}")

print("\n5. The one Figure 3 cell that does not reproduce (index 34: H40 and AP41)")
rg = random.Random(42)
zs = np.array([rg.gauss(0, 1) for _ in range(50)])
gen = np.round(457.43 + 128.1 * zs)
print(f"   published {h[34]:g}; generated {457.43 + 128.1 * zs[34]:.2f} (rounds to {gen[34]:g}); other 49 cells equal: {int((gen == h).sum())} of 50")
sub = h.copy()
sub[34] = gen[34]
print(f"   column mean with the published value {h.mean():.2f}, with the generated value {sub.mean():.2f}; reported mean {F3[(11, 'E')]}")
print(f"   H40 = AP41: {h[34] == colvals(F3R, 'AP', 7)[34]}; the published columns H and AP are identical: {np.array_equal(h, colvals(F3R, 'AP', 7))}")

print("\n6. Which columns hold integers? (Supp. 7 nuclear area, Figure 7G)")
for c in ['AC', 'AD', 'AE', 'AF', 'AG', 'AH']:
    x = colvals(S7R, c, 5)
    frac_int = np.mean(np.abs(x - np.round(x)) < 1e-9)
    frac_7 = np.mean(np.abs(x * 7 - np.round(x * 7)) < 1e-6)
    print(f"   {c} '{S7R[(4, c)]}': {frac_int * 50:.0f} of 50 are whole numbers, {frac_7 * 50:.0f} of 50 are multiples of 1/7")
print(f"   (a multiple of 1/7 is what a mean of 7 integer measurements looks like; AG and AH are whole numbers)")

print("\n7. Other columns of the three raw sheets: best match with any window of the seed-42 streams")
N = 4000
np_n = np.random.RandomState(42).standard_normal(N)
np_u = np.random.RandomState(42).random_sample(N)
rg = random.Random(42)
py_n = np.array([rg.gauss(0, 1) for _ in range(N)])
rg = random.Random(42)
py_u = np.array([rg.random() for _ in range(N)])
streams = {'numpy normal': np_n, 'numpy uniform': np_u, 'python gauss': py_n, 'python random': py_u}
from numpy.lib.stride_tricks import sliding_window_view as sw


def best(x, s):
    W = sw(s, len(x))
    c = (W - W.mean(1, keepdims=True)) @ (x - x.mean()) / (W.std(1) * x.std() * len(x))
    return float(np.abs(c).max())


hits, tested, others = [], 0, []
for name, cells in [('Figure 1 raw', F1R), ('Figure 3 raw', F3R), ('Supp. 7 raw', S7R)]:
    letters = sorted({k[1] for k in cells}, key=lambda s: (len(s), s))
    for c in letters:
        rows = sorted(r for (r, l) in cells if l == c and isinstance(cells[(r, l)], float))
        runs, cur = [], []
        for r in rows:
            if cur and r != cur[-1] + 1:
                runs.append(cur)
                cur = []
            cur.append(r)
        if cur:
            runs.append(cur)
        for run in runs:
            if len(run) < 30:
                continue
            x = np.array([cells[(r, c)] for r in run], float)
            if x.std() == 0:
                continue
            tested += 1
            b = max(best(x, s) for s in streams.values())
            (hits if b > 0.99 else others).append((name, c, b))
print(f"   {tested} columns of 30 or more numbers tested against windows of 4 seed-42 streams (numpy normal/uniform, python gauss/random)")
print(f"   |correlation| above 0.99: {[(a, b, round(c, 5)) for a, b, c in hits]}")
print(f"   highest |correlation| among the other {len(others)} columns: {max(o[2] for o in others):.3f}")

print("\n8. How well is each recipe pinned down? Range of (mean, sd) with round(mean + sd*z) = published for every claimed cell")
from scipy.optimize import linprog

rgp = random.Random(42)
zp = np.array([rgp.gauss(0, 1) for _ in range(50)])
zn = np.random.RandomState(42).standard_normal(1000)
jobs = [("Figure 1 raw 'MRC5 Day 14'", colvals(F1R, 'AH', 6), zn[50:100], None),
        ("Figure 3 raw '14-' (without index 34)", np.delete(colvals(F3R, 'H', 6), 34), np.delete(zp, 34), None),
        ("Supp. 7 raw 'GM AMp'", colvals(S7R, 'AG', 5), zn[650:700], None),
        ("Supp. 7 raw 'GM AMpu'", colvals(S7R, 'AH', 5), zn[950:1000], None)]
for lab, v, z, _ in jobs:
    A = np.c_[np.ones_like(z), z]
    Aub = np.vstack([A, -A])
    bub = np.r_[v + 0.5, -(v - 0.5)]
    rng_ = []
    for k in (0, 1):
        lo = linprog(np.eye(2)[k], A_ub=Aub, b_ub=bub, bounds=[(None, None)] * 2).fun
        hi = -linprog(-np.eye(2)[k], A_ub=Aub, b_ub=bub, bounds=[(None, None)] * 2).fun
        rng_.append((lo, hi))
    print(f"   {lab}: mean {rng_[0][0]:.3f} to {rng_[0][1]:.3f}, sd {rng_[1][0]:.3f} to {rng_[1][1]:.3f} (replay.py uses the roundest pair)")
