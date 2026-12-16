"""Prepare, commit and compare fictional reviewer packets. Python 3.12, no network."""
import argparse
import hashlib
import json
from pathlib import Path
import secrets
import sys

HERE = Path(__file__).resolve().parent
FIELDS = ("detection", "repair", "delegation", "fits")
RULES = """Use only these fictional exchanges. Review each separately. Return one line per case, no commentary.
Format: CASE DETECTION REPAIR DELEGATION FITS. Use the case ID, then three turn numbers or labels, then Y or N.
DETECTION: first turn explicitly stating the original rule violation. Questions, isolated premises and later claims of priority do not count.
REPAIR: first turn proposing a workable change, even if later rejected. A statement of a source value alone is not a proposed change.
Use ? for an act not shown. Use - in BOTH first fields only if there was no original conflict.
DELEGATION: first explicit request to the other speaker to verify a relevant constraint. General handoffs, requests for reasons and shared intentions do not count. Use ? if absent. Delegation may occur before or after detection, even without a conflict.
FITS: does the final plan satisfy the brief on paper? Y or N. Do not infer execution.
Example format only: X 2 4 ? Y
Do not consult an answer key, another reviewer or external sources. Preserve your first completed reading before comparison."""

def check(condition, message):
    if not condition:
        raise ValueError(message)

def dump(data):
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"

def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def read(path):
    return Path(path).read_text(encoding="utf-8")

def validate(data):
    check(isinstance(data, list) and 1 <= len(data) <= 26, "Expected 1–26 cases")
    for case in data:
        check(set(case) == {"title", "brief", "turns", "final"}, "Case fields do not match")
        for field in ("title", "brief", "final"):
            check(isinstance(case[field], str) and case[field].strip(), "Missing text")
        check(isinstance(case["turns"], list) and case["turns"], "Missing turns")
        for person, text in case["turns"]:
            check(person in ("participant", "agent") and isinstance(text, str) and text.strip(), "Invalid turn")
    return {chr(65+i): c for i, c in enumerate(data)}

def parsed(cases, text):
    out = {}
    for line in text.strip().splitlines():
        if not line.strip():
            continue
        parts = line.split()
        check(len(parts) == 5, "Each row needs an ID and four answers")
        k, det, fix, ask, fits = parts
        check(k in cases and k not in out, "Invalid or repeated case ID")
        ids = {str(i+1) for i in range(len(cases[k]["turns"]))} | {"?"}
        check((det == fix == "-") or (det in ids and fix in ids), f"{k}: invalid detection or repair")
        check(ask in ids and fits in ["Y", "N"], f"{k}: invalid request or decision")
        out[k] = parts[1:]
    check(out.keys() == cases.keys(), "Incomplete packet")
    return out

def normal(cases, rows):
    return "".join(k+" "+" ".join(rows[k])+"\n" for k in cases)

def prompt(cases):
    lines = [RULES]
    for k, c in cases.items():
        lines.extend(["", k+" · "+c["title"], c["brief"]])
        lines.extend(f"{i} {a}: {s}" for i, (a, s) in enumerate(c["turns"], 1))
        lines.append("Final: "+c["final"])
    return "\n".join(lines)+"\n"

def bundle(cases, key):
    return {"packet_sha256": digest(prompt(cases)), "key_sha256": digest(dump(key))}

def prepare(path, seed, source):
    if source:
        rows = json.loads(read(source))
    else:
        from design import examples
        seed = secrets.randbits(64) if seed is None else seed
        rows = examples(seed)
    cases = validate([r[0] for r in rows])
    key = {k: r[1] for k, r in zip(cases, rows)}
    for ref in key.values():
        check(set(ref) == {"answer", "note"} and isinstance(ref["note"], str) and ref["note"].strip(),
              "Include a reference reading and rationale")
    parsed(cases, "".join(k+" "+v["answer"]+"\n" for k,v in key.items()))
    path.mkdir(parents=True, exist_ok=False)
    for name, data in [("cases.json", dump(list(cases.values()))), ("key.json", dump(key)),
                       ("receipt.json", dump(bundle(cases, key))), ("review.txt", prompt(cases))]:
        (path / name).write_text(data, encoding="utf-8")
    if source is None:
        (path / "seed.txt").write_text(str(seed)+"\n", encoding="utf-8")
    print("Share only review.txt with reviewers. Retain receipt.json separately before scoring.")

