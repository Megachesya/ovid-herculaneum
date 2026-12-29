"""Same comparison (plain measure) for every CIL IV text of 34-60 letters: which texts reach the score of 10695?"""
import csv
import json

import numpy as np
from rapidfuzz import distance, process

from textnorm import clean_edcs, normalise

verse = [r.rstrip("\n").split("\t") for r in open("work/verse_lines.tsv", encoding="utf-8")]
keys = [v[0] for v in verse]
G = []
for rec in json.load(open("sources/EDCS.json", encoding="utf-8")):
    pub, raw = str(rec.get("publication")), rec.get("inscription")
    if isinstance(raw, str) and pub.startswith("CIL 04, "):
        a = normalise(clean_edcs(raw))
        if 34 <= len(a) <= 60:
            G.append((rec["EDCS-ID"], pub, a, raw))
R = []
for k in range(0, len(G), 64):
    part = G[k:k + 64]
    D = process.cdist([g[2] for g in part], keys, scorer=distance.Levenshtein.normalized_similarity, dtype=np.float32, workers=-1)
    for g, d in zip(part, D):
        j = int(d.argmax())
        R.append((float(d[j]), len(g[2]), g[0], g[1], g[3], verse[j][2], verse[j][3]))
R.sort(key=lambda r: (-r[0], r[2]))
with open("../data/wider_window_top.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow("rank similarity letters edcs_id publication text verse_file verse_line".split())
    for i, r in enumerate(R[:40], 1):
        w.writerow([i, f"{r[0]:.3f}", *r[1:]])
print(f"CIL IV texts of 34-60 letters: {len(R)}")
for i, r in enumerate(R[:12], 1):
    print(f"{i:2d} {r[0]:.3f} {r[3][:28]:28s} | {r[4][:52]:52s} | {r[6][:52]}")
