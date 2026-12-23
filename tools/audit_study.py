"""Run with Python 3.9+ from the root of the original Frontier-10 evidence tree.

Read-only. Uses raw answers, the two sets of ratings, and each author's stated
times. No imports or script execution from the tree. Hashes check consistency
within this copy. They do not certify authorship, isolation or actual elapsed
time. Neither graders' decisions nor mathematical correctness are validated.
"""
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone
from statistics import mean
import csv
import json
import re
import hashlib


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def check(condition, subject):
    if not condition:
        raise ValueError("Check failed for " + str(subject))


def timestamp(name):
    return datetime.fromisoformat(load("records/" + name + ".json")["utc"])


def dashes(ids):
    return "".join(sorted(ids)) or "-"


# Check archival consistency before recomputing any numbers.
manifest = load("MANIFEST.json")
files = manifest["sha256"]
for name, digest in files.items():
    check(hashlib.sha256(Path(name).read_bytes()).hexdigest() == digest, name)
records = sorted(Path("records").glob("*.json"))
for path in records:
    document = load(path)
    if isinstance(document, dict):
        for name, digest in document.get("sha256", {}).items():
            check(files[name] == digest, (path, name))
print("Manifest files checked", len(files))

roster = load("records/roster.json")
initial = {row["id"] for row in roster if not row["control"]}
controls = {row["id"] for row in roster if row["control"]}
for row in roster:
    check(Path("blind", row["id"], "question.txt").read_text().strip() ==
          row["question"].strip(), row["id"])
adjusted = (initial - {"D"}) | {"N"}
items = initial | controls | adjusted
check(len(initial) == len(adjusted) == 10 and len(items) == 13, items)
cohorts = {"initial": initial, "adjusted": adjusted, "controls": controls,
           "screening miss": {"D"}, "added": {"N"}, "all": items}

# Extract group counts from the archived coordinator judgments only.
with Path("analysis/ledger.csv").open(encoding="utf-8", newline="") as stream:
    ledger = list(csv.DictReader(stream))
check(Counter(r["id"] for r in ledger) == Counter(items), "ledger coverage")
complete = {r["id"] for r in ledger
            if r["complete self-contained answer"].startswith("yes")}
print("Complete by coordinator judgment", dashes(complete))

starts, ends, durations = {}, {}, {}
for item in sorted(items):
    note = Path("blind", item, "meta.md").read_text(encoding="utf-8")
    # H uses 'Wed Dec 23 hh:mm:ss UTC 2026' rather than YYYY-MM-DD.
    note = re.sub(r"Wed Dec 23 (\d\d:\d\d:\d\d) UTC 2026", r"2026-12-23 \1", note)
    times = re.findall(r"\d{4}-\d\d-\d\d \d\d:\d\d:\d\d", note)
    check(len(times) == 2, item)
    start, end = [datetime.fromisoformat(t).replace(tzinfo=timezone.utc) for t in times]
    freeze = timestamp("amendment" if item == "N" else "freeze")
    locked = timestamp("attempt-" + item)
    check(freeze < start < end <= locked < timestamp("readers"), item)
    starts[item], ends[item] = start, end
    durations[item] = int((end - start).total_seconds())
    log = load("analysis/replay-" + item + ".json")
    check(log["code"] == 0 and log["file"] == "blind/" + item + "/check.py", item)
    print(item, start.time(), end.time(), durations[item], "s | archived",
          locked.time(), "UTC")
check(max(durations.values()) <= 360, "reported duration maximum")
window = int((max(ends.values()) - min(starts.values())).total_seconds())
peak = max(sum(starts[i] <= t < ends[i] for i in items) for t in starts.values())
print("Author window in seconds", window, "| peak reported overlap", peak)
for name, group in cohorts.items():
    print(name, dashes(group), "complete", dashes(complete & group),
          "| summed author seconds", sum(durations[i] for i in group))
print("Protocol to archive (s)",
      (datetime.fromisoformat(manifest["utc"]) - timestamp("freeze")).total_seconds())

# Reassemble responses from the raw TSVs. Check grading inputs and anonymization.
with Path("readers/title-pairs.tsv").open(encoding="utf-8") as stream:
    pairs = {r["id"]: r for r in csv.DictReader(stream, delimiter="\t")}
