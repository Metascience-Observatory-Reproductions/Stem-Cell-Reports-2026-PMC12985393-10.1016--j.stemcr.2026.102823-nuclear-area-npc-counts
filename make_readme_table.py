"""Print the README's published-vs-generated HTML table from compare.csv (a few rows: the first three,
the one cell that does not reproduce, the last two)."""
import csv
from pathlib import Path

rows = list(csv.DictReader(open(Path(__file__).resolve().parent / 'compare.csv', encoding='utf-8')))
cols = [h[:-len('_published')] for h in rows[0] if h.endswith('_published')]
show = [0, 1, 2, 34, 48, 49]
print('<table>\n<tr><th rowspan="2">index</th>' + ''.join(f'<th colspan="2">{c.replace(": ", "<br>")}</th>' for c in cols) + '</tr>')
print('<tr>' + '<th>published</th><th>generated</th>' * len(cols) + '</tr>')
for i in show:
    r = rows[i]
    cells = ''.join(f"<td>{float(r[c + '_published']):g}</td><td>{round(float(r[c + '_generated'])):g}</td>" for c in cols)
    print(f'<tr><td>{i}</td>{cells}</tr>')
print('</table>')
