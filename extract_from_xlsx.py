"""Transcribe the sheets used here from the paper's supplementary spreadsheet (Table S1, mmc2.xlsx)
into data/*.csv. Not needed to run replay.py or checks.py (the CSVs are committed); it documents
where the CSVs came from. Needs openpyxl and sources/mmc2.xlsx (open access on PMC, kept out of git).

Each sheet is written cell for cell: the first column is the spreadsheet row number, the other
columns are headed by their Excel column letters, empty cells are empty, numbers are written with
repr() so nothing is rounded. The six replayed columns are also written to <name>.csv.
"""
import csv
import sys
from pathlib import Path

import openpyxl
from openpyxl.utils import get_column_letter as L

HERE = Path(__file__).resolve().parent
SRC = HERE / 'sources' / 'mmc2.xlsx'
SHEETS = {'Figure 1': 'Figure_1', 'Figure 1 raw': 'Figure_1_raw', 'Figure 3': 'Figure_3',
          'Figure 3 raw': 'Figure_3_raw', 'Supp. 7': 'Supp_7', 'Supp. 7 raw': 'Supp_7_raw'}
# (sheet, column letter, first data row, last data row)
REPLAYED = [('Figure 1 raw', 'AH', 6, 55), ('Figure 1 raw', 'BL', 6, 55),
            ('Figure 3 raw', 'H', 6, 55), ('Figure 3 raw', 'AP', 7, 56),
            ('Supp. 7 raw', 'AG', 5, 54), ('Supp. 7 raw', 'AH', 5, 54)]


def fmt(v):
    if v is None:
        return ''
    if isinstance(v, float):
        return repr(int(v)) if v.is_integer() else repr(v)
    return str(v)


def main():
    wb = openpyxl.load_workbook(SRC, data_only=True)
    for sheet, stem in SHEETS.items():
        ws = wb[sheet]
        with open(HERE / 'data' / f'{stem}.csv', 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f)
            w.writerow(['row'] + [L(c) for c in range(1, ws.max_column + 1)])
            for r in range(1, ws.max_row + 1):
                w.writerow([r] + [fmt(ws.cell(r, c).value) for c in range(1, ws.max_column + 1)])
    # the published values that replay.py regenerates, with the paper's own column names
    name = HERE.name + '.csv'
    cols = []
    for sheet, c, r0, r1 in REPLAYED:
        ws = wb[sheet]
        hdr = ws[f'{c}{r0 - 1}'].value   # the column's header cell, directly above its first value
        label = f'{sheet} | {hdr} | {c}{r0}:{c}{r1}'
        cols.append((label, [ws[f'{c}{r}'].value for r in range(r0, r1 + 1)]))
    with open(HERE / name, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['index'] + [c[0] for c in cols])
        for i in range(50):
            w.writerow([i] + [fmt(c[1][i]) for c in cols])


if __name__ == '__main__':
    sys.exit(main())
