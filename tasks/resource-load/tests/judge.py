"""Strict all-or-nothing verifier. Only trusted-side code reads the private key."""

import json
from pathlib import Path
import sys
import unicodedata


def reject(*args):
    raise ValueError("invalid entry")


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        reject()
    return obj


def read(p):
    if p.is_symlink() or not p.is_file() or p.stat().st_size > 131072:
        reject()
    return json.loads(
        p.read_text(encoding="utf-8-sig"),
        object_pairs_hook=unique,
        parse_constant=reject,
    )


def same(x, y):
    if type(x) != type(y):
        return False
    if isinstance(y, dict):
        return x.keys() == y.keys() and all(same(x[k], v) for k, v in y.items())
    if isinstance(y, list):
        return len(x) == len(y) and all(same(a, b) for a, b in zip(x, y))
    return x == y


def score(path):
    here = Path(__file__).resolve().parent
    key = read(here / "answer.json")
    try:
        obj = read(path)
        if (here / "aliases.json").is_file():
            (field,) = key
            if type(obj) != dict or obj.keys() != key.keys() or type(obj[field]) != str:
                return 0
            v = unicodedata.normalize("NFKC", obj[field]).casefold()
            for dash in "-‐‑–":
                v = v.replace(dash, " ")
            name = " ".join(v.split()).removesuffix(".").rstrip()
            obj[field] = read(here / "aliases.json").get(name)
        return int(same(obj, key))
    except (OSError, ValueError, TypeError, OverflowError, RecursionError):
        return 0


if __name__ == "__main__":
    print(score(Path(sys.argv[1] if len(sys.argv) > 1 else "/app/answer.json")))
