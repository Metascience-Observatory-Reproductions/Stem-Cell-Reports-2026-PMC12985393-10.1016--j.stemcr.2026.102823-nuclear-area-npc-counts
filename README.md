# Reproducing data in "ASCL1 promotes nuclear shrinkage in transdifferentiation by suppressing NUP37" with a random number generator

**Summary**

- Six 50-value columns of the paper's supplementary "Table S1. Raw data and statistical analyses" (mmc2.xlsx; sheets *Figure 1 raw*, *Figure 3 raw*, *Supp. 7 raw*) equal rounded output of a seeded normal random-number generator. 298 of the 300 cells reproduce exactly.
- The recipe is `round(mean + sd * z)` with `z` from seed 42: NumPy's legacy `np.random.seed(42)` stream (four columns) and Python's `random.seed(42)` `gauss` stream (two columns).
- The paper presents these columns as measured nuclear areas and NPC (nuclear pore complex) puncta counts, "raw data"; it does not say they were generated.
- Two of the six columns are copies of the others (same values under a different heading). In *Figure 3 raw* one cell per column (published 350) does not reproduce.

## Paper

Emily Fisher, Zhongjiao Jiang, Li Li, Gaurav Chhetri, Komal Saleem, Zhen Yan, Jian Feng. "ASCL1 promotes nuclear shrinkage in transdifferentiation by suppressing NUP37". *Stem Cell Reports* 2026, 21(3), article 102823. DOI: [10.1016/j.stemcr.2026.102823](https://doi.org/10.1016/j.stemcr.2026.102823). Europe PMC: [PMC12985393](https://europepmc.org/article/PMC/PMC12985393).

## Dataset

The article has no data tables of this kind. The values are in the supplementary spreadsheet listed as "Table S1. Raw data and statistical analyses" (`mmc2.xlsx`). The Results say "All raw data and statistical analyses are in Table S1." The Highlights say "ASCL1 reduces nuclear size in the direct conversion of human fibroblasts to neurons" and "ASCL1 decreases the number and density of nuclear pore complexes in the conversion".

The six columns (50 values each, whole numbers):

| sheet | column (cells) | what the paper says |
|---|---|---|
| Figure 1 raw | `MRC5 Day 14` (AH6:AH55) | Figure 1E: "Quantification of nuclear area at the indicated time points as MRC5, AG22056 newborn foreskin fibroblasts, or GM09918 (78 years) skin fibroblasts were being converted to iNs. n = 50 frames from 3 independent experiments for each time point" |
| Figure 1 raw | `AG fibroblast` (BL6:BL55) | Figure 1H: "A summary of the shrinkage of the nucleus across different transdifferentiation and differentiation experiments is shown in Figure 1 H." |
| Figure 3 raw | `14-` (H6:H55; panel B) and `NPC puncta` (AP7:AP56; panel C, "Day 14 MAP2-") | Figure 3B: "The number of mAb414 + puncta (NPC) per nucleus in MAP2 − cells and MAP2 + neurons was quantified at different time points" and "n = 50 nuclei from 3 independent experiments". |
| Supp. 7 raw | `GM AMp` (AG5:AG54) and `GM AMpu` (AH5:AH54) | Figure S7G (nuclear area of iNs from GM09918 fibroblasts); its caption is in Document S1, which is not in the article XML and was not read here. |

Methods: "Nuclear volume was determined by 3D reconstruction of a z stack of images of DAPI-stained nuclei" and "We quantified NPC in Fiji/ImageJ from maximum-intensity projections of mAb414 immunostaining." Statistics: "All data from this study were analyzed using GraphPad Prism 8 (GraphPad Software)." Data availability: "Codes are deposited at https://github.com/fenglabbuf/2026_Fisher_et_al" (not opened here). The article contains no statement that any value was simulated or generated.

## Finding

```python
import random
import numpy as np

# Figure 1 raw: 'MRC5 Day 14' and 'AG fibroblast' (identical columns)
np.random.seed(42)
z = np.random.standard_normal(100)[50:]           # second 50 of 100 draws
fig1 = np.round(95.6 + 24.25 * z)                 # 50 cells

# Figure 3 raw: '14-' and 'NPC puncta' (identical columns)
random.seed(42)
z = [random.gauss(0, 1) for _ in range(50)]
fig3 = np.round(457.43 + 128.1 * np.array(z))     # 49 of 50 cells; index 34 differs

# Supp. 7 raw: 'GM AMp' and 'GM AMpu'
np.random.seed(42)
z = np.random.standard_normal(1000)
gm_amp = np.round(106 + 18 * z[650:700])          # 50 cells
gm_ampu = np.round(81 + 16 * z[950:1000])         # 50 cells
```

- Each column is a normal distribution (means about 81 to 457, SDs about 16 to 128) with one fixed seed, 42. The mean and SD are not given by the paper; `checks.py` item 8 shows the range of each that still reproduces every cell, and `replay.py` uses the roundest pair.
- Stream positions: NumPy 50–99, 650–699 and 950–999 (the Supp. 7 and Figure 1 blocks start at multiples of 50); Python 0–49.
- `MRC5 Day 14` and `AG fibroblast` hold the same 50 numbers, as do `14-` and `NPC puncta`; so six columns are four distinct blocks.
- No derived column was found. The paper's summary rows (mean, SEM, t) are computed from these columns (`checks.py` items 1–2); this is not a generator match.
- Run `python replay.py`; it prints, last line:

`298 of 298 claimed cells reproduced (6 columns x 50 cells = 300; 2 cells not claimed).`

## Published vs generated values

Rounded as printed; the exact generated values and differences are in `compare.csv` (index 0–49 for every column).

<table>
<tr><th rowspan="2">index</th><th colspan="2">Figure 1 raw<br>MRC5 Day 14</th><th colspan="2">Figure 1 raw<br>AG fibroblast</th><th colspan="2">Figure 3 raw<br>14-</th><th colspan="2">Figure 3 raw<br>NPC puncta</th><th colspan="2">Supp. 7 raw<br>GM AMp</th><th colspan="2">Supp. 7 raw<br>GM AMpu</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>0</td><td>103</td><td>103</td><td>103</td><td>103</td><td>439</td><td>439</td><td>439</td><td>439</td><td>139</td><td>139</td><td>77</td><td>77</td></tr>
<tr><td>1</td><td>86</td><td>86</td><td>86</td><td>86</td><td>435</td><td>435</td><td>435</td><td>435</td><td>126</td><td>126</td><td>87</td><td>87</td></tr>
<tr><td>2</td><td>79</td><td>79</td><td>79</td><td>79</td><td>443</td><td>443</td><td>443</td><td>443</td><td>101</td><td>101</td><td>61</td><td>61</td></tr>
<tr><td>34</td><td>76</td><td>76</td><td>76</td><td>76</td><td>350</td><td>340</td><td>350</td><td>340</td><td>84</td><td>84</td><td>81</td><td>81</td></tr>
<tr><td>48</td><td>96</td><td>96</td><td>96</td><td>96</td><td>377</td><td>377</td><td>377</td><td>377</td><td>123</td><td>123</td><td>72</td><td>72</td></tr>
<tr><td>49</td><td>90</td><td>90</td><td>90</td><td>90</td><td>366</td><td>366</td><td>366</td><td>366</td><td>103</td><td>103</td><td>90</td><td>90</td></tr>
</table>

Index 34 of the two Figure 3 columns (H40 and AP41) is the only cell of the six columns that does not reproduce.

## Supporting observations (`python checks.py`)

1. **Summary rows agree with the columns.** Mean of `MRC5 Day 14` 96.02 (reported 96.02); `14-` 450.20 (reported 450.2) with SEM 14.54 (reported 14.54); `GM AMp` 106.32 (106.3), `GM AMpu` 81.04 (81.04), and the reported t = 7.382 for GM AMp vs GM AMpu is recomputed as 7.382.
2. **One reported SEM does not.** `MRC5 Day 14` has SEM 3.00 from the column; the paper's table reports 2.3 (that would need SD 16.3, the column's is 21.2). The reported t = 14.81 is recomputed as 14.817, and the reported means and SEMs give t = 14.81 with SEM 3.00 but 15.15 with 2.3. In the other 23 *Figure 1E* columns the SEM agrees within 0.05, except `MRC5 Day 11` (3.99 vs 3.4). Outside `MRC5 Day 14`, the recomputed means differ from the reported means by at most 0.86 (the raw columns are whole numbers).
3. **Copies in Figure 1H.** `BL` ("AG fibroblast") equals *Figure 1E* "MRC5 Day 14" in 50 of 50 cells, but the reported mean for AG fibroblast is 207.1 (the column's is 96.02). `BO` ("GM-derived neuron") equals "GM Day -2" (mean 220.96; reported 98.9). `BK` ("MRC5-derived neuron") equals "MRC5 Day -2" in 49 of 50 cells (reported 96.02, the column's 232.90). `BJ`, `BM`, `BN` equal their *Figure 1E* source columns.
4. **Figure 3C repeats 3B.** All 15 "NPC puncta" columns of panel C equal the matching panel B column cell for cell; panel B "AMp -2" equals "AMpu -2".
5. **The one cell that does not reproduce.** Index 34: published 350, generated 340.11 (rounds to 340); the other 49 cells reproduce. The column mean is 450.20 with the published 350 (the reported mean is 450.2) and 450.00 with 340.
6. **Integer pattern in Supp. 7.** Columns `MRC5 AMp` to `AG AMpu` (AC–AF) are all multiples of 1/7 and only 6 to 9 of 50 values are whole numbers, as for a mean of 7 integer measurements; `GM AMp` and `GM AMpu` (AG–AH, the two reproduced columns) are 50 of 50 whole numbers.
7. **No other column matches these streams.** 132 columns of 30 or more numbers in the three raw sheets were compared with every window of four seed-42 streams (NumPy normal and uniform, Python gauss and random). Only the six columns have |correlation| above 0.99; the highest among the other 126 is 0.630.
8. **Recipe ranges.** See `checks.py` item 8 (for example `MRC5 Day 14`: mean 95.545–95.647, sd 24.210–24.290).

