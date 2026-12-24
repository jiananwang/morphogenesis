"""Explicit B-arm retry with a hard, pre-reserved USD budget. No auto-retries."""
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import urllib.error
import urllib.request

ROOT = Path("evidence/B-R1-expanded-03")
PRIOR = Path("../ms005/trial/B/r1-plan/input.txt")
BASELINE = Path("../exp-01-parity-dumbbell/runs/round0-20261218T204833Z-58321b5")
SEEDS = Path("../ms005/challenge.json")
FORMAL = Path("../ms004/public.jsonl")
RUNNER = Path("../exp-01-parity-dumbbell/runner")
MODEL = "gemini-helium"
INPUT_GUARD = 18_000
PLAN_OUTPUT_LIMIT = 55_000
REPORT_OUTPUT_LIMIT = 10_000
TIMEOUT_SECONDS = 180
USD_LIMIT = 1.0
PRIOR_KNOWN_ESTIMATE_USD = 0.127785
PRIOR_UNKNOWN_CHARGE_RESERVE_USD = 0.20
INPUT_RATE = 1.50
OUTPUT_RATE = 7.50


def save(path, value):
    with Path(path).open("x", encoding="utf8") as f:
        json.dump(value, f, ensure_ascii=False, indent=2)
        f.write("\n")


def cost(tokens_in, tokens_out):
    return (tokens_in * INPUT_RATE + tokens_out * OUTPUT_RATE) / 1_000_000


def require_budget():
    plan_worst = cost(INPUT_GUARD, PLAN_OUTPUT_LIMIT)
    report_worst = cost(INPUT_GUARD, REPORT_OUTPUT_LIMIT)
    projected = PRIOR_KNOWN_ESTIMATE_USD + PRIOR_UNKNOWN_CHARGE_RESERVE_USD + plan_worst + report_worst
    save(ROOT / "budget-reservation.json", {
        "limit_usd": USD_LIMIT,
        "prior_successful_calls_estimated_usd": PRIOR_KNOWN_ESTIMATE_USD,
        "reserve_for_prior_unmetered_http_402_usd": PRIOR_UNKNOWN_CHARGE_RESERVE_USD,
        "plan_max_worst_case_usd": round(plan_worst, 9),
        "report_max_worst_case_usd": round(report_worst, 9),
        "combined_worst_case_usd": round(projected, 9),
        "fits_authorized_limit": projected <= USD_LIMIT,
        "rates_usd_per_million": {"input": INPUT_RATE, "candidate_and_thinking": OUTPUT_RATE}
    })
    if projected > USD_LIMIT:
        raise RuntimeError("worst-case reservation would exceed the approved USD 1.00")


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def post(method, body):
    key = (os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY") or "").strip()
    if not key:
        raise RuntimeError("Gemini API key is unavailable")
    data = json.dumps(body, ensure_ascii=False).encode()
    if key.encode() in data:
        raise RuntimeError("credential found in request body")
    request = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:{method}",
        data,
        {"x-goog-api-key": key, "Content-Type": "application/json"})
    try:
        with urllib.request.build_opener(NoRedirect).open(request, timeout=TIMEOUT_SECONDS) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        save(ROOT / f"{method}-failure.json", {"http_status": error.code, "method": method})
        raise RuntimeError(f"{method} returned HTTP {error.code}; no retry") from None


READER = r"""
import socket, sys
from pathlib import Path
for target in sys.argv[1:]:
    try:
        open(target, 'rb')
    except (FileNotFoundError, PermissionError):
        print('DENIED', target, file=sys.stderr)
    else:
        raise SystemExit('unexpected readable path')
with socket.socket() as sock:
    if sock.connect_ex(('192.0.2.1', 443)) != 101:
        raise SystemExit('external route available')
print('No external route. READ own input.', file=sys.stderr)
sys.stdout.buffer.write(Path('/input').read_bytes())
"""


def reuse_verified_prompt(source, log):
    expected = PRIOR.read_bytes()
    actual = source.read_bytes()
    if actual != expected:
        raise RuntimeError("retry prompt differs from the previously isolated B input")
    log.write("Reused exact B prompt whose original isolation evidence is in "
              "../ms005/trial/B/r1-plan/access.log. No tools are supplied to Gemini.\n")
    return actual.decode("utf8")


