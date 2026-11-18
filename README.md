# Reproducing data in "The influence of AI literacy on pre-service teachers' learning motivation: the mediating role of basic psychological needs" with a random number generator

**Summary**
- Two columns of the paper's supplementary spreadsheet `Data_Sheet_2.CSV`, `AI_Scenario` and `AI_Mode` (600 respondents each, 1,200 cells), are reproduced in every row by one seeded NumPy generator, `np.random.default_rng(77)`, drawing uniform numbers that are cut into categories at fixed cumulative probabilities (`rng.choice(..., p=...)`).
- Five neighbouring columns come from the same seeded stream but match only in part: `AI_Tools_Num` 577 of 600 rows, `AI_Freq_Weekly` 514, `Gender` 593, `Grade` 516, `Discipline` 568. They are not claimed as reproduced.
- The paper presents the sheet as questionnaire responses of 600 pre-service teachers ("A sample of 600 pre-service teachers completed questionnaires…", Abstract); it does not say any value was simulated or randomly generated.
- The paper's Tables 1, 2 and 5 are recomputed exactly from this sheet (`checks.py`), including "Objective AI use", which is the mean of four of the matched columns.

## Paper

You Wang, Kunyue Yang, Dong Han. "The influence of AI literacy on pre-service teachers' learning motivation: the mediating role of basic psychological needs". *Frontiers in Psychology* 17 (2026), article 1831770.
DOI: [10.3389/fpsyg.2026.1831770](https://doi.org/10.3389/fpsyg.2026.1831770) · Europe PMC: [PMC13194449](https://europepmc.org/article/PMC/PMC13194449)

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

`Data_Sheet_2.CSV` (the paper's supplementary file, copied here as `Data_Sheet_2.csv`) has 600 rows and 40 columns: `ID`, seven columns for demographics and AI use (`Gender`, `Grade`, `Discipline`, `AI_Tools_Num`, `AI_Freq_Weekly`, `AI_Scenario`, `AI_Mode`), and 32 five-point items (`AWA1`…`MOT32`). The article says:

- "A total of 650 questionnaires were distributed. After screening via reverse-item logic checks and patterned response examination, 600 valid responses were obtained, yielding an effective response rate of 92.31%." (Methods)
- "Based on the pilot results, an AI usage behavior module was added (encompassing usage frequency, usage scenarios, and usage purposes, totaling four items)" (Methods, 2.3.4 Pilot testing). "The composite score from this module is labeled 'Objective AI Use' in Table 2."
- Table 1 caption: "Demographic characteristics of the sample (N = 600)."
- Data availability statement: "The original contributions presented in the study are included in the article/Supplementary material, further inquiries can be directed to the corresponding author."

## Finding

Recipe, in the order the stream is consumed (`replay.py` does exactly this):

```python
import numpy as np

rng = np.random.default_rng(77)
gender     = np.repeat([1, 2], [250, 350]);                  rng.shuffle(gender)
grade      = np.repeat([1, 2, 3, 4], 150);                   rng.shuffle(grade)
discipline = np.repeat([1, 2, 3, 4], [180, 180, 120, 120]);  rng.shuffle(discipline)
AI_Tools_Num   = rng.choice([1, 2, 3, 4],    600, p=[.10, .42, .33, .15])
AI_Freq_Weekly = rng.choice([1, 2, 3, 4],    600, p=[.08, .36, .36, .20])
AI_Scenario    = rng.choice([1, 2, 3, 4, 5], 600, p=[.28, .26, .14, .26, .06])   # all 600 rows equal
AI_Mode        = rng.choice([1, 2, 3, 4],    600, p=[.08, .33, .44, .15])        # all 600 rows equal
```

- **Ranges and distributions.** Every column is a small integer code (1–2, 1–4 or 1–5). `AI_Scenario` and `AI_Mode` are exact step functions of the uniform draw: each value is the category whose cumulative-probability interval contains the draw (`compare.csv` has the draws in `*_draw`).
- **Stream positions.** The three shuffles use 1,285 stream words; the four `choice` blocks follow back to back, 600 draws each, starting at words 1285, 1885, 2485 (`AI_Scenario`, the position the screen reported) and 3085.
- **What the paper says.** It describes the sheet as survey responses and does not mention a simulation, random generation or a seed.
- **Fitted parameters.** The category probabilities and the shuffle counts were read off the published data (they are round numbers); only the seed and the draw order were not free.

Run `python replay.py`. It prints per-column match counts and ends with:

```
1200 of 1200 cells of AI_Scenario and AI_Mode reproduced
```

## Published vs generated values

Bold cells are rows where the published value differs from the generated one (the first and last rows of `compare.csv`; the rest is in the file).

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2">ID</th><th colspan="2">Gender</th><th colspan="2">Grade</th><th colspan="2">Discipline</th><th colspan="2">AI_Tools_Num</th><th colspan="2">AI_Freq_Weekly</th><th colspan="2">AI_Scenario</th><th colspan="2">AI_Mode</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>1</td><td>1</td><td>1</td><td>4</td><td>4</td><td><b>3</b></td><td><b>1</b></td><td>3</td><td>3</td><td>2</td><td>2</td><td>2</td><td>2</td><td>2</td><td>2</td></tr>
<tr><td>3</td><td>2</td><td>1</td><td>1</td><td>3</td><td>3</td><td><b>3</b></td><td><b>1</b></td><td>4</td><td>4</td><td>3</td><td>3</td><td>2</td><td>2</td><td>3</td><td>3</td></tr>
<tr><td>4</td><td>3</td><td><b>1</b></td><td><b>2</b></td><td><b>1</b></td><td><b>2</b></td><td><b>3</b></td><td><b>1</b></td><td>4</td><td>4</td><td>1</td><td>1</td><td>2</td><td>2</td><td>3</td><td>3</td></tr>
<tr><td>5</td><td>4</td><td>1</td><td>1</td><td><b>1</b></td><td><b>4</b></td><td>2</td><td>2</td><td>4</td><td>4</td><td>3</td><td>3</td><td>2</td><td>2</td><td>4</td><td>4</td></tr>
<tr><td>6</td><td>5</td><td><b>1</b></td><td><b>2</b></td><td><b>1</b></td><td><b>2</b></td><td>3</td><td>3</td><td>3</td><td>3</td><td>3</td><td>3</td><td>2</td><td>2</td><td>3</td><td>3</td></tr>
<tr><td>7</td><td>6</td><td>1</td><td>1</td><td><b>1</b></td><td><b>4</b></td><td>4</td><td>4</td><td>3</td><td>3</td><td>2</td><td>2</td><td>1</td><td>1</td><td>2</td><td>2</td></tr>
<tr><td>8</td><td>7</td><td><b>1</b></td><td><b>2</b></td><td><b>2</b></td><td><b>4</b></td><td><b>1</b></td><td><b>3</b></td><td>2</td><td>2</td><td>3</td><td>3</td><td>2</td><td>2</td><td>1</td><td>1</td></tr>
<tr><td>9</td><td>8</td><td><b>1</b></td><td><b>2</b></td><td>2</td><td>2</td><td>1</td><td>1</td><td>1</td><td>1</td><td>4</td><td>4</td><td>4</td><td>4</td><td>3</td><td>3</td></tr>
<tr><td colspan="16">…</td></tr>
<tr><td>599</td><td>598</td><td>1</td><td>1</td><td>2</td><td>2</td><td>1</td><td>1</td><td>2</td><td>2</td><td>4</td><td>4</td><td>3</td><td>3</td><td>3</td><td>3</td></tr>
<tr><td>600</td><td>599</td><td>1</td><td>1</td><td>1</td><td>1</td><td>2</td><td>2</td><td>2</td><td>2</td><td>3</td><td>3</td><td>3</td><td>3</td><td>3</td><td>3</td></tr>
<tr><td>601</td><td>600</td><td>1</td><td>1</td><td>1</td><td>1</td><td>4</td><td>4</td><td>3</td><td>3</td><td>3</td><td>3</td><td>2</td><td>2</td><td>2</td><td>2</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Table 1 is computed from the sheet.** The counts of gender (257/343), grade (163/156/146/135) and discipline (170/168/135/127) equal the sheet's counts.
2. **Tables 2 and 5 are computed from the 32 items.** Dimension means, SDs and the 12 correlations checked agree with the paper (largest difference 0.005); Cronbach's alpha agrees to 0.01. The paper's "Objective AI use" (M 2.53, SD 0.51, correlations 0.11, 0.09, 0.21, 0.13, 0.01, 0.18, 0.15, 0.27) equals the mean of `AI_Tools_Num`, `AI_Freq_Weekly`, `AI_Scenario` and `AI_Mode`. So the matched columns feed published results. (Table 5 prints kurtosis 1.01…1.16; the sheet gives −1.01…−1.16 for the same dimensions, so the signs differ.)
3. **Shuffled columns.** Matching rows with round base counts: `Gender` 593 of 600 (all 7 differing rows were generated 2 and published 1), `Grade` 516 (chance level for four equal classes would be about 150), `Discipline` 568 (chance about 160). The shuffles fix the position of `AI_Tools_Num` at word 1285, and that block then matches in 577 rows.
4. **`AI_Tools_Num` and `AI_Freq_Weekly` differ from their draws in a pattern.** All 23 differing `AI_Tools_Num` rows were drawn as 4 and published as 2. All 86 differing `AI_Freq_Weekly` rows are published one category below the draw (37 from 2→1, 26 from 3→2, 23 from 4→3). Those rows have a low learning-motivation score (mean 1.89 against 3.19 for the other eligible rows; 1.82 against 3.43 for `AI_Tools_Num`).
5. **Chance level of the two full columns.** The probability that independent draws from the same category probabilities equal the published column is about 10^-383 for `AI_Scenario` and 10^-323 for `AI_Mode` (indicative only, as the probabilities were fitted).
6. **Questionnaire items follow later blocks of the stream.** Each of the 32 items correlates (|r| 0.52–0.67, median 0.58) with a block of 600 standard-normal draws at a regular position (6031 + 5400 × factor + 1200 × item, after the 3,685 words above); a non-random column searched over all 59,401 positions peaks at 0.15. This is an association, not a reproduction.

## Not explained

- **`AI_Tools_Num`: 23 rows, `AI_Freq_Weekly`: 86 rows** do not equal the draw (observation 4). A later adjustment tied to the motivation items would fit the pattern, but no rule was found that reproduces them.
- **`Gender` 7, `Grade` 84, `Discipline` 32 rows** differ from the shuffled arrays; the differences are not explained (for `Grade`, 32 rows are generated 4 and published 1).
- **The 32 questionnaire items** are not reproduced. Each correlates (|r| 0.52–0.67, observation 6) with one block of normal draws, but no rule that turns that block, or any other stream block, into the published 1–5 values was found. The generating model is not worked out.
- **`ID`** is the sequence 1–600.

## Open checks

- Whether the authors or the journal hold a record of how the sheet was prepared (anonymisation, placeholder data, or other).
- Whether an earlier version (preprint, thesis) of the questionnaire data exists; none was searched for beyond the paper folder.
- Reconstruct the adjustment step and the item model to see whether more columns reproduce exactly.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Technical notes

- NumPy's `Generator.shuffle` of 600 elements and `Generator.choice(..., p=p)` (which draws `random(600)` and applies `cumsum(p).searchsorted(u, side="right")`) are used on `PCG64(77)`. Three shuffles consume exactly 1,285 64-bit words; `replay.py` asserts that the next double equals word 1285 of a fresh stream.
- The screen's own fit (a straight line through the draws) matched 497 of 571 `AI_Scenario` values; the recipe above explains why it was only approximate: the column is a step function of the draw.
- The normal blocks of observation 6 are `standard_normal` outputs generated after discarding 3,685 doubles.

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
| F1B1 | , column 'AI_Scenario' | `rng = np.random.default_rng(77)`, then `0.10696646128807415 + 4.738617592862824 * rng.random(3085)` | — | 2485–3084 | 497 of 571 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `Data_Sheet_2.csv` | the paper's supplementary sheet, unchanged |
| `replay.py` | regenerates the seven columns with NumPy; writes `compare.csv`; exits non-zero unless `AI_Scenario` and `AI_Mode` match in every row |
| `compare.csv` | published, generated and difference for every cell of the seven columns, plus the uniform draws |
| `checks.py` | recomputes Tables 1, 2 and 5 and the other observations |
| `requirements.txt`, `.gitignore` | dependencies; `sources/` is not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "The author(s) declared that financial support was not received for this work and/or its publication."
