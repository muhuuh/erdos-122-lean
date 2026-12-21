"""Build the Lean 4.37.1 port and check both axiom reports. Run Comparator separately."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
NAMES = ["Erdos122.erdos_122.variants." + s for s in ("omega", "tau")]
AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def main():
    config = json.loads((ROOT / "comparator.json").read_text(encoding="utf-8"))
    if (config["challenge_module"], config["solution_module"]) != ("Statement", "Proof"):
        raise SystemExit("Unexpected Comparator modules")
    if config["theorem_names"] != NAMES or set(config["permitted_axioms"]) != AXIOMS:
        raise SystemExit("Unexpected targets or permitted axioms")
    for filename in ["lean/Statement.lean", "lean/Proof.lean", "comparator.json"]:
        print(filename, hashlib.sha256((ROOT / filename).read_bytes()).hexdigest(), flush=True)
    subprocess.run(["lake", "build", "Statement", "Proof"], cwd=ROOT, check=True)
    with tempfile.TemporaryDirectory(dir=ROOT) as folder:
        path = Path(folder) / "Check.lean"
        path.write_text("import Proof\n" + "".join("#print axioms " + n + "\n" for n in NAMES),
                        encoding="utf-8")
        run = subprocess.run(["lake", "env", "lean", str(path)], cwd=ROOT, check=True,
                             stdout=subprocess.PIPE, encoding="utf-8")
    print(run.stdout, end="")
    for name in NAMES:
        match = re.search("'" + re.escape(name) + r"' depends on axioms:\s*\[([^\]]*)\]", run.stdout)
        if not match or not {s.strip() for s in match[1].split(",")} <= AXIOMS:
            raise SystemExit("Missing or unexpected axiom report for " + name)
    print("Both axiom checks passed. Run Comparator separately in a clean checkout.")


if __name__ == "__main__":
    main()
