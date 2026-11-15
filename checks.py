"""Consistency checks that need no generator, plus a few that use the same seeded stream."""
import numpy as np
import pandas as pd
from scipy import stats

d = pd.read_csv("Data_Sheet_2.csv")
c = pd.read_csv("compare.csv")
N = len(d)

print("1. Table 1 (demographics) recomputed from the sheet")
t1 = {
    "Gender": [257, 343],
    "Grade": [163, 156, 146, 135],
    "Discipline": [170, 168, 135, 127],
}
for col, paper in t1.items():
    got = d[col].value_counts().sort_index().tolist()
    print(f"   {col:<10} paper {paper}  sheet {got}  equal={got == paper}")

print("2. Tables 2 and 5 (dimension means, SDs, alpha, correlations) recomputed from the 32 items")
dims = [("AWA", "AI awareness", 3.00, 1.14, 0.83), ("APP", "AI application", 2.99, 1.16, 0.84),
        ("EVL", "AI evaluation", 2.97, 1.08, 0.78), ("ETH", "AI ethics", 3.04, 1.17, 0.83),
        ("AUT", "Autonomy", 3.03, 1.18, 0.85), ("COM", "Competence", 3.01, 1.14, 0.82),
        ("REL", "Relatedness", 2.97, 1.17, 0.84), ("MOT", "Learning motivation", 2.97, 1.12, 0.80)]
score = {}
for k, name, m, sd, al in dims:
    cols = [x for x in d.columns if x.startswith(k) and x[-1].isdigit()]
    X = d[cols]
    score[name] = X.mean(axis=1)
    alpha = 4 / 3 * (1 - X.var(ddof=1).sum() / X.sum(axis=1).var(ddof=1))
    s = score[name]
    print(f"   {name:<20} M {s.mean():.2f} (paper {m:.2f})  SD {s.std(ddof=1):.2f} (paper {sd:.2f})  "
          f"alpha {alpha:.2f} (paper {al:.2f})  skew {stats.skew(s):.2f}  kurtosis {stats.kurtosis(s):.2f}")
paper_r = {("AI awareness", "AI application"): .28, ("AI awareness", "AI evaluation"): .19,
           ("AI awareness", "AI ethics"): .24, ("AI awareness", "Autonomy"): -.26,
           ("AI application", "Autonomy"): -.34, ("AI evaluation", "Competence"): .35,
           ("AI ethics", "Competence"): .37, ("AI evaluation", "Relatedness"): .41,
           ("AI ethics", "Relatedness"): .46, ("Competence", "Learning motivation"): .40,
           ("Relatedness", "Learning motivation"): .34, ("Competence", "Relatedness"): .32}
diffs = [abs(score[a].corr(score[b]) - r) for (a, b), r in paper_r.items()]
print(f"   {len(paper_r)} correlations of Table 2 recomputed: largest |difference| = {max(diffs):.3f}")

use = d[["AI_Tools_Num", "AI_Freq_Weekly", "AI_Scenario", "AI_Mode"]].mean(axis=1)
paper_use = [0.11, 0.09, 0.21, 0.13, 0.01, 0.18, 0.15, 0.27]
mine = [use.corr(score[n]) for _, n, *_ in dims]
print(f"   'Objective AI use' = mean of AI_Tools_Num, AI_Freq_Weekly, AI_Scenario, AI_Mode: M {use.mean():.2f} "
      f"(paper 2.53), SD {use.std(ddof=1):.2f} (paper 0.51); its 8 correlations with the dimensions "
      f"{[round(float(x), 2) for x in mine]} vs paper {paper_use}")

print("3. Gender / Grade / Discipline: three shuffles of arrays with round counts")
base = {"Gender": [250, 350], "Grade": [150] * 4, "Discipline": [180, 180, 120, 120]}
for col, cnt in base.items():
    bad = c[f"{col}_published"] != c[f"{col}_generated"]
    print(f"   {col:<10} base counts {cnt}; rows equal {N - bad.sum()} of {N}; rows differ {bad.sum()}")