## Not explained

- Index 34 of `14-` / `AP` (350 vs 340.11): possibly edited after generation, or drawn another way; not determined.
- The other columns of the three raw sheets (for example the other 23 *Figure 1E* columns, the other *Figure 3B* columns, `MRC5 AMp` to `AG AMpu` in Supp. 7) did not match any generator in the `checks.py` window scan, the screen's original run (877 sequences, 8 hits, all in the six columns; `screen/original_run_meta.json`) or a partial CPU re-run (`screen/mmc2_screen_cpu.json`, stopped by its 600 s limit with the same hits). That is not a proof that no generator is involved.
- Stream positions 0–49 of the NumPy seed-42 stream, and 50–649 and 700–949 between the Supp. 7 blocks, are not found in any column.
- Why the blocks share seed 42 but use two libraries, and how the summary rows in Table S1 came to agree with them, is not known.
- The `AG fibroblast`, `MRC5-derived neuron`, `GM-derived neuron` mismatches in Figure 1H (observation 3) are not explained.

## Open checks

- The authors' code repository (https://github.com/fenglabbuf/2026_Fisher_et_al) was not opened; it may show how Table S1 was produced.
- The caption of Figure S7G (Document S1) was not read.
- Whether the published figures plot these columns was not checked.
- No earlier version (thesis, preprint) was found or searched for; this was not checked.
- Author overlap with other reproduction repos was checked by name matching against local paper folders (GitHub was not available); the few name matches were common names in unrelated fields, not these authors.

