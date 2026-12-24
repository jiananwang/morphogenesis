"""MS007C repeat diagnostic. Uses Gemini, omits local output-token caps."""
import hashlib, json, os, subprocess, time, urllib.error, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
MS007B = REPO / "experiments/ms007b"
RUNS = HERE / "runs"
RUN_ID = os.environ.get("MS007C_RUN_ID", "0001")
RUN = RUNS / RUN_ID
RUNS.mkdir(exist_ok=True)
RUN.mkdir(exist_ok=True)
model = "gemini-helium"
api_key = os.environ.get("GEMINI_API_KEY", "").strip()
if not api_key:
    raise SystemExit("GEMINI_API_KEY is missing")

# Original packet renderer and frozen cases are loaded without changing MS007B.
import sys
sys.path.insert(0, str(MS007B))
from packets import render, workloads, config
arms = config["arms"]

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None
opener = urllib.request.build_opener(NoRedirect)
INPUT_RATE = 1.5
OUTPUT_RATE = 7.5
FX = 200
CAP_JPY = 500
PRIOR_USD = 0.7993815
LEDGER = {"cap_jpy": CAP_JPY, "fx_jpy_per_usd": FX,
          "cap_usd": CAP_JPY / FX, "prior_ms007b_estimated_usd": PRIOR_USD,
          "new_usage_estimated_usd": 0.0,
          "rates_usd_per_million": {"input": INPUT_RATE, "output_including_thinking": OUTPUT_RATE}}
LEDGER_PATH = RUN / "budget-ledger.json"

def save(path, value):
    with path.open("x", encoding="utf-8") as f:
        json.dump(value, f, ensure_ascii=False, indent=2)
        f.write("\n")

def post(method, body):
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{model}:{method}",
        data=json.dumps(body, ensure_ascii=False).encode(),
        headers={"x-goog-api-key": api_key, "Content-Type": "application/json"})
    with opener.open(req, timeout=300) as response:
        return json.load(response)

def call(folder, body):
    if folder.exists() and (folder / "result.json").exists():
        return
    folder.mkdir(parents=True, exist_ok=False)
    count = post("countTokens", {"contents": body["contents"]})
    prompt_tokens = count["totalTokens"]
    remaining = LEDGER["cap_usd"] - LEDGER["prior_ms007b_estimated_usd"] - LEDGER["new_usage_estimated_usd"]
    input_cost = prompt_tokens * INPUT_RATE / 1_000_000
    output_allowance = max(0.0, remaining * 0.95 - input_cost)
    output_cap = int(output_allowance * 1_000_000 / OUTPUT_RATE)
    if output_cap < 1:
        save(folder / "budget-stop.json", {"remaining_usd": remaining, "prompt_tokens": prompt_tokens})
        raise RuntimeError("Approved 500 JPY budget fuse stopped before generation")
    body["generationConfig"]["maxOutputTokens"] = output_cap
    save(folder / "count.json", count)
    save(folder / "budget-reservation.json", {"prompt_tokens": prompt_tokens,
         "dynamic_output_cap": output_cap, "remaining_usd_before_call": remaining,
         "safety_buffer_fraction": 0.05})
    save(folder / "request.json", body)
    started = time.time()
    try:
        raw = json.dumps(post("generateContent", body), ensure_ascii=False).encode()
        (folder / "response.raw.json").write_bytes(raw)
        data = json.loads(raw)
        candidate = (data.get("candidates") or [{}])[0]
        parts = candidate.get("content", {}).get("parts", [])
        text = "".join(p.get("text", "") for p in parts if not p.get("thought"))
        usage = data.get("usageMetadata", {})
        out_tokens = usage.get("candidatesTokenCount", 0) + usage.get("thoughtsTokenCount", 0)
        cost = (usage.get("promptTokenCount", prompt_tokens) * INPUT_RATE + out_tokens * OUTPUT_RATE) / 1_000_000
        LEDGER["new_usage_estimated_usd"] += cost
        LEDGER["remaining_usd"] = LEDGER["cap_usd"] - LEDGER["prior_ms007b_estimated_usd"] - LEDGER["new_usage_estimated_usd"]
        LEDGER_PATH.write_text(json.dumps(LEDGER, ensure_ascii=False, indent=2) + "\n")
        save(folder / "cost.json", {"estimated_usd": cost, "estimated_jpy": cost * FX,
                                    "output_tokens_including_thinking": out_tokens})
        save(folder / "result.json", {
            "http_status": 200, "model": data.get("modelVersion"),
            "response_id": data.get("responseId"), "finish_reason": candidate.get("finishReason"),
            "usage": data.get("usageMetadata"), "text": text,
            "elapsed_seconds": time.time() - started})
        print(folder.relative_to(RUN), candidate.get("finishReason"),
              data.get("usageMetadata", {}).get("totalTokenCount"), flush=True)
        if candidate.get("finishReason") != "STOP" or not text.strip():
            raise RuntimeError(f"Incomplete generation preserved at {folder}")
    except Exception as exc:
        save(folder / "error.json", {"type": type(exc).__name__, "message": str(exc),
                                      "elapsed_seconds": time.time() - started})
        raise

