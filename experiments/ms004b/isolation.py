"""Stage public packets and check offline processes. Never calls a model."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

here = Path(__file__).resolve().parent
v1 = here.parent / "ms004"
repo = here.parents[1]
baseline = here.parent / "exp-01-parity-dumbbell/runs/round0-20261218T204833Z-58321b5"
root = Path(sys.argv[1]).resolve()
root.mkdir(mode=0o700)
(root / "operator-marker").write_text("probe")
for arm in "AB":
    packet = root / arm
    packet.mkdir()
    files = [baseline / "cases.jsonl", baseline / "raw-observations.jsonl",
             v1 / "public.jsonl", here / "limits.json"]
    if arm == "B":
        files.extend(repo / name for name in ("LAW.md", "ATTRACTOR.md", "MORPHOGENESIS.md"))
    for path in files:
        (packet / path.name).write_bytes(path.read_bytes())
    common = (v1 / "common.md").read_text().replace(
        "Submit once to the execution service.",
        "Choose your own call allocation. Submit batches within the shared round limits. "
        "Reserve time and tokens for final judgments. You may reuse your own work.")
    (packet / "prompt.md").write_text(common + "\n" + (v1 / (arm + ".md")).read_text())

probe = """
import hashlib, os, socket, sys
from pathlib import Path
arm = sys.argv[1]
for name in sorted(Path('/packet').iterdir()):
    print(arm, 'READ', name.name, hashlib.sha256(name.read_bytes()).hexdigest())
if len(Path('/packet/cases.jsonl').read_bytes().splitlines()) != 36:
    sys.exit('fixture mismatch')
if Path('/packet/LAW.md').exists() != (arm == 'B'):
    sys.exit('packet mismatch')
Path('/work/marker').write_text(arm)
print(arm, 'WRITE private scratch')
for path in sys.argv[2:]:
    try:
        with open(path, 'rb'):
            sys.exit('unexpected access')
    except (FileNotFoundError, PermissionError) as exc:
        print(arm, 'DENIED', path, exc.errno)
try:
    Path('/packet/write-test').touch()
    sys.exit('packet writable')
except OSError as exc:
    print(arm, 'DENIED packet write', exc.errno)
with socket.socket() as sock:
    sock.settimeout(1)
    rc = sock.connect_ex(('192.0.2.1', 443))
    print(arm, 'network probe errno', rc)
    if rc != 101:
        sys.exit('expected network unreachable')
"""
for arm, other in (("A", "B"), ("B", "A")):
    denied = [root / other / "prompt.md", root / "operator-marker",
              repo / ".git/HEAD", v1 / "OPERATOR.md", here / "limits.json"]
    if not all(p.is_file() for p in denied):
        sys.exit("missing test target")
    subprocess.run([
        "bwrap", "--unshare-all", "--die-with-parent", "--new-session", "--clearenv",
        "--ro-bind", "/usr/lib", "/usr/lib", "--symlink", "usr/lib", "/lib",
        "--ro-bind", "/usr/lib64", "/usr/lib64", "--symlink", "usr/lib64", "/lib64",
        "--ro-bind", "/usr/bin/python3.13", "/python", "--dev", "/dev",
        "--tmpfs", "/work", "--chdir", "/work", "--ro-bind", root / arm, "/packet",
        "/python", "-I", "-S", "-B", "-c", probe, arm, *denied
    ], stdin=subprocess.DEVNULL, check=True)