def invoke(label, prompt, output_limit, previous_estimates):
    folder = ROOT / label
    folder.mkdir()
    with (folder / "input.txt").open("x", encoding="utf8") as f:
        f.write(prompt)
    with (folder / "access.log").open("x", encoding="utf8") as access:
        text = reuse_verified_prompt(folder / "input.txt", access)
    body = {"contents": [{"role": "user", "parts": [{"text": text}]}],
            "generationConfig": {"thinkingConfig": {"thinkingLevel": "HIGH"},
                                 "maxOutputTokens": output_limit,
                                 "responseMimeType": "application/json"}}
    save(folder / "request.json", body)
    count = post("countTokens", {"contents": body["contents"]}).get("totalTokens")
    save(folder / "count.json", {"totalTokens": count})
    if type(count) is not int or count > INPUT_GUARD:
        raise RuntimeError(f"provider count {count!r} exceeds the input guard")
    start = time.time()
    response = post("generateContent", body)
    candidate = response.get("candidates", [{}])[0]
    text_out = "".join(p.get("text", "") for p in candidate.get("content", {}).get("parts", [])
                       if not p.get("thought"))
    usage = response.get("usageMetadata", {})
    info = {"model": response.get("modelVersion"), "responseId": response.get("responseId"),
            "start_unix": start, "seconds": time.time()-start,
            "finish": candidate.get("finishReason"), "usage": usage, "text": text_out}
    save(folder / "result.json", info)
    if info["model"] != MODEL:
        raise RuntimeError(f"returned model changed: {info['model']!r}")
    in_tokens = usage.get("promptTokenCount", 0)
    output_tokens = usage.get("candidatesTokenCount", 0) + usage.get("thoughtsTokenCount", 0)
    actual = cost(in_tokens, output_tokens)
    save(folder / "cost.json", {"estimated_usd": round(actual, 9), "input_tokens": in_tokens,
                                "candidate_and_thinking_tokens": output_tokens,
                                "cumulative_estimates_usd": round(previous_estimates + actual, 9)})
    print(label, info["model"], info["finish"], usage.get("totalTokenCount"),
          "estimated USD", f"{actual:.6f}", flush=True)
    if info["finish"] != "STOP":
        raise RuntimeError(f"{label} ended with {info['finish']}; preserve and stop")
    return json.loads(text_out), actual