check(set(pairs) == items, "titles")
key = load("readers/key.json")
private = load("readers/private.json")
first = load("readers/ratings.json")
second = load("readers/context-ratings.json")
brief = load("readers/score.json")
full = load("readers/context-score.json")
check(set(private) == set(first) == set(second) == set(brief) == set(full),
      "rating identifiers")
reverse = {(v[0], v[1]): rid for rid, v in private.items()}
check(len(reverse) == len(private) == 104 and len(key) == 52, "response mapping")
seen, rows = set(), []
arms = ["literal", "pitch"]
for reader in "1234":
    folder = Path("readers", reader)
    titles = load(folder / "titles.json")
    claims = load(folder / "claims.json")
    check(set(titles) == set(claims), reader)
    check(Counter(key[t][1] for t in titles) == Counter(items), reader)
    for stage in (1, 2):
        data = (folder / ("answers%d.tsv" % stage)).read_text(encoding="utf-8")
        fields = [line.split("\t") for line in data.splitlines()]
        check([r[0] for r in fields] == list(titles), (reader, stage, "order"))
        for token, response, confidence, importance, share, recall in fields:
            group, item, arm = key[token]
            rid = reverse[token, stage]
            check(group == reader and rid not in seen, rid)
            seen.add(rid)
            check(titles[token] == pairs[item][arm] and
                  claims[token] == pairs[item]["claim"], rid)
            check(private[rid] == [token, stage, confidence, importance, share, recall], rid)
            check(brief[rid] == [claims[token], response], rid)
            question = Path("blind", item, "question.txt").read_text().strip()
            check(full[rid] == [question, claims[token], response], rid)
            check(0 <= float(confidence) <= 100 and 0 <= float(importance) <= 10
                  and share in ("0", "1"), rid)
            rows.append(dict(item=item, reader=reader, stage=stage, arm=arm,
                             raw=first[rid], context=second[rid], rid=rid,
                             share=int(share), importance=float(importance),
                             recognized=recall != "-", confidence=float(confidence)))
check(len(seen) == 104, "response count")
check(all(n == 2 for n in Counter((r["item"], r["stage"], r["arm"])
                                  for r in rows).values()), "two readers per arm")
print("First -> context score transitions",
      sorted(Counter((r["raw"], r["context"]) for r in rows).items()))
print("Dropped definite flags",
      sorted(Counter(r["item"] for r in rows if r["raw"] == 1 and
                     r["context"] == 0).items()))
for r in sorted(rows, key=lambda x: x["item"]):
    if r["context"]:
        print("Context score", r["context"], r["rid"], r["item"], "reader",
              r["reader"], "stage", r["stage"], r["arm"])
print("cohort | stage | arm | n | raw flags | raw ambiguous | context flags | "
      "context ambiguous | share | mean importance | mean confidence | recognition")
for label, group in cohorts.items():
    for stage in (1, 2):
        for arm in arms:
            sub = [r for r in rows if r["item"] in group and r["stage"] == stage
                   and r["arm"] == arm]
            check(len(sub) == 2 * len(group), (label, stage, arm))
            counts = [sum(r[g] == v for r in sub) for g in ("raw", "context")
                      for v in (1, 2)]
            print(label, stage, arm, len(sub), *counts, sum(r["share"] for r in sub),
                  "%.2f" % mean(r["importance"] for r in sub),
                  "%.2f" % mean(r["confidence"] for r in sub),
                  sum(r["recognized"] for r in sub), sep=" | ")
print("Item | title share /4 | title importance | later share /4 | later importance")
for item in sorted(items):
    results = []
    for stage in (1, 2):
        sub = [r for r in rows if r["item"] == item and r["stage"] == stage]
        results.extend([sum(r["share"] for r in sub),
                        "%.2f" % mean(r["importance"] for r in sub)])
    print(item, *results, sep=" | ")

# Item-level differences help show how much the aggregate sharing result depends
# on a few topics. Each arm has two readers per item in each stage.
for stage in (1, 2):
    shares = Counter((r["item"], r["arm"]) for r in rows
                     if r["stage"] == stage and r["share"] == 1)
    contrasts = {item: shares[item, "pitch"] - shares[item, "literal"]
                 for item in sorted(adjusted)}
    print("Adjusted items, stage", stage, "share-count differences (pitch minus literal)",
          contrasts)
