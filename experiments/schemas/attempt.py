"""Usage: python attempt.py DIRECTORY COMMAND [ARG ...]. One directory per operation."""
import json
import subprocess
import sys
from pathlib import Path


def capture(root, command):
    root.mkdir(parents=True, exist_ok=True)
    number = 1
    while True:
        path = root / f"{number:04d}"
        try:
            path.mkdir()
            break
        except FileExistsError:
            number += 1
    print(path, flush=True)
    meta = {"argv": command, "cwd": str(Path.cwd()),
            "previous_attempt": f"{number-1:04d}" if number > 1 else None}
    with (path / "command.json").open("x") as file:
        json.dump(meta, file, indent=2)
        file.write("\n")
    with (path / "stdout.log").open("xb") as out, (path / "stderr.log").open("xb") as err:
        try:
            code = subprocess.run(command, stdout=out, stderr=err).returncode
        except OSError as exc:
            err.write(str(exc).encode())
            code = 127
    with (path / "exit.txt").open("x") as file:
        print(code, file=file)
    return code


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    sys.exit(capture(Path(sys.argv[1]), sys.argv[2:]))