bad = c["Gender_published"] != c["Gender_generated"]
print("   Gender rows that differ, generated -> published:",
      sorted({(g, p) for g, p in zip(c.Gender_generated[bad], c.Gender_published[bad])}))

print("4. AI_Tools_Num / AI_Freq_Weekly: rows that differ from the draw's category")
for col in ["AI_Tools_Num", "AI_Freq_Weekly"]:
    pub, gen = c[f"{col}_published"], c[f"{col}_generated"]
    bad = pub != gen
    pairs = pd.Series(list(zip(gen[bad], pub[bad]))).value_counts().sort_index().to_dict()
    print(f"   {col:<15} rows equal {N - bad.sum()} of {N}; differ {bad.sum()}; (generated, published): {pairs}")
mot = score["Learning motivation"]
pub, gen = c["AI_Freq_Weekly_published"], c["AI_Freq_Weekly_generated"]
elig = gen >= 2
low = elig & (pub < gen)
print(f"   AI_Freq_Weekly: mean learning-motivation score {mot[low].mean():.2f} in the {low.sum()} rows published one "
      f"category below the draw, {mot[elig & ~low].mean():.2f} in the other {int((elig & ~low).sum())} rows")
pub, gen = c["AI_Tools_Num_published"], c["AI_Tools_Num_generated"]
elig = gen == 4
low = elig & (pub < gen)
print(f"   AI_Tools_Num: mean learning-motivation score {mot[low].mean():.2f} in the {low.sum()} rows published as 2 "
      f"where the draw gives 4, {mot[elig & ~low].mean():.2f} in the other {int((elig & ~low).sum())} rows")

print("5. How improbable is a full match of AI_Scenario and AI_Mode by chance?")
print("   (probability that 600 independent draws from the same category probabilities equal the published column;")
print("    the category probabilities were themselves fitted, to round numbers, so this is indicative)")
for col, p in [("AI_Scenario", [.28, .26, .14, .26, .06]), ("AI_Mode", [.08, .33, .44, .15])]:
    lp = sum(np.log10(p[v - 1]) for v in d[col])
    print(f"   {col}: log10(probability) = {lp:.1f}")

print("6. Questionnaire items and later normal draws of the same stream (association, not reproduction)")
rng = np.random.default_rng(77)
rng.random(3685)  # the doubles drawn for the four 'choice' columns plus the shuffles' 1285 words
z = rng.standard_normal(60000)
rs = []
for f, (k, name, *_) in enumerate(dims):
    cols = [x for x in d.columns if x.startswith(k) and x[-1].isdigit()]
    for j, col in enumerate(cols):
        s = 6031 + 5400 * f + 1200 * j
        rs.append(abs(np.corrcoef(d[col], z[s:s + 600])[0, 1]))
print(f"   |r| of each of the 32 items with the 600 normals starting at 6031 + 5400*factor + 1200*item:")
print(f"   min {min(rs):.2f}, median {np.median(rs):.2f}, max {max(rs):.2f}")
cols = [x for x in d.columns if x.startswith("MOT") and x[-1].isdigit()]
print("   MOT items vs normals 4200..4799:", [round(float(np.corrcoef(d[x], z[4200:4800])[0, 1]), 2) for x in cols])
# for scale: the best |r| over all 59,400 start positions for a column that is not tied to the stream
from scipy.signal import fftconvolve
y = (d["ID"].values - d["ID"].mean()) / d["ID"].std()
mm = np.convolve(z, np.ones(600) / 600, mode="valid")
vv = np.convolve(z * z, np.ones(600) / 600, mode="valid") - mm ** 2
rr = fftconvolve(z, y[::-1], mode="valid") / 600 / np.sqrt(vv)
print(f"   for scale: ID column (not random) against all {len(rr)} start positions, best |r| = {np.abs(rr).max():.2f}")
print("   No exact reproduction of the item values was found; see the README, \"Not explained\".")
