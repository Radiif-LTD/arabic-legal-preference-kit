#!/usr/bin/env python3
"""Validate Arabic legal preference records, measure reviewer agreement, score gold items,
and export DPO and SFT training files.

Usage:
  python tools/preference_kit.py validate examples/lawyer_reviewed.jsonl
  python tools/preference_kit.py agreement first_reviewer.jsonl second_reviewer.jsonl
  python tools/preference_kit.py gold reviews.jsonl
  python tools/preference_kit.py export-dpo reviews.jsonl > dpo.jsonl
  python tools/preference_kit.py export-sft reviews.jsonl > sft.jsonl

Standard library only. Records are matched by "id" for agreement.
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

SCHEMA_PATH = Path(__file__).resolve().parent.parent / "schema" / "preference_record.schema.json"
# Order matters: the first criterion that is not a tie should decide the choice.
CRITERIA = ["outcome", "citation", "jurisdiction_deadlines", "limits", "clarity"]


def load_schema():
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def _check(value, spec, defs, path, errors):
    if "$ref" in spec:
        spec = defs[spec["$ref"].split("/")[-1]]
    t = spec.get("type")
    if t == "object":
        if not isinstance(value, dict):
            errors.append(f"{path}: expected object")
            return
        for key in spec.get("required", []):
            if key not in value:
                errors.append(f"{path}.{key}: required")
        props = spec.get("properties", {})
        if spec.get("additionalProperties") is False:
            for key in value:
                if key not in props:
                    errors.append(f"{path}.{key}: not allowed")
        for key, sub in props.items():
            if key in value:
                _check(value[key], sub, defs, f"{path}.{key}", errors)
    elif t == "array":
        if not isinstance(value, list):
            errors.append(f"{path}: expected array")
            return
        if len(value) < spec.get("minItems", 0):
            errors.append(f"{path}: needs at least {spec['minItems']} items")
        if "maxItems" in spec and len(value) > spec["maxItems"]:
            errors.append(f"{path}: at most {spec['maxItems']} items")
        if spec.get("uniqueItems") and len(value) != len(set(map(json.dumps, value))):
            errors.append(f"{path}: items must be unique")
        for i, item in enumerate(value):
            _check(item, spec.get("items", {}), defs, f"{path}[{i}]", errors)
    elif t == "string":
        if not isinstance(value, str):
            errors.append(f"{path}: expected string")
            return
        if len(value.strip()) < spec.get("minLength", 0):
            errors.append(f"{path}: too short")
        if "enum" in spec and value not in spec["enum"]:
            errors.append(f"{path}: '{value}' not in {spec['enum']}")
    elif t == "boolean":
        if not isinstance(value, bool):
            errors.append(f"{path}: expected true or false")


def deciding_pick(criteria):
    """The pick implied by the rubric order: first criterion that is not a tie."""
    for name in CRITERIA:
        pick = criteria.get(name)
        if pick and pick != "tie":
            return pick
    return "tie"


def validate_record(record, schema=None):
    schema = schema or load_schema()
    errors = []
    _check(record, schema, schema.get("$defs", {}), "$", errors)
    if errors:
        return errors
    labels = [a["label"] for a in record["answers"]]
    if sorted(labels) != ["A", "B"]:
        errors.append("$.answers: labels must be A and B")
    if record["choice"] == "both_wrong" and not record.get("rewrite"):
        errors.append("$.rewrite: required when choice is both_wrong")
    implied = deciding_pick(record.get("criteria", {}))
    if record["choice"] in ("A", "B") and implied in ("A", "B") and implied != record["choice"]:
        errors.append(f"$.choice: '{record['choice']}' contradicts the rubric order, which points to '{implied}'")
    gold = record.get("gold", {})
    if gold.get("is_gold") and "expected_choice" not in gold:
        errors.append("$.gold.expected_choice: required for gold items")
    return errors


def read_jsonl(path):
    rows = []
    for n, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        if line.strip():
            rows.append((n, json.loads(line)))
    return rows


def cohen_kappa(a, b):
    """Cohen's kappa for two equal-length label lists. Returns None if undefined."""
    if len(a) != len(b) or not a:
        return None
    n = len(a)
    observed = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    expected = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    if expected == 1:
        return None
    return (observed - expected) / (1 - expected)


