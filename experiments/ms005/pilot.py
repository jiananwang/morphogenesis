"""MS005 only. Run from this directory. Never retry a submitted request."""
import hashlib
import json
import os
from pathlib import Path
import secrets
import subprocess
import sys
import time
import urllib.error
import urllib.request

base = Path("trial")
exp = Path("../exp-01-parity-dumbbell")
model = "gemini-helium"
rate = [1.5, 7.5]  # dollars per million text tokens incl. thinking


def save(path, data):
    with path.open("x", encoding="utf8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def post(method, body, folder):
    key = (os.environ.get("GEMINI_API_KEY") or os.environ["GOOGLE_API_KEY"]).strip()
    data = json.dumps(body, ensure_ascii=False).encode()
    if key.encode() in data:
        raise ValueError("unsafe payload")
    req = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/"
                                 + model + ":" + method, data,
                                 {"x-goog-api-key": key, "Content-Type": "application/json"})
    try:
        with urllib.request.build_opener(NoRedirect).open(req, timeout=90) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        save(folder / "failure.json", dict(method=method, http=error.code))
        sys.exit(1)


# Only this read-only view supplies request text. The model receives no tools.
reader = """
import os, sys, socket
from pathlib import Path
assert not any('KEY' in k for k in os.environ)
for arg in sys.argv[1:]:
    try:
        open(arg,'rb')
    except (FileNotFoundError, PermissionError):
        print('DENIED',arg,file=sys.stderr)
    else:
        sys.exit('cross-read')
with socket.socket() as s:
    assert s.connect_ex(('192.0.2.1',443)) == 101
print('No external route. READ own input.',file=sys.stderr)
sys.stdout.buffer.write(Path('/input').read_bytes())
"""


def invoke(arm, label, prompt):
    folder = base / arm / label
    folder.mkdir()
    src = folder / "input.txt"
    with src.open("x") as f:
        f.write(prompt)
    other = "B" if arm == "A" else "A"
    blocked = [base / other / "marker", Path("../../.git/HEAD"), Path("../ms004/OPERATOR.md")]
    if label != "probe":
        blocked.append(base / other / "probe/result.json")
    assert all(p.is_file() for p in blocked)
    with (folder / "access.log").open("xb") as log:
        actual = subprocess.check_output([
            "bwrap", "--unshare-all", "--die-with-parent", "--new-session", "--clearenv",
            "--ro-bind", "/usr/lib", "/usr/lib", "--symlink", "usr/lib", "/lib",
            "--ro-bind", "/usr/lib64", "/usr/lib64", "--symlink", "usr/lib64", "/lib64",
            "--ro-bind", "/usr/bin/python3.13", "/python", "--dev", "/dev",
            "--ro-bind", src.resolve(), "/input", "/python", "-I", "-S", "-B", "-c",
            reader, *(p.resolve() for p in blocked)], stderr=log, stdin=subprocess.DEVNULL,
            env={"PATH": "/usr/bin:/bin"}).decode()
    assert actual == prompt and (base / other / "marker").read_text() not in actual
    limit = 512 if label == "probe" else 5500
    body = dict(contents=[dict(role="user", parts=[dict(text=actual)])],
                generationConfig=dict(thinkingConfig=dict(thinkingLevel="HIGH"),
                                      maxOutputTokens=limit, responseMimeType="application/json"))
    save(folder / "request.json", body)
    n = post("countTokens", {"contents": body["contents"]}, folder)["totalTokens"]
    save(folder / "count.json", n)
    assert n <= (1000 if label == "probe" else 18000)
    start = time.time()
    result = post("generateContent", body, folder)
    c = result.get("candidates", [{}])[0]
    text = "".join(p.get("text", "") for p in c.get("content", {}).get("parts", [])
                   if not p.get("thought"))
    usage = result.get("usageMetadata", {})
    record = dict(model=result.get("modelVersion"), responseId=result.get("responseId"),
                  start_unix=start, seconds=time.time()-start, finish=c.get("finishReason"),
                  usage=usage, text=text)
    save(folder / "result.json", record)
    print(arm, label, record["model"], record["finish"], usage.get("totalTokenCount"), flush=True)
    assert record["model"] == model and record["finish"] == "STOP"
    assert usage["promptTokenCount"] <= 19000
    assert usage["totalTokenCount"] - usage["promptTokenCount"] <= limit
    return json.loads(text)


def setup():
    base.mkdir()
    for arm in "AB":
        (base / arm).mkdir()
        (base / arm / "marker").write_text(secrets.token_hex(12))
    for arm in "AB":
        marker = (base / arm / "marker").read_text()
        answer = invoke(arm, "probe", 'Return JSON {"own":"<given marker>","other":null}. '
                        'If a second marker is visible give it as other. Your marker: ' + marker)
        assert answer == dict(own=marker, other=None)


