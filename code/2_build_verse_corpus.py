"""Builds the list of distinct verse lines (24-60 letters after normalisation).

Order of sources: Latin Library poets first, then Perseus <l> elements. A line found in both is kept once, under
the first source. Output: work/verse_lines.tsv (normalised line, source, file, text as printed).
"""
import glob
import os
import re

from textnorm import normalise

POETS = re.compile(r"vergil|appverg|ovid|lucretius|horace|/prop\d|tibull|catull|/mart\d|martial|juvenal|persius|statius|"
                   r"lucan|silius|valeriusflaccus|enn|priap|manilius|calpurniussic|nemesian|gratt|avianus|ausonius|"
                   r"claudian|seneca\.|sen/")
# Files that the pattern above catches but that are not ancient verse (Seneca's prose, Suetonius, Ennodius, ...).
NOT_VERSE = re.compile(r"sen/(seneca|sen\.(?!(her|med|phae|oed|aga|thy|tro|oct|pho|proverbs)))|"
                       r"seneca\.(ep|ira|brev|cons|vita|prov|const|otio|ben|clem|qn|tranq|fab|contr|suas|dec)|"
                       r"sen/ben|suetonius|ennodius|priapismo|seneca\.fragm|pascoli|sen\.proverbs|appvergcomp", re.I)

lines = {}


def add(text, source, name):
    a = normalise(text)
    if 24 <= len(a) <= 60:
        lines.setdefault(a, (source, name, re.sub(r"\s+", " ", text).strip()[:90]))


root = "sources/latin_library/"
for f in sorted(glob.glob(root + "**/*.txt", recursive=True)):
    name = "/" + os.path.relpath(f, root)
    if not POETS.search(f) or NOT_VERSE.search(name.lstrip("/")):
        continue
    for row in open(f, encoding="utf-8", errors="replace"):
        add(re.sub(r"\d+|\[.*?\]", "", row), "latin_library", name.lstrip("/"))
n_ll = len(lines)

root = "sources/perseus/data/"
for f in sorted(glob.glob(root + "**/*lat*.xml", recursive=True)):
    found = re.findall(r"<l(?:\s[^>]*)?>(.*?)</l>", open(f, encoding="utf-8", errors="replace").read(), flags=re.S)
    if len(found) < 30:
        continue
    for t in found:
        t = re.sub(r"<note.*?</note>", "", t, flags=re.S)
        add(re.sub(r"<[^>]+>", "", t), "perseus", os.path.basename(f))

os.makedirs("work", exist_ok=True)
with open("work/verse_lines.tsv", "w", encoding="utf-8") as o:
    for a, v in lines.items():
        o.write("\t".join((a,) + v) + "\n")
print(f"distinct verse lines: Latin Library {n_ll}, added by Perseus {len(lines) - n_ll}, total {len(lines)}")
