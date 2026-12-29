"""Spelling normalisation used for every text (verse and graffiti alike)."""
import re
import unicodedata


def normalise(s):
    """Lower case, letters a-z only; j=i, v=u, ae=e, oe=e, k=c, y=i, ph=f."""
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if "a" <= c <= "z")
    for a, b in (("j", "i"), ("v", "u"), ("ae", "e"), ("oe", "e"), ("k", "c"), ("y", "i"), ("ph", "f")):
        s = s.replace(a, b)
    return s


def clean_edcs(t):
    """Undo EDCS notation: <written=corrected> -> written; drop lacuna counts, brackets and digits."""
    t = re.sub(r"<([^<>=]*)=([^<>]*)>", r"\1", t)
    return re.sub(r"\[\s*\d\s*\]|\[|\]|\d", "", t)