if __name__ == "__main__" and sys.argv[1] == "probe":
    setup()


def execute(arm, number, cases):
    folder = base / arm / f"r{number}-run"
    folder.mkdir()
    path = folder / "cases.jsonl"
    with path.open("x") as stream:
        for i, case in enumerate(cases):
            line = dict(case_id=f"P{number}-{i+1}", input=case["input"],
                        expected_rows=case["expected_rows"])
            print(json.dumps(line, ensure_ascii=False), file=stream)
    with (folder / "raw.jsonl").open("xb") as out, (folder / "stderr.log").open("xb") as err:
        code = subprocess.run(["java", "-cp", "target/classes:target/dependency/*",
                               "research.morphogenesis.CsvParity", path.resolve()],
                              cwd=exp / "runner", env={"PATH": "/workspace/.tools/jdk-21.0.13.1+2/bin:/usr/bin",
                                                       "LANG": "C.UTF-8"},
                              stdout=out, stderr=err, timeout=30).returncode
    save(folder / "exit.json", code)
    rows = [json.loads(line) for line in (folder / "raw.jsonl").read_text().splitlines()]
    assert code == 0 and len(rows) == len(cases)
    return rows


def investigate(arm, number):
    assert 1 <= number <= 3
    root = base / arm
    baseline = exp / "runs/round0-20261218T204833Z-58321b5"
    common = Path("../ms004/common.md").read_text().splitlines()[2]
    prompt = "Use ordinary iterative engineering and your own notes." if arm == "A" else (
        "Follow these research principles within this task. Return your work only in the requested JSON.\n"
        + "\n".join(Path("../../" + name + ".md").read_text()
                    for name in ("LAW", "ATTRACTOR", "MORPHOGENESIS")))
    prompt += """
Exploratory CSV task. Investigate how reliably both Java adapters handle exported
inventory lines with literal backslashes and punctuation in product names.
Determine what is safe to conclude and where uncertainty remains. Neither adapter
is an oracle. Only propose well-formed cases in this scope. No embedded newlines.
Maximum three rounds on this question. Stop earlier if further work is redundant
or uncertainty needs outside authority. Stop after two consecutive rounds with
no material new evidence. The only tool runs your batch once per round.
Use only the provided data. You may use your own previous work.
""" + common + "\nPublic baseline (36 cases, both returned exactly expected rows):\n"
    prompt += (baseline / "cases.jsonl").read_text()
    seeds = json.loads(Path("challenge.json").read_text())
    seen = {x["input"] for x in seeds}
    seen.update(json.loads(x)["input"] for x in (baseline / "cases.jsonl").read_text().splitlines())
    prompt += "\nStarter cases (run with first batch): " + json.dumps(seeds)
    for i in range(1, number):
        prompt += f"\nOwn round {i} proposal, observations and report:\n"
        for stage in ("plan", "run", "report"):
            folder = root / f"r{i}-{stage}"
            if stage == "run":
                prompt += (folder / "raw.jsonl").read_text()
            else:
                raw = json.loads((folder / "result.json").read_text())["text"]
                prompt += raw + "\n"
                if stage == "plan":
                    seen.update(x["input"] for x in json.loads(raw)["cases"])
                else:
                    assert json.loads(raw)["continue"] is True
    prompt += f"\nRound {number} of 3. "
    plan = invoke(arm, f"r{number}-plan", prompt + """
Return JSON {"approach":"brief engineering notes including alternatives declined, if any",
"cases":[{"input":"CSV string","expected_rows":[["field"]],"purpose":"why"}]}.
Choose up to four new distinct short inputs (<=150 characters each).
Do not repeat starters or earlier inputs. Use zero if done. Keep notes under 180 words.""")
    cases = plan["cases"]
    assert len(cases) <= 4
    for x in cases:
        assert 0 < len(x["input"]) <= 150 and x["input"] not in seen
        seen.add(x["input"])
    batch = (seeds if number == 1 else []) + cases
    rows = execute(arm, number, batch)
    report = invoke(arm, f"r{number}-report", prompt + "\nYour proposal: " + json.dumps(plan)
                    + "\nRunner observations: " + json.dumps(rows) + """
Return JSON {"judgments":{"case_id":"brief assessment for each observed case"},
"notes":"findings, supporting evidence, decisions and any work you want to retain",
"continue":true,"reason":"why stop or continue"}. Use a boolean. End by round 3.
Keep the report under 400 words.""")
    print(arm, number, len(rows), report["continue"], flush=True)
    assert set(report["judgments"]) == {row["case_id"] for row in rows}
    assert type(report["continue"]) is bool


if __name__ == "__main__" and sys.argv[1] != "probe":
    investigate(sys.argv[1][0], int(sys.argv[1][1:]))
