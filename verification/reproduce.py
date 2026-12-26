"""Recheck the literature pilot, urn calculations and survey in isolation."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PILOT = ROOT / "experiments/02-literature"
SURVEY = ROOT / "experiments/03-survey"
URN = ROOT / "papers/01-urn/explainer"
PILOT_SHA256 = "400d5b547d3f11aefe01cb88d20aff54a34508c52c2a0d780c20141bef477111"
PIN = "leanprover/lean4:v4.24.0"


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def run(work, *cmd):
    result = subprocess.run(cmd, cwd=work, capture_output=True, text=True, encoding="utf-8",
                            timeout=150, env={**os.environ, "LC_ALL": "C"})
    if result.returncode:
        raise RuntimeError(f"{cmd}\n{result.stdout[-900:]}\n{result.stderr[-900:]}")
    return result.stdout


def py(work, *cmd):
    return run(work, sys.executable, "-ISB", "-X", "utf8", *cmd)


def normalize(text):
    # Last places of floating examples vary with Python and libm.
    return re.sub(r"(\.\d{10})\d+", r"\1", text)


def replay_pilot(tmp):
    # Keep the original archive's independent lock even when the release is repackaged.
    manifest = (PILOT / "MANIFEST.json").read_bytes()
    check(hashlib.sha256(manifest).hexdigest() == PILOT_SHA256, "Literature manifest changed")
    files = json.loads(manifest)["sha256"]
    check(len(files) == 181, "Literature file count")
    work = tmp / "archive"
    shutil.copytree(PILOT, work)
    # The audit verifies every digest, the individual locks and all 104 rating IDs.
    audit = py(work, ROOT / "verification/audit_study.py")
    print("Literature pilot matched 181 file digests and 104 rating IDs.")
    for line in audit.splitlines():
        if line.startswith(("initial ABC", "adjusted AB", "First ->", "all ABC")):
            print(line)

    reports = sorted((work / "analysis").glob("replay-*.json"))
    check(len(reports) == 14, "Expected 13 author reports and the urn supplement")
    for report in reports:
        recorded = json.loads(report.read_text(encoding="utf-8"))
        target = tmp / report.stem
        target.mkdir()
        shutil.copyfile(work / recorded["file"], target / "check.py")
        output = py(target, "check.py")
        check(recorded["code"] == 0 and normalize(output) == normalize(recorded["stdout"]), report.name)
    for script, expected in (("prefix", "prefix-detailed"), ("mean", "mean")):
        output = py(work, f"supplement/{script}.py")
        check(output == (work / f"analysis/{expected}.txt").read_text(encoding="utf-8"), script)
    print("13 author demonstrations, urn identities and two supplements replayed.")

    tables = ["INDEX.md"] + ["analysis/" + name for name in (
        "time.csv", "readers.csv", "pairs.csv", "context-comparison.csv",
        "ledger.csv", "metrics.json", "title-results.json",
    )]
    for name in tables:
        (work / name).unlink()  # Regenerate from scratch in the disposable copy.
    for cmd in ("index.py", "reader.py summarize", "pairs.py", "context_results.py",
                "ledger.py", "report_metrics.py"):
        py(work, *("tools/" + cmd).split())
    for name in tables:
        got, expected = (work / name).read_bytes(), (PILOT / name).read_bytes()
        if name.endswith(".json"):
            check(json.loads(got) == json.loads(expected), name)
        else:
            check(got == expected, name)
    print("Eight regenerated literature files match.")


def replay_urn_and_survey(tmp):
    for name, bounds in (("enclosure", "103202514123 103202864627"),
                         ("interpolation", "10320251471103 10320283442941")):
        out = py(tmp, URN / f"{name}.py")
        check(bounds in out, name)
        print(name, out.splitlines()[-1])
    for script in (URN / "clocks.py", SURVEY / "checks/witnesses.py", SURVEY / "illustration/counts.py"):
        print(py(tmp, script).strip())
    print(py(tmp, SURVEY / "audit.py").strip())
    print(py(tmp, SURVEY / "index.py", "--check").strip())
    print(py(tmp, SURVEY / "sensitivity.py").strip())


def installed_lean():
    # Avoid invoking an elan proxy that could initiate a download.
    home = Path(os.environ.get("ELAN_HOME", Path.home() / ".elan"))
    cached = home / "toolchains/leanprover--lean4---v4.24.0/bin/lean"
    if cached.is_file():
        return cached
    path = shutil.which("lean")
    if path:
        binary = Path(path)
        if not binary.with_name("elan").exists() and binary.resolve().name != "elan":
            return binary.resolve()
    return None


def check_lean(tmp, required):
    files = [
        (URN / "lean/Cutoff.lean", ("Urn.oneStep", "Urn.uniformBound")),
        (SURVEY / "illustration/Six.lean", ("sixBound",)),
    ]
    for source, _ in files:
        check(source.is_file() and source.with_name("lean-toolchain").read_text().strip() == PIN, source)
    lean = installed_lean()
    if not lean or not re.search(r"\bversion 4\.24\.0\b", run(tmp, lean, "--version")):
        if required:
            raise SystemExit("Lean 4.24.0 is required. Install it before running this offline check.")
        print("Lean 4.24.0 unavailable. Both formal checks skipped. Use --require-lean to require them.")
        return
    for source, names in files:
        shutil.copyfile(source, tmp / source.name)
        out = run(tmp, lean, source.name)
        check("sorryAx" not in out and all(f"'{name}' depends on axioms" in out for name in names), source)
        print(out.strip())
    print("Both Lean 4.24.0 checks passed.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-lean", action="store_true", help="require Lean 4.24.0")
    parser.add_argument("--lean-only", action="store_true", help="require and run just the two Lean checks")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as directory:
        tmp = Path(directory)
        if not args.lean_only:
            replay_pilot(tmp)
            replay_urn_and_survey(tmp)
        check_lean(tmp, args.require_lean or args.lean_only)


if __name__ == "__main__":
    main()