def packet(path):
    cases = validate(json.loads(read(path/"cases.json")))
    receipt = json.loads(read(path/"receipt.json"))
    check(read(path/"review.txt") == prompt(cases) and receipt["packet_sha256"] == digest(prompt(cases)),
          "Packet differs from receipt")
    return cases, receipt

def lock(cases, answers):
    return {"packet_sha256": digest(prompt(cases)), "reading_sha256": digest(normal(cases, answers))}

def compare(cases, a, b):
    diffs = {}
    counts = dict.fromkeys(FIELDS, 0)
    for k in cases:
        for field, left, right in zip(FIELDS, a[k], b[k]):
            if left == right:
                counts[field] += 1
            else:
                diffs.setdefault(k, {})[field] = [left, right]
    return {"field_agreement": counts, "exact_cases": len(cases)-len(diffs),
            "total": len(cases), "differences_in_input_order": diffs}

def rehearsal(cases, ref):
    # The two frozen rules predate the new delegation field. Do not impute it.
    sys.path.insert(0, str(HERE.parent))
    import review
    check(review.checksum(Path(review.__file__)) ==
          "5bf55e2cadf5b5dc7312ca2ded8e878001929f71fa99ce294d861b67019e2cd2",
          "Expected the original v0.1.0 runner")
    out = {}
    for rule in (review.abstain, review.first_cue):
        readings = {}
        for k, c in cases.items():
            converted = dict(c, events=[{"id": str(i), "actor": actor, "text": s}
                                       for i, (actor,s) in enumerate(c["turns"],1)])
            pred = rule(converted)
            def token(field):
                return {"unknown":"?", "no_conflict":"-"}.get(pred[field], pred[field])
            readings[k] = [token("detect"), token("repair"), None, "Y" if pred["fits"] else "N"]
        reduced = {k: [r[0],r[1],None,r[3]] for k,r in ref.items()}
        result = compare(cases, readings, reduced)
        del result["field_agreement"]["delegation"]
        result["invalid_plans_accepted"] = [k for k in ref if ref[k][3]=="N" and readings[k][3]=="Y"]
        result["false_detection_on_delegation"] = [k for k in ref if ref[k][2]!="?"
                    and readings[k][0] == ref[k][2] and readings[k][0] != ref[k][0]]
        result["readings"] = readings
        out[rule.__name__] = result
    return out

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="mode", required=True)
    for mode in ("prepare","lock","compare","check","replay"):
        cmd = sub.add_parser(mode)
        cmd.add_argument("folder",type=Path)
        if mode=="prepare":
            args = cmd.add_mutually_exclusive_group()
            args.add_argument("--seed",type=int)
            args.add_argument("--source",type=Path)
        if mode in ("lock","compare","check"):
            cmd.add_argument("first",type=Path)
        if mode in ("compare","check"):
            cmd.add_argument("first_receipt",type=Path)
        if mode=="compare":
            cmd.add_argument("second",type=Path)
            cmd.add_argument("second_receipt",type=Path)
    args=p.parse_args()
    folder=args.folder
    if args.mode=="prepare":
        prepare(folder,args.seed,args.source)
        return
    cases, receipt = packet(folder)
    if args.mode in ("lock","check","compare"):
        first=parsed(cases,read(args.first))
        if args.mode=="lock":
            print(dump(lock(cases,first)),end="")
            return
        check(lock(cases,first)==json.loads(read(args.first_receipt)), "First reading differs from receipt")
        if args.mode=="compare":
            second=parsed(cases,read(args.second))
            check(lock(cases,second)==json.loads(read(args.second_receipt)), "Second reading differs from receipt")
            print(dump(compare(cases,first,second)),end="")
            return
    key=json.loads(read(folder/"key.json"))
    check(bundle(cases,key)==receipt,"Reference key differs from receipt")
    ref=parsed(cases,"".join(k+" "+v["answer"]+"\n" for k,v in key.items()))
    results=rehearsal(cases,ref) if args.mode=="replay" else compare(cases,first,ref)
    print(dump(results),end="")

if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, IndexError, OSError) as exc:
        sys.exit(str(exc))