def java_run(inputs):
    p = RUN / "java"
    p.mkdir()
    cases = p / "cases.jsonl"
    with cases.open("x", encoding="utf-8") as f:
        for case_id, value in inputs.items():
            f.write(json.dumps({"case_id": case_id, "input": value}, ensure_ascii=False) + "\n")
    runner = REPO / "experiments/exp-01-parity-dumbbell/runner"
    cmd = ["java", "-cp", "target/classes:target/dependency/*", "research.morphogenesis.CsvParity", str(cases.resolve())]
    save(p / "command.json", {"argv": cmd, "cwd": str(runner)})
    outputs=[]
    for name in ("raw", "repeat"):
        with (p / f"{name}.jsonl").open("xb") as out, (p / f"{name}.log").open("xb") as err:
            result = subprocess.run(cmd, cwd=runner, stdout=out, stderr=err, timeout=60)
        save(p / f"{name}.exit.json", {"code": result.returncode})
        if result.returncode != 0:
            raise RuntimeError(f"Java {name} execution failed with {result.returncode}")
        outputs.append((p / f"{name}.jsonl").read_bytes())
    if outputs[0] != outputs[1]:
        raise RuntimeError("Java repeated execution differs")
    (p / "raw.sha256").write_text(hashlib.sha256(outputs[0]).hexdigest() + "  raw.jsonl\n")
    rows = [json.loads(line) for line in outputs[0].splitlines()]
    if [(r["case_id"], r["input"]) for r in rows] != list(inputs.items()):
        raise RuntimeError("Java output identity mismatch")
    return rows

# Freeze exact packets before paid generation requests. Dynamic output caps enforce the remaining 500 JPY fuse.
if LEDGER_PATH.exists():
    LEDGER.update(json.loads(LEDGER_PATH.read_text()))
else:
    save(LEDGER_PATH, LEDGER)
workload = workloads["fresh"]
specdir = RUN / "frozen"
specdir.mkdir(exist_ok=True)
for arm in arms:
    body, trace = render(arm, workload)
    body["generationConfig"] = {"thinkingConfig": {"thinkingLevel": "HIGH"}}
    reqfile = specdir / f"{arm}.predict.request.json"
    if reqfile.exists():
        if json.loads(reqfile.read_text()) != body:
            raise RuntimeError(f"Frozen request changed: {reqfile}")
    else:
        save(reqfile, body)
    tracefile = specdir / f"{arm}.trace.json"
    if not tracefile.exists():
        save(tracefile, trace)
for arm in arms:
    call(RUN / "predict" / arm, json.loads((specdir / f"{arm}.predict.request.json").read_text()))
rows = java_run(workload)
for arm in arms:
    pred = json.loads((RUN / "predict" / arm / "result.json").read_text())["text"]
    body, trace = render(arm, workload, prior=pred, observations=rows)
    body["generationConfig"] = {"thinkingConfig": {"thinkingLevel": "HIGH"}}
    reqfile = specdir / f"{arm}.review.request.json"
    if reqfile.exists():
        if json.loads(reqfile.read_text()) != body:
            raise RuntimeError(f"Frozen review request changed: {reqfile}")
    else:
        save(reqfile, body)
    tracefile = specdir / f"{arm}.review.trace.json"
    if not tracefile.exists():
        save(tracefile, trace)
for arm in arms:
    call(RUN / "review" / arm, json.loads((specdir / f"{arm}.review.request.json").read_text()))
