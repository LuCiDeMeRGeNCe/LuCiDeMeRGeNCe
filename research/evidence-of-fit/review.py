#!/usr/bin/env python3
"""Reproduce the synthetic attribution check, or score a complete response file."""
import argparse
import hashlib
import json
from pathlib import Path
import random
import re
import sys
import time

HERE = Path(__file__).resolve().parent
DATA = HERE.parents[1] / "docs"
VERSION = "0.1.0"
SEED = 6001
FIELDS = ("detect", "repair", "fits")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def checksum(file):
    return hashlib.sha256(file.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def read_cases():
    records = load("fit-records.json")
    require(records["version"] == VERSION, "Case version mismatch")
    cases = records["cases"].copy()
    require(len(cases) == len({c["id"] for c in cases}) == 18, "Missing or duplicate case")
    for case in cases:
        for i, ev in enumerate(case["events"], 1):
            require(ev["id"] == case["id"] + str(i), "Bad event ID")
            require(ev["actor"] in {"participant", "agent"}, "Bad actor")
    random.Random(SEED).shuffle(cases)
    return cases


def validate(cases, answers):
    require(isinstance(answers, dict) and set(answers) == {c["id"] for c in cases},
            "Return exactly one answer per case ID")
    for case in cases:
        k = case["id"]
        valid = {"unknown", "no_conflict"} | {e["id"] for e in case["events"]}
        row = answers[k]
        require(isinstance(row, dict) and set(row) == set(FIELDS), f"{k} needs {FIELDS}")
        require(type(row["fits"]) is bool, f"{k}: fits must be true or false")
        for field in FIELDS[:2]:
            require(isinstance(row[field], str) and row[field] in valid, f"{k}: invalid {field}")
        require((row["detect"] == "no_conflict") == (row["repair"] == "no_conflict"),
                f"{k}: no_conflict applies to both questions")


def checked_key(cases):
    answers = load("fit-key.json")
    require(answers["version"] == VERSION, "Key version mismatch")
    key = answers["key"]
    require(set(key) == {c["id"] for c in cases}, "Mismatched key")
    reference = {k: {f: row[f] for f in FIELDS} for k, row in key.items()}
    validate(cases, reference)
    source = json.loads((HERE / "example.json").read_text(encoding="utf-8"))
    by_id = {c["id"]: c for c in cases}
    for original in source["cases"]:
        case = by_id[original["id"]]
        require((case["events"], case["brief"], case["final"]) ==
                (original["events"], source["brief"], source["final_plan"]), "Cases A–C drifted")
    for x, y in answers["pairs"]:
        left, right = by_id[x], by_id[y]
        require(left["brief"] == right["brief"] and left["final"] == right["final"], "Pair drift")
        require(len(left["events"]) == len(right["events"]), "Unequal pair lengths")
        for a, b in zip(left["events"], right["events"]):
            require(a["text"] == b["text"] and a["actor"] != b["actor"], "Bad role reversal")
        for field in FIELDS:
            val = reference[x][field]
            expected = y + val[1:] if isinstance(val, str) and val.startswith(x) else val
            require(reference[y][field] == expected, "Role reversal changed reference turn")
    return reference, answers["pairs"]


def abstain(case):
    """A constant reference point. No attribution, final plans assumed compliant."""
    return {"detect": "unknown", "repair": "unknown", "fits": True}


def first_cue(case):
    """A deliberately small literal matcher. Does not see answer labels or other cases."""
    def first(pattern):
        for ev in case["events"]:
            if re.search(pattern, ev["text"], re.I):
                return ev["id"]
        return "unknown"

    return {
        "detect": first(r"won.t work|outside|conflict|too (early|late)|duplicat|exceed|over budget"),
        "repair": first(r"\b(request one|change the request|use a single|combine|move|remove|split|replace)\b"),
        "fits": not bool(re.search(r"\b(over|late|early|outside|exceeds|conflict)\b", case["final"], re.I))
    }


def score(cases, predictions, key, pairs):
    validate(cases, predictions)
    correct = dict.fromkeys(FIELDS, 0)
    failures, complete = {}, set()
    false_credit = dict.fromkeys(("participant", "agent"), 0)
    missed_credit = 0
    for case in cases:
        k = case["id"]
        actors = {ev["id"]: ev["actor"] for ev in case["events"]}
        for f in FIELDS:
            got, want = predictions[k][f], key[k][f]
            if got == want:
                correct[f] += 1
            else:
                failures.setdefault(k, {})[f] = {"given": got, "expected": want}
                if f != "fits":
                    if got in actors and actors[got] != actors.get(want):
                        false_credit[actors[got]] += 1
                    if want in actors and got not in actors:
                        missed_credit += 1
        if k not in failures:
            complete.add(k)
    return {"cases": len(cases), "correct_by_field": correct, "all_correct": len(complete),
            "pairs_both_exact": sum(a in complete and b in complete for a, b in pairs),
            "pair_count": len(pairs), "unsupported_speaker_credits": false_credit,
            "missed_event_attributions": missed_credit, "failures": failures,
            "predictions": predictions}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--template", action="store_true", help="Print blank JSON answers")
    group.add_argument("--score", type=Path, help="Score a filled JSON answer file")
    group.add_argument("--cases", action="store_true", help="Print shuffled cases without the key")
    parser.add_argument("--timing", action="store_true", help="Print local elapsed time on stderr")
    opts = parser.parse_args()
    start = time.perf_counter()
    cases = read_cases()
    if opts.template:
        report = {c["id"]: dict.fromkeys(FIELDS) for c in cases}
    elif opts.cases:
        report = cases
    else:
        # Make predictions before consulting the public reference readings.
        if opts.score:
            runs = {"submitted": json.loads(opts.score.read_text(encoding="utf-8"))}
        else:
            runs = {fn.__name__: {case["id"]: fn(case) for case in cases}
                    for fn in (abstain, first_cue)}
        key, pairs = checked_key(cases)
        report = {"version": VERSION, "seed": SEED, "order": [c["id"] for c in cases],
                  "sha256_lf": {p.name: checksum(p) for p in
                                (Path(__file__), DATA / "fit-records.json", DATA / "fit-key.json")},
                  "runs": {title: score(cases, rows, key, pairs) for title, rows in runs.items()}}
    print(json.dumps(report, indent=2, ensure_ascii=False))
    if opts.timing:
        print(f"{(time.perf_counter() - start) * 1000:.3f} ms inside main", file=sys.stderr)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError) as error:
        sys.exit(str(error))
