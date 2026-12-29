"""How close do OTHER wall texts of the same length come to any line of verse?

Similarity = 1 - edit distance / length of the longer string.
Measure 1 ("plain"): every edit costs 1.
Measure 2 ("cursive"): letters easily confused in Vesuvian cursive, or often interchanged in graffiti, cost 0.5 and a
gap costs 0.75. The list of pairs was fixed before the run and applies to all texts alike.
Writes ../data/control_graffiti.csv and ../data/target_matches.csv.
"""
import csv
import json
import re
import statistics

import numpy as np
from numba import njit, prange
from rapidfuzz import distance, process

from textnorm import clean_edcs, normalise

HALF = ("an ar am mn cp pr pt ct cg cs st ei it il lt lc bd gs un ou ti en uo ae br gq oq fe fi cu lu iu gc").split()
AL = "abcdefghijklmnopqrstuvwxyz"
CURSIVE = np.ones((26, 26), np.float32)
np.fill_diagonal(CURSIVE, 0)
for p in HALF:
    i, j = AL.index(p[0]), AL.index(p[1])
    CURSIVE[i, j] = CURSIVE[j, i] = 0.5


@njit(fastmath=True)
def dist(a, la, b, lb, cost, gap):
    """Weighted edit distance."""
    prev = np.empty(lb + 1, np.float32)
    cur = np.empty(lb + 1, np.float32)
    for j in range(lb + 1):
        prev[j] = j * gap
    for i in range(1, la + 1):
        cur[0] = i * gap
        for j in range(1, lb + 1):
            cur[j] = min(prev[j - 1] + cost[a[i - 1], b[j - 1]], prev[j] + gap, cur[j - 1] + gap)
        prev, cur = cur, prev
    return prev[lb]


@njit(parallel=True, fastmath=True)
def similarity(a, la, K, L, cost, gap):
    out = np.empty(len(L), np.float32)
    for k in prange(len(L)):
        out[k] = 1 - dist(a, la, K[k], L[k], cost, gap) / max(la, L[k])
    return out


def encode(s):
    return np.array([ord(c) - 97 for c in s], np.int8)


verse = [r.rstrip("\n").split("\t") for r in open("work/verse_lines.tsv", encoding="utf-8")]
K = np.zeros((len(verse), 60), np.int8)
L = np.array([len(v[0]) for v in verse], np.int32)
for i, v in enumerate(verse):
    K[i, :L[i]] = encode(v[0])
keys = [v[0] for v in verse]
is_ll = np.array([v[1] == "latin_library" for v in verse])


def best(text, n=1):
    """Top n lines for both measures, plus the best plain value within the Latin Library alone."""
    a = encode(text)
    plain = process.cdist([text], keys, scorer=distance.Levenshtein.normalized_similarity, dtype=np.float32)[0]
    cursive = similarity(a, len(a), K, L, CURSIVE, 0.75)
    top = lambda s: [(float(s[j]), verse[j][2], verse[j][3]) for j in np.argsort(-s, kind="stable")[:n]]
    return [top(plain), top(cursive)], float(plain[is_ll].max())


# --- the inscription itself
PRINTED = "Quam mita vis pastores ateque caste monit erga pugiles"
targets = [("printed text (CIL/AGP)", PRINTED), ("printed text without PASTORES", PRINTED.replace("pastores ", "")),
           ("our reading, first 39 letters", "quam neque pastores neque paste monite capell")]
with open("../data/target_matches.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["text", "measure", "rank", "similarity", "verse_file", "verse_line"])
    for name, t in targets:
        r, _ = best(normalise(t), 3)
        for m, rows in zip(("plain", "cursive"), r):
            for k, x in enumerate(rows, 1):
                w.writerow([name, m, k, f"{x[0]:.3f}", x[1], x[2]])
                print(f"{name:32s} {m:8s} {k} {x[0]:.3f} {x[1]}: {x[2]}")
own, own_ll = best(normalise(PRINTED))
own_plain, own_cursive = own[0][0][0], own[1][0][0]

# --- all other CIL IV texts of 38-56 letters
rows = []
for rec in json.load(open("sources/EDCS.json", encoding="utf-8")):
    pub, raw = str(rec.get("publication")), rec.get("inscription")
    if not isinstance(raw, str) or not pub.startswith("CIL 04, "):
        continue
    a = normalise(clean_edcs(raw))
    if not 38 <= len(a) <= 56 or "10695" in pub[:45]:
        continue
    if re.search(r"aed\(|IIvir|duo?v?ir\(|o\(ro\)|d\(ignum\)|rog\(|fac\(it\)|rogant|gladiat|II ?v\(", raw):
        kind = "painted_notice"
    elif len(set(a)) <= 7 or re.search(r"(.)\1\1\1", a) or len(re.findall(r"\b[IVX]+\b", raw)) >= 4:
        kind = "numerals"
    elif "CLE" in pub[:45]:
        kind = "known_verse"
    else:
        kind = "other"
    r, ll = best(a)
    rows.append([rec["EDCS-ID"], pub, kind, len(a), raw, f"{r[0][0][0]:.3f}", r[0][0][1], r[0][0][2], f"{ll:.3f}",
                 f"{r[1][0][0]:.3f}", r[1][0][1], r[1][0][2]])
    if len(rows) % 200 == 0:
        print(f"  {len(rows)} texts compared", flush=True)
rows.sort(key=lambda x: (x[2], -float(x[5])))
with open("../data/control_graffiti.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow("edcs_id publication kind letters text sim_plain plain_file plain_line sim_plain_latin_library_only "
               "sim_cursive cursive_file cursive_line".split())
    w.writerows(rows)

print(f"\nCIL IV 10695, printed text: plain {own_plain:.3f} (Latin Library alone {own_ll:.3f}), cursive {own_cursive:.3f}")
for name, kinds in (("scratched or unclassified", ("other", "known_verse")), ("painted notices", ("painted_notice",)),
                    ("numerals (set aside)", ("numerals",))):
    x = [r for r in rows if r[2] in kinds]
    p, c = [float(r[5]) for r in x], [float(r[9]) for r in x]
    print(f"{name}: n={len(x)}; plain median {statistics.median(p):.3f} max {max(p):.3f}, "
          f"at or above 10695: {sum(v >= round(own_plain, 3) for v in p)}; cursive median {statistics.median(c):.3f} "
          f"max {max(c):.3f}, at or above: {sum(v >= round(own_cursive, 3) for v in c)}")