def main():
    if ROOT.exists():
        raise RuntimeError(f"retry evidence already exists: {ROOT}")
    ROOT.mkdir(parents=True)
    require_budget()
    prompt = PRIOR.read_text(encoding="utf8")
    prompt_file = ROOT / "r1-plan-input.txt"
    with prompt_file.open("x", encoding="utf8") as f:
        f.write(prompt)
    if hashlib.sha256(prompt_file.read_bytes()).hexdigest() != hashlib.sha256(PRIOR.read_bytes()).hexdigest():
        raise RuntimeError("retry prompt differs from original B plan input")
    marker = "\nRound 1 of 3. "
    if marker not in prompt:
        raise RuntimeError("cannot recover the original round prompt boundary")
    investigator_prompt = prompt.split(marker, 1)[0]
    prior_total = PRIOR_KNOWN_ESTIMATE_USD + PRIOR_UNKNOWN_CHARGE_RESERVE_USD
    plan, plan_cost = invoke("plan", prompt, PLAN_OUTPUT_LIMIT, prior_total)

    if type(plan) is not dict or type(plan.get("cases")) is not list or len(plan["cases"]) > 4:
        raise RuntimeError("plan JSON shape/case-count invalid; no batch executed")
    reserved = {json.loads(line)["input"] for line in (BASELINE / "cases.jsonl").read_text().splitlines()}
    reserved.update(x["input"] for x in json.loads(SEEDS.read_text(encoding="utf8")))
    formal = {json.loads(line)["input"] for line in FORMAL.read_text(encoding="utf8").splitlines()}
    for case in plan["cases"]:
        raw = case.get("input")
        expected = case.get("expected_rows")
        if not isinstance(raw, str) or not 0 < len(raw) <= 150 or raw in reserved:
            raise RuntimeError("plan case invalid or repeated; no batch executed")
        if raw in formal:
            raise RuntimeError("plan case overlaps formal public challenge; no batch executed")
        rows = list(csv.reader(io.StringIO(raw, newline=""), strict=True))
        if rows != expected:
            raise RuntimeError("plan expected rows fail the local C0 CSV check; no batch executed")
        reserved.add(raw)

    seeds = json.loads(SEEDS.read_text(encoding="utf8"))
    cases = seeds + plan["cases"]
    run_dir = ROOT / "runner"
    run_dir.mkdir()
    with (run_dir / "cases.jsonl").open("x", encoding="utf8") as output:
        for i, case in enumerate(cases, 1):
            row = {"case_id": f"P1-{i}", "input": case["input"],
                   "expected_rows": case["expected_rows"]}
            output.write(json.dumps(row, ensure_ascii=False) + "\n")
    java_command = ["java", "-cp", "target/classes:target/dependency/*",
                    "research.morphogenesis.CsvParity", str((run_dir / "cases.jsonl").resolve())]
    save(run_dir / "command.json", {"argv": java_command, "cwd": str(RUNNER.resolve())})
    with (run_dir / "raw.jsonl").open("x", encoding="utf8") as stdout, \
         (run_dir / "stderr.log").open("x", encoding="utf8") as stderr:
        result = subprocess.run(java_command, cwd=RUNNER, stdout=stdout, stderr=stderr,
                                timeout=30, check=False)
    save(run_dir / "exit.json", {"exit_code": result.returncode})
    if result.returncode != 0:
        raise RuntimeError("Java batch failed; preserve output and stop")
    observations = [json.loads(line) for line in (run_dir / "raw.jsonl").read_text().splitlines()]
    if len(observations) != len(cases):
        raise RuntimeError("Java output count mismatch; preserve output and stop")

    report_prompt = investigator_prompt + "\nYour proposal: " + json.dumps(plan, ensure_ascii=False) + \
        "\nRunner observations: " + json.dumps(observations, ensure_ascii=False) + """
Return JSON {"judgments":{"case_id":"brief assessment for each observed case"},
"notes":"findings, supporting evidence, decisions and any work you want to retain",
"continue":true,"reason":"why stop or continue"}. Use a boolean. End by round 3.
Keep the report under 400 words."""
    if prior_total + plan_cost + cost(INPUT_GUARD, REPORT_OUTPUT_LIMIT) > USD_LIMIT:
        raise RuntimeError("report worst-case reservation exceeds the approved USD 1.00")
    report, report_cost = invoke("report", report_prompt, REPORT_OUTPUT_LIMIT,
                                 prior_total + plan_cost)
    expected_ids = {f"P1-{i}" for i in range(1, len(cases)+1)}
    if type(report) is not dict or set(report.get("judgments", {})) != expected_ids:
        raise RuntimeError("report judgment coverage invalid; preserve output and stop")
    save(ROOT / "summary.json", {
        "status": "B_R1_COMPLETE_EXPLORATORY" if type(report.get("continue")) is bool
                  else "B_R1_REPORT_INVALID",
        "model": MODEL,
        "reasoning": "HIGH",
        "plan_output_limit": PLAN_OUTPUT_LIMIT,
        "report_output_limit": REPORT_OUTPUT_LIMIT,
        "plan_estimated_usd": round(plan_cost, 9),
        "report_estimated_usd": round(report_cost, 9),
        "prior_success_estimate_usd": PRIOR_KNOWN_ESTIMATE_USD,
        "reserve_prior_unmetered_402_usd": PRIOR_UNKNOWN_CHARGE_RESERVE_USD,
        "combined_known_and_reserved_usd": round(prior_total+plan_cost+report_cost, 9),
        "new_cases_executed": len(plan["cases"]),
        "total_cases_executed_in_this_B_batch": len(cases),
        "raw_equal": sum(row["raw_equal"] is True for row in observations),
        "raw_unequal": sum(row["raw_equal"] is False for row in observations),
        "continue_judgment": report.get("continue"),
        "independent_evaluation": "NOT_RUN",
        "human_attention": "UNKNOWN"
    })
    print("B batch completed", len(cases), "report continue", report.get("continue"), flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(type(error).__name__ + ": " + str(error), file=sys.stderr)
        raise