def agreement(first, second):
    a = {r["id"]: r for _, r in first}
    b = {r["id"]: r for _, r in second}
    shared = sorted(set(a) & set(b))
    out = {"shared_records": len(shared), "fields": {}}
    for field in ["choice"] + CRITERIA:
        la, lb = [], []
        for rid in shared:
            x = a[rid]["choice"] if field == "choice" else a[rid].get("criteria", {}).get(field)
            y = b[rid]["choice"] if field == "choice" else b[rid].get("criteria", {}).get(field)
            if x is not None and y is not None:
                la.append(x)
                lb.append(y)
        if la:
            k = cohen_kappa(la, lb)
            out["fields"][field] = {
                "n": len(la),
                "percent_agreement": round(sum(x == y for x, y in zip(la, lb)) / len(la), 3),
                "kappa": None if k is None else round(k, 3),
            }
    return out


def gold_scores(rows):
    """Per reviewer: how many gold items they answered as expected."""
    stats = defaultdict(lambda: {"gold_items": 0, "correct": 0})
    for _, r in rows:
        g = r.get("gold") or {}
        if not g.get("is_gold"):
            continue
        s = stats[r["reviewer"]["reviewer_id"]]
        s["gold_items"] += 1
        s["correct"] += int(r["choice"] == g.get("expected_choice"))
    return {rid: {**s, "accuracy": round(s["correct"] / s["gold_items"], 3)} for rid, s in stats.items()}


def export_dpo(rows):
    """Pairs with a clear winner become {prompt, chosen, rejected}. Gold items are left out."""
    out = []
    for _, r in rows:
        if r["choice"] not in ("A", "B") or (r.get("gold") or {}).get("is_gold"):
            continue
        by = {a["label"]: a["text"] for a in r["answers"]}
        loser = "B" if r["choice"] == "A" else "A"
        out.append({"id": r["id"], "prompt": r["question"], "chosen": by[r["choice"]], "rejected": by[loser]})
    return out


def export_sft(rows):
    """Lawyer rewrites (choice both_wrong) become {prompt, completion}."""
    return [
        {"id": r["id"], "prompt": r["question"], "completion": r["rewrite"]}
        for _, r in rows
        if r["choice"] == "both_wrong" and r.get("rewrite")
    ]


def _print_jsonl(items):
    for item in items:
        print(json.dumps(item, ensure_ascii=False))


def main(argv):
    if len(argv) >= 2 and argv[0] == "validate":
        schema = load_schema()
        bad = 0
        for path in argv[1:]:
            for n, rec in read_jsonl(path):
                errs = validate_record(rec, schema)
                for e in errs:
                    print(f"{path}:{n}: {e}")
                bad += bool(errs)
        print("OK" if bad == 0 else f"{bad} invalid record(s)")
        return 0 if bad == 0 else 1
    if len(argv) == 3 and argv[0] == "agreement":
        print(json.dumps(agreement(read_jsonl(argv[1]), read_jsonl(argv[2])), ensure_ascii=False, indent=2))
        return 0
    if len(argv) == 2 and argv[0] == "gold":
        print(json.dumps(gold_scores(read_jsonl(argv[1])), ensure_ascii=False, indent=2))
        return 0
    if len(argv) == 2 and argv[0] == "export-dpo":
        _print_jsonl(export_dpo(read_jsonl(argv[1])))
        return 0
    if len(argv) == 2 and argv[0] == "export-sft":
        _print_jsonl(export_sft(read_jsonl(argv[1])))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
