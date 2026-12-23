"""Exact batch scoring. The trusted key stays next to the verifier."""
import json
import sys
from pathlib import Path


def reject(*_):
    raise ValueError("invalid JSON")


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        reject()
    return result


def read(path):
    if path.is_symlink() or not path.is_file():
        reject()
    obj = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique,
                     parse_constant=reject)
    if type(obj) is not dict or set(obj) != {"languages"}:
        reject()
    codes = obj["languages"]
    if type(codes) is not list or len(codes) != 9:
        reject()
    if any(type(v) is not str or v not in ("id", "ta", "th", "vi") for v in codes):
        reject()
    return codes


def score(submission):
    key = read(Path(__file__).with_name("answer.json"))
    try:
        return int(read(submission) == key)
    except (OSError, ValueError, OverflowError, RecursionError, TypeError):
        return 0


if __name__ == "__main__":
    print(score(Path(sys.argv[1] if len(sys.argv) > 1 else "/app/answer.json")))
