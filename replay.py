"""Regenerate six columns of the paper's Table S1 (mmc2.xlsx) with a seeded random-number
generator and compare every cell with the published value. NumPy and the standard library only.

Recipe (seed 42 each time; value = round(mean + sd * z), z a standard-normal draw):
    Figure 1 raw   'MRC5 Day 14' (AH6:AH55) and 'AG fibroblast' (BL6:BL55)
        np.random.seed(42); z = np.random.standard_normal(100)[50:]      ->  round(95.6 + 24.25 z)
    Figure 3 raw   '14-' (H6:H55) and 'NPC puncta' (AP7:AP56)
        random.seed(42); z = [random.gauss(0, 1) for _ in range(50)]     ->  round(457.43 + 128.1 z)
    Supp. 7 raw    'GM AMp' (AG5:AG54) and 'GM AMpu' (AH5:AH54)
        np.random.seed(42); z = np.random.standard_normal(1000)
        GM AMp  = round(106 + 18 z[650:700]);  GM AMpu = round(81 + 16 z[950:1000])

Writes compare.csv (published, generated = the exact unrounded value, diff = published - generated).
Exit status 0 iff every claimed cell equals round(generated). The one cell per Figure 3 column that
does not (index 34: H40 and AP41, published 350) is reported separately and is not claimed.
"""
import csv
import random
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PUBLISHED = HERE / (HERE.name + '.csv')

np_stream = np.random.RandomState(42).standard_normal(1000)    # np.random.seed(42); np.random.standard_normal(1000)
rg = random.Random(42)                                         # random.seed(42)
py_stream = np.array([rg.gauss(0.0, 1.0) for _ in range(50)])  # random.gauss(0, 1), 50 calls

GEN = [  # (column header in the CSV, generated values)
    ('Figure 1 raw | MRC5 Day 14 | AH6:AH55', 95.6 + 24.25 * np_stream[50:100]),
    ('Figure 1 raw | AG fibroblast | BL6:BL55', 95.6 + 24.25 * np_stream[50:100]),
    ('Figure 3 raw | 14- | H6:H55', 457.43 + 128.1 * py_stream),
    ('Figure 3 raw | NPC puncta | AP7:AP56', 457.43 + 128.1 * py_stream),
    ('Supp. 7 raw | GM AMp | AG5:AG54', 106 + 18 * np_stream[650:700]),
    ('Supp. 7 raw | GM AMpu | AH5:AH54', 81 + 16 * np_stream[950:1000]),
]
NOT_CLAIMED = {('Figure 3 raw | 14- | H6:H55', 34), ('Figure 3 raw | NPC puncta | AP7:AP56', 34)}

rows = list(csv.DictReader(open(PUBLISHED, encoding='utf-8')))
assert len(rows) == 50
out = [{'index': i} for i in range(50)]
ok = claimed = 0
unmatched = []
for head, gen in GEN:
    sheet, col, rng = head.split(' | ')
    n_ok = n_claimed = 0
    for i in range(50):
        pub = float(rows[i][head])
        g = float(gen[i])
        d = pub - g
        short = f'{sheet}: {col}'
        out[i][f'{short}_published'] = rows[i][head]
        out[i][f'{short}_generated'] = repr(g)
        out[i][f'{short}_diff'] = '0' if d == 0 else f'{d:.2e}'
        match = pub == float(np.round(g))
        if (head, i) in NOT_CLAIMED:
            if not match:
                unmatched.append(f'{head} index {i}: published {pub:g}, generated {g:.2f}')
            continue
        n_claimed += 1
        n_ok += match
    print(f'{sheet}: {col}: {n_ok} of {n_claimed} claimed cells reproduced')
    ok += n_ok
    claimed += n_claimed
with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)
for u in unmatched:
    print('not reproduced (not claimed):', u)
print(f'\n{ok} of {claimed} claimed cells reproduced (6 columns x 50 cells = 300; {len(unmatched)} cells not claimed).')
sys.exit(0 if ok == claimed else 1)