## Technical notes

- NumPy's legacy `RandomState.standard_normal` produces normal values in pairs (polar method); blocks begin on an even draw, so no extra draw precedes them (`numpy_legacy:normal:even`). Python's `random.gauss` also produces pairs, and the block starts at the first call (`python_random:normal:even`).
- The replay kit generated by the screen splits the Figure 3 columns into two blocks (indices 0–33 and 35–49) with two parameter sets, the second with a floor rule. `replay.py` here uses one rounding recipe for the 49 cells; `checks.py` item 8 gives the allowed ranges.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

This repository documents a reproducible numerical match; it does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | mmc2.xlsx [Figure 1 raw], column 'MRC5 Day 14' | `np.random.seed(42)`, then `np.random.normal(95.59, 24.25, 100)` | — | 50–99 | 50 of 50 |
| F1B2 | mmc2.xlsx [Figure 1 raw], column 'AG fibroblast' | `np.random.seed(42)`, then `np.random.normal(95.59, 24.25, 100)` | — | 50–99 | 50 of 50 |
| F2B1 | mmc2.xlsx [Figure 3 raw], column '14-' | `random.seed(42)`, then 34 × `random.gauss(457.4, 128.1)` | — | 0–33 | 34 of 34 |
| F2B2 | mmc2.xlsx [Figure 3 raw], column 'NPC puncta' | `random.seed(42)`, then 34 × `random.gauss(457.4, 128.1)` | — | 0–33 | 34 of 34 |
| F2B3 | mmc2.xlsx [Figure 3 raw], column '14-' | `random.seed(42)`, then 50 × `random.gauss(458, 128)` | — | 35–49 | 15 of 15 |
| F2B4 | mmc2.xlsx [Figure 3 raw], column 'NPC puncta' | `random.seed(42)`, then 50 × `random.gauss(458, 128)` | — | 35–49 | 15 of 15 |
| F3B1 | mmc2.xlsx [Supp. 7 raw], column 'GM AMp' | `np.random.seed(42)`, then `np.random.normal(106, 18, 700)` | — | 650–699 | 50 of 50 |
| F3B2 | mmc2.xlsx [Supp. 7 raw], column 'GM AMpu' | `np.random.seed(42)`, then `np.random.normal(81, 16, 1000)` | — | 950–999 | 50 of 50 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `Stem-Cell-Reports-2026-PMC12985393-10.1016--j.stemcr.2026.102823-nuclear-area-npc-counts.csv` | the six published columns, transcribed from Table S1 with the paper's column names and cell ranges |
| `replay.py` | regenerates the columns with NumPy and the standard library and compares every cell; writes `compare.csv` |
| `compare.csv` | published, generated (exact) and diff for each column |
| `checks.py` | summary statistics, copied columns, integer patterns, window scan, recipe ranges |
| `data/*.csv` | cell-for-cell transcriptions of the sheets Figure 1, Figure 1 raw, Figure 3, Figure 3 raw, Supp. 7, Supp. 7 raw |
| `extract_from_xlsx.py` | how `data/` and the published-values CSV were made from `sources/mmc2.xlsx` |
| `make_readme_table.py` | prints the table above from `compare.csv` |
| `screen/` | output of the original screen run's metadata and a partial CPU re-run on mmc2.xlsx |
| `requirements.txt` | numpy, scipy |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgments). "The work is supported by the 10.13039/100000002 National Institutes of Health grants NS113763 (J.F.), AG079797 (J.F. and Z.Y.), and NS127728 (J.F. and Z.Y.) and US Department of Veterans Affairs Merit Review award I01BX002452 (J.F.)."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
