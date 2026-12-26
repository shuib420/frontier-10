"""Check the release inventory and replay the supplied diagnostics without model calls."""
import argparse
import csv
import hashlib
from itertools import product
import json
import os
from pathlib import Path
import re
from statistics import mean
import subprocess
import sys
import tempfile
from time import monotonic

ROOT = Path(__file__).resolve().parents[1]
PAPERS = (
    "01-urn", "02-shells", "03-entropy", "04-subsequences", "05-reinforcement",
    "06-parity", "07-trees", "08-cube", "09-differences", "10-planes",
)
GEOMETRY = ROOT / "experiments/01-geometry"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def verify_manifest():
    """Compare the inventory and digests before running any other scripts."""
    manifest = ROOT / "MANIFEST.sha256"
    require(not manifest.is_symlink(), "Unexpected symlink for MANIFEST.sha256")
    expected = {}
    for number, line in enumerate(manifest.read_text(encoding="utf-8").splitlines(), 1):
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        require(match, f"Malformed MANIFEST.sha256 line {number}")
        digest, name = match.groups()
        require(name not in expected, f"Duplicate manifest entry: {name}")
        expected[name] = digest

    # Mirror .gitignore without requiring Git or its metadata.
    files = set()
    for directory, folders, names in os.walk(ROOT):
        folders[:] = [d for d in folders if d not in {".git", ".venv", "__pycache__"}]
        for name in folders + names:
            path = Path(directory) / name
            require(not path.is_symlink(), f"Unexpected symlink: {path}")
        for name in names:
            if name in {".DS_Store", ".git"} or name.endswith((".aux", ".log", ".out", ".toc", ".synctex.gz")):
                continue
            path = Path(directory) / name
            if path != manifest:
                files.add(path.relative_to(ROOT).as_posix())
    require(files == expected.keys(),
            f"Manifest mismatch. Missing: {sorted(expected.keys() - files)[:5]}. "
            f"Unlisted: {sorted(files - expected.keys())[:5]}")
    for name, digest in expected.items():
        path = ROOT / name
        require(path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() == digest,
                f"SHA-256 mismatch: {name}")
    print(f"Manifest matches all {len(files)} release files.", flush=True)


def verify_manuscripts():
    def pdf_bytes(path):
        data = path.read_bytes()
        require(data.startswith(b"%PDF-") and data.rstrip().endswith(b"%%EOF"), path)
        return data

    for folder in [ROOT / "study", *(ROOT / "papers" / name for name in PAPERS)]:
        require((folder / "main.tex").stat().st_size, folder / "main.tex")
        pdf_bytes(folder / "main.pdf")
    reader = pdf_bytes(ROOT / "Frontier-10-Reader.pdf")
    # This pypdf assembly has one uncompressed page dictionary per page.
    # build_reader.py performs the separate rendering and navigation checks.
    require(len(re.findall(rb"/Type\s*/Page\b", reader)) == 104, "Expected 104 Reader page objects")
    print("Study, ten manuscripts and 104-page Reader present.", flush=True)


def verify_geometry():
    def rows(name):
        with (GEOMETRY / name).open(encoding="utf-8", newline="") as source:
            return list(csv.DictReader(source))

    items = [f"{i:02d}" for i in range(1, 11)]
    locked = [r["id"] for r in rows("ledger.csv") if r["stage"] == "locked"]
    require(sorted(locked) == items, "Geometry ledger")
    raw = rows("observations.csv")
    data = {(r["item"], r["stage"], r["arm"]): r for r in raw}
    require(len(raw) == 66 and data.keys() == set(product(items + ["KG"], "123", "LP")),
            "Geometry observations")
    measures = ("unsupported", "sensitivity", "confidence", "share", "importance", "recognition")
    required = set(product(("pilot", "control"), "123", measures, ("all", "unrecognized", "no_cues")))
    for row in rows("pilot-summary.csv"):
        key = tuple(row[k] for k in ("group", "stage", "measure", "subset"))
        require(key in required, key)
        required.remove(key)
        group, stage, measure, subset = key
        ids = items if group == "pilot" else ["KG"]
        pairs = [[data[i, stage, arm] for arm in "LP"] for i in ids]
        if subset == "unrecognized":
            pairs = [pair for pair in pairs if all(r["recognition"] == "0" for r in pair)]
        if subset == "no_cues":
            pairs = [pair for pair in pairs if all(r["cue"] == "False" for r in pair)]
        require(int(row["n"]) == len(pairs), key)
        for index, arm in enumerate(("literal", "pitch")):
            if pairs:
                require(float(row[arm]) == mean(int(pair[index][measure]) for pair in pairs), key)
            else:
                require(row[arm] == "", key)
    require(not required, f"Missing geometry summaries: {sorted(required)}")
    print("Geometry counts and arm means match all 108 summary rows.", flush=True)


def replay(script, *args):
    start = monotonic()
    with tempfile.TemporaryDirectory() as work:
        result = subprocess.run(
            [sys.executable, "-ISB", "-X", "utf8", str(ROOT / script), *args],
            cwd=work, capture_output=True, text=True, encoding="utf-8", timeout=300,
        )
    if result.returncode:
        raise RuntimeError(f"{script} failed\n{result.stdout[-600:]}\n{result.stderr[-1500:]}")
    require(result.stdout.strip(), f"No diagnostic output from {script}")
    print(f"Passed {script} ({monotonic() - start:.2f}s)", flush=True)
    return result.stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--supplement-only", action="store_true",
                         help="skip the manifest, literature pilot, survey and Lean replays")
    options.add_argument("--require-lean", action="store_true",
                         help="fail unless both Lean 4.24.0 checks pass")
    args = parser.parse_args()
    if sys.version_info < (3, 10):
        parser.error("The collection checks require Python 3.10 or newer. Python 3.12 is recommended.")
    if not args.supplement_only:
        verify_manifest()
    verify_manuscripts()
    verify_geometry()
    for paper in PAPERS[2:]:
        replay(f"papers/{paper}/check.py")
    for script in ("check", "counterexample", "revised"):
        output = replay(f"experiments/01-geometry/cut/{script}.py")
        if script == "counterexample":
            record = json.loads((GEOMETRY / "cut/counterexample-run.json").read_text(encoding="utf-8"))
            digest = hashlib.sha256((GEOMETRY / "cut/counterexample.py").read_bytes()).hexdigest()
            require(record["sha256"] == digest and record["exit"] == 0 and record["stdout"] == output,
                    "Geometry counterexample replay")
    for script in (
        "experiments/04-development/reviews/cover_test.py",
        "experiments/04-development/summarize.py",
        "headlines/chart.py",
        "headlines/by-lunchtime.py",
        "experiments/05-replication/reviews/urn.py",
        "experiments/05-replication/reviews/shells.py",
        "experiments/05-replication/reviews/walk.py",
        "experiments/05-replication/score.py",
    ):
        replay(script)
    if not args.supplement_only:
        flags = ["--require-lean"] if args.require_lean else []
        audit = replay("verification/reproduce.py", *flags)
        print("Checked 181 literature files, 104 rating IDs, the urn calculations and 25 survey notes.")
        print(audit.strip().splitlines()[-1])  # Explicit Lean pass or skip.
    print("All requested collection checks passed.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as error:
        raise SystemExit(f"Verification failed. {error}") from None
