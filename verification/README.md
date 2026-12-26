# Verify the review edition

Run this command from the root of a clean checkout with Python 3.10 or newer. The reference run used Python 3.12 on macOS.

```sh
python3 -IS verification/verify_collection.py
```

The replay uses the standard library, works offline and makes no model calls. It runs the supplied Python programs with assertions enabled. Programs that regenerate the literature tables work in a temporary copy. The original evidence stays in place.

| Check | What it compares |
| --- | --- |
| [Release manifest](../MANIFEST.sha256) | File inventory and SHA-256 digests, including the Reader. The script also checks the 104 page markers, eleven PDFs and their TeX sources. |
| [Geometry](../experiments/01-geometry/) | 66 observations against counts and means in 108 summary rows, plus the archived counterexample and revised calculation. |
| [Literature pilot](../experiments/02-literature/) | 181 frozen files, 104 rating IDs, 13 author demonstrations, the urn identities, two supplements and eight regenerated outputs. Floating-point examples are compared through ten decimal places. |
| [Survey](../experiments/03-survey/) | 100 attempts and 40 responses against the original records, plus the index and 25 reading copies against the eight sessions. |
| [Development](../experiments/04-development/) and [replication](../experiments/05-replication/) | The 64 entailment judgments, 64 paired ratings, 32 calibration answers and 114 archived local model calls against the assignments and reported results. |
| [Papers](../papers/) and [headlines](../headlines/) | The supplied finite examples, numerical bounds and the arithmetic behind the fictional coverage. |

A successful run ends with `All requested collection checks passed.` The preceding line reports whether both Lean checks ran. Add `--require-lean` to require a local Lean 4.24.0 installation. Run `sh verification/lean_check.sh` for those two files alone. The [urn lemmas](../papers/01-urn/explainer/lean/Cutoff.lean) assume a probability bound. The [permutation lemma](../experiments/03-survey/illustration/Six.lean) assumes a recurrence.

For detailed pilot and survey output, run `python3 -IS verification/reproduce.py`. For the supplementary checks during editing, use `python3 -IS verification/verify_collection.py --supplement-only`. This skips the outer manifest and the detailed pilot, urn, survey and Lean replays.

## Rebuild separately

Verify the checkout before rebuilding. Each manuscript has a standalone `main.tex`. Compile in a separate copy, for example with `tectonic study/main.tex`. TeX dependencies and generated PDF bytes can vary across installations.

To combine the eleven supplied PDFs, install `pypdf`, `pypdfium2`, `Pillow` and `reportlab` in a separate environment. Choose an unused output path outside the checkout.

```sh
python3 verification/build_reader.py /tmp/Frontier-10-copy.pdf
```

The builder checks internal navigation and compares rendered page bodies with the source PDFs. Release hashes identify the supplied bytes. They cannot authenticate authorship or timing. Replaying the records cannot establish mathematical correctness, priority, independent review or human behavior.
