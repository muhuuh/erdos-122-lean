"""Check both historical clustering claims using a local Mathlib build."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parent
LEAN = "leanprover/lean4:v4.33.1"
MATHLIB = "0df444a360eaa60ab8c11dca51a86af692955474"
HASHES = {
    "Statement.lean": "ac9f70550d6889bf5c426649dc9aa56ec8d3c2cdb8d3a15430f18bf2add0f253",
    "Proof.lean": "11cc3dac0a4248264591d777d9e0a3780bd212520364ecee66dc0e6f5f89d036",
}
GUARD = """
example : type_of% @_root_.OMA.S_erdos_122.main := _root_.OMA.solution
#print axioms OMA.solution
"""


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def main():
    require(len(sys.argv) == 2, "Usage: python verify.py PATH_TO_MATHLIB")
    lib = Path(sys.argv[1]).resolve()
    require((lib / ".lake/build/lib/lean/Mathlib.olean").is_file(),
            "Build the Mathlib cache first. See VERIFY.md.")
    rev = subprocess.check_output(["git", "-C", str(lib), "rev-parse", "HEAD"]).decode().strip()
    require(rev == MATHLIB, "Unexpected Mathlib revision")
    for name, digest in HASHES.items():
        data = (ROOT / "lean" / name).read_bytes()
        require(hashlib.sha256(data).hexdigest() == digest, "Changed input: " + name)
    # A Mathlib checkout may be standalone or a Lake dependency.
    deps = lib.parent if lib.parent.name == "packages" else lib / ".lake/packages"
    builds = [lib / ".lake/build/lib/lean"]
    packages = json.loads((lib / "lake-manifest.json").read_text(encoding="utf-8"))["packages"]
    for pkg in packages:
        path = deps / pkg["name"] / ".lake/build/lib/lean"
        if path.is_dir():
            builds.append(path)
    started = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="erdos122-") as temp:
        work = Path(temp)
        env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str, [work, *builds])),
                   ELAN_TOOLCHAIN=LEAN)
        def run(*args):
            p = subprocess.run(["lean", *args], cwd=work, env=env,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            output = p.stdout.decode("utf-8", errors="replace")
            if p.returncode:
                print(output[-5000:])
                raise SystemExit(p.returncode)
            return output
        version = run("--version").strip()
        require("version 4.33.1" in version, version)
        print(version, "\nMathlib", rev, flush=True)
        target = work / "OMAStatements/S_erdos_122.lean"
        target.parent.mkdir()
        shutil.copyfile(ROOT / "lean/Statement.lean", target)
        run("-j4", "-o", "OMAStatements/S_erdos_122.olean", "OMAStatements/S_erdos_122.lean")
        print("Compiled the target in a fresh directory.", flush=True)
        proof = (ROOT / "lean/Proof.lean").read_bytes()
        (work / "Checked.lean").write_bytes(proof + GUARD.encode("utf-8"))
        output = run("-j4", "Checked.lean")
        matches = re.findall(r"'OMA\.solution' depends on axioms:\s*\[([^\]]*)\]", output)
        require(len(matches) == 1, output[-1500:])
        axioms = {x.strip() for x in matches[0].split(",")}
        require(axioms == {"propext", "Classical.choice", "Quot.sound"}, repr(axioms))
        print("OMA.solution matches the target for both functions.")
        print("Axioms:", ", ".join(sorted(axioms)))
        print("Elapsed seconds:", round(time.monotonic() - started))


if __name__ == "__main__":
    main()
