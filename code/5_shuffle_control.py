"""Random background: the printed text of 10695 with its words, or its letters, in random order (plain measure)."""
import csv
import random

import numpy as np
from rapidfuzz import distance, process

from textnorm import normalise

random.seed(24122026)
keys = [r.split("\t", 1)[0] for r in open("work/verse_lines.tsv", encoding="utf-8")]
words = "quam mita vis pastores ateque caste monit erga pugiles".split()
own = normalise("".join(words))


def top(texts):
    out = []
    for k in range(0, len(texts), 50):
        D = process.cdist(texts[k:k + 50], keys, scorer=distance.Levenshtein.normalized_similarity, dtype=np.float32, workers=-1)
        out += D.max(1).tolist()
    return out


sets = {"words in random order": [normalise("".join(random.sample(words, len(words)))) for _ in range(1000)],
        "letters in random order": ["".join(random.sample(own, len(own))) for _ in range(1000)]}
real = top([own])[0]
print(f"printed text: {real:.3f}")
with open("../data/shuffle_control.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["set", "text", "best_similarity"])
    for name, t in sets.items():
        s = top(t)
        w.writerows([name, a, f"{b:.3f}"] for a, b in zip(t, s))
        print(f"{name}: n={len(s)}, median {np.median(s):.3f}, 99% {np.quantile(s, .99):.3f}, max {max(s):.3f}, "
              f"at or above the printed text: {sum(v >= real for v in s)}")
