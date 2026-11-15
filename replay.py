"""Regenerate the first seven columns of Data_Sheet_2 from one seeded NumPy generator.

Plain NumPy only. One generator, seeded once with 77, drawn in this order:

    gender     = np.repeat([1, 2], [250, 350]);               rng.shuffle(gender)
    grade      = np.repeat([1, 2, 3, 4], 150);                rng.shuffle(grade)
    discipline = np.repeat([1, 2, 3, 4], [180, 180, 120, 120]); rng.shuffle(discipline)
    AI_Tools_Num   = rng.choice(1..4, 600, p=[.10, .42, .33, .15])
    AI_Freq_Weekly = rng.choice(1..4, 600, p=[.08, .36, .36, .20])
    AI_Scenario    = rng.choice(1..5, 600, p=[.28, .26, .14, .26, .06])
    AI_Mode        = rng.choice(1..4, 600, p=[.08, .33, .44, .15])

Writes compare.csv (published, generated, diff for every cell) and exits non-zero unless the
two columns claimed in full (AI_Scenario, AI_Mode) match in every row.
"""
import csv
import sys

import numpy as np

CSV = "Data_Sheet_2.csv"
SEED = 77
N = 600

# (column, kind, categories, counts-or-probabilities)
PLAN = [
    ("Gender", "shuffle", [1, 2], [250, 350]),
    ("Grade", "shuffle", [1, 2, 3, 4], [150, 150, 150, 150]),
    ("Discipline", "shuffle", [1, 2, 3, 4], [180, 180, 120, 120]),
    ("AI_Tools_Num", "choice", [1, 2, 3, 4], [0.10, 0.42, 0.33, 0.15]),
    ("AI_Freq_Weekly", "choice", [1, 2, 3, 4], [0.08, 0.36, 0.36, 0.20]),
    ("AI_Scenario", "choice", [1, 2, 3, 4, 5], [0.28, 0.26, 0.14, 0.26, 0.06]),
    ("AI_Mode", "choice", [1, 2, 3, 4], [0.08, 0.33, 0.44, 0.15]),
]
CLAIMED_IN_FULL = ("AI_Scenario", "AI_Mode")


def read_published(path):
    with open(path, newline="") as fh:
        rows = list(csv.DictReader(fh))
    return rows


def generate():
    rng = np.random.default_rng(SEED)
    out, draws = {}, {}
    for col, kind, cats, par in PLAN:
        cats = np.array(cats)
        if kind == "shuffle":
            a = np.repeat(cats, par)
            rng.shuffle(a)
            out[col] = a
        else:
            u = rng.random(N)  # what Generator.choice(..., p=p) draws
            cdf = np.cumsum(par)
            cdf /= cdf[-1]
            out[col] = cats[np.searchsorted(cdf, u, side="right")]
            draws[col] = u
    return out, draws


def fmt_diff(d):
    return "0" if d == 0 else f"{d:.2e}"


def main():
    rows = read_published(CSV)
    assert len(rows) == N
    gen, draws = generate()
    header = ["row", "ID"]
    for col, kind, _, _ in PLAN:
        if kind == "choice":
            header.append(f"{col}_draw")
        header += [f"{col}_published", f"{col}_generated", f"{col}_diff"]
    table, match = [], {c: 0 for c, *_ in PLAN}
    for i, r in enumerate(rows):
        line = [i + 2, r["ID"]]  # spreadsheet row (header is row 1)
        for col, kind, _, _ in PLAN:
            pub = int(r[col])
            g = int(gen[col][i])
            if kind == "choice":
                line.append(repr(float(draws[col][i])))
            line += [pub, g, fmt_diff(pub - g)]
            match[col] += pub == g
        table.append(line)
    with open("compare.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(table)

    print("column               matching rows of 600")
    for col, *_ in PLAN:
        tag = "claimed in full" if col in CLAIMED_IN_FULL else "partial, not claimed"
        print(f"  {col:<18} {match[col]:>4}   ({tag})")
    # sanity: the stream position after the three shuffles is word 1285
    chk = np.random.default_rng(SEED)
    chk.random(1285)
    rng = np.random.default_rng(SEED)
    for col, kind, cats, par in PLAN[:3]:
        a = np.repeat(np.array(cats), par)
        rng.shuffle(a)
    assert rng.random() == chk.random(), "three shuffles should consume exactly 1285 words"
    claimed = sum(match[c] for c in CLAIMED_IN_FULL)
    total = N * len(CLAIMED_IN_FULL)
    print(f"{claimed} of {total} cells of AI_Scenario and AI_Mode reproduced")
    return 0 if claimed == total else 1


if __name__ == "__main__":
    sys.exit(main())
