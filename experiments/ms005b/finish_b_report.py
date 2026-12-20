"""Send B's already-prepared R1 report, with a pre-reserved USD budget."""
import hashlib
import json
import os
from pathlib import Path
import time
import urllib.error
import urllib.request

ROOT = Path("evidence/B-R1-expanded-03")
PLAN_INPUT = ROOT / "r1-plan-input.txt"
PLAN_RESULT = ROOT / "plan/result.json"
RUNNER_RAW = ROOT / "runner/raw.jsonl"
OLD_REPORT_INPUT = ROOT / "report/input.txt"
DEST = ROOT / "report-retry"
MODEL = "gemini-helium"
MAX_OUTPUT = 55_000
INPUT_GUARD = 18_000
TIMEOUT = 180
CAP_USD = 1.0
PRIOR_SUCCESS_USD = 0.127785
PRIOR_UNMETERED_402_RESERVE_USD = 0.20
PLAN_ACTUAL_ESTIMATE_USD = json.loads((ROOT / "plan/cost.json").read_text())["estimated_usd"]
INPUT_RATE = 1.50
OUTPUT_RATE = 7.50


def save(path, data):
    with Path(path).open("x", encoding="utf8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")


def usd(tokens_in, tokens_out):
    return (tokens_in * INPUT_RATE + tokens_out * OUTPUT_RATE) / 1_000_000


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def post(method, body):
    key = (os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY") or "").strip()
    if not key:
        raise RuntimeError("Gemini API key unavailable")
    data = json.dumps(body, ensure_ascii=False).encode()
    if key.encode() in data:
        raise RuntimeError("credential found in API body")
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:{method}", data,
        {"x-goog-api-key": key, "Content-Type": "application/json"})
    try:
        with urllib.request.build_opener(NoRedirect).open(req, timeout=TIMEOUT) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        save(DEST / "failure.json", {"method": method, "http_status": error.code})
        raise RuntimeError(f"{method} returned HTTP {error.code}; no retry") from None


def main():
    if DEST.exists():
        raise RuntimeError(f"report retry directory already exists: {DEST}")
    DEST.mkdir()
    original = PLAN_INPUT.read_text(encoding="utf8")
    boundary = "\nRound 1 of 3. "
    if boundary not in original:
        raise RuntimeError("original B round prompt boundary missing")
    investigator_prompt = original.split(boundary, 1)[0]
    plan = json.loads(json.loads(PLAN_RESULT.read_text())["text"])
    rows = [json.loads(line) for line in RUNNER_RAW.read_text().splitlines()]
    prompt = investigator_prompt + "\nYour proposal: " + json.dumps(plan, ensure_ascii=False) + \
        "\nRunner observations: " + json.dumps(rows, ensure_ascii=False) + """
Return JSON {"judgments":{"case_id":"brief assessment for each observed case"},
"notes":"findings, supporting evidence, decisions and any work you want to retain",
"continue":true,"reason":"why stop or continue"}. Use a boolean. End by round 3.
Keep the report under 400 words."""
    if prompt.encode() != OLD_REPORT_INPUT.read_bytes():
        raise RuntimeError("reconstructed report prompt differs from the preserved B-only prompt")
    (DEST / "input.txt").write_bytes(prompt.encode())
    (DEST / "access.log").write_text(
        "Prompt reproduced byte-for-byte from B's own plan and B's own Java observations. "
        "It contains no A-arm output; Gemini receives no tools.\n", encoding="utf8")
    prior = PRIOR_SUCCESS_USD + PRIOR_UNMETERED_402_RESERVE_USD + PLAN_ACTUAL_ESTIMATE_USD
    worst = prior + usd(INPUT_GUARD, MAX_OUTPUT)
    reservation = {"approved_total_cap_usd": CAP_USD,
                   "prior_success_estimate_usd": PRIOR_SUCCESS_USD,
                   "reserve_for_prior_unmetered_402_usd": PRIOR_UNMETERED_402_RESERVE_USD,
                   "B_plan_actual_estimate_usd": PLAN_ACTUAL_ESTIMATE_USD,
                   "report_input_guard_tokens": INPUT_GUARD,
                   "report_output_limit_tokens": MAX_OUTPUT,
                   "report_worst_case_usd": round(usd(INPUT_GUARD, MAX_OUTPUT), 9),
                   "combined_worst_case_usd": round(worst, 9),
                   "fits_authorized_limit": worst <= CAP_USD,
                   "rates_usd_per_million": {"input": INPUT_RATE, "candidate_and_thinking": OUTPUT_RATE}}
    save(DEST / "budget-reservation.json", reservation)
    if worst > CAP_USD:
        raise RuntimeError("report worst-case reservation exceeds USD 1.00")
    body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {"thinkingConfig": {"thinkingLevel": "HIGH"},
                                 "maxOutputTokens": MAX_OUTPUT,
                                 "responseMimeType": "application/json"}}
    save(DEST / "request.json", body)
    count = post("countTokens", {"contents": body["contents"]}).get("totalTokens")
    save(DEST / "count.json", {"totalTokens": count})
    if type(count) is not int or count > INPUT_GUARD:
        raise RuntimeError(f"report input count {count!r} exceeds guard; generation not sent")
    started = time.time()
    response = post("generateContent", body)
    candidate = response.get("candidates", [{}])[0]
    output = "".join(part.get("text", "") for part in candidate.get("content", {}).get("parts", [])
                     if not part.get("thought"))
    usage = response.get("usageMetadata", {})
    result = {"model": response.get("modelVersion"), "responseId": response.get("responseId"),
              "start_unix": started, "seconds": time.time()-started,
              "finish": candidate.get("finishReason"), "usage": usage, "text": output}
    save(DEST / "result.json", result)
    input_tokens = usage.get("promptTokenCount", 0)
    output_tokens = usage.get("candidatesTokenCount", 0) + usage.get("thoughtsTokenCount", 0)
    actual = usd(input_tokens, output_tokens)
    save(DEST / "cost.json", {"estimated_usd": round(actual, 9),
                              "input_tokens": input_tokens,
                              "candidate_and_thinking_tokens": output_tokens,
                              "combined_known_and_reserved_usd": round(prior+actual, 9)})
    print("report", result["model"], result["finish"], usage.get("totalTokenCount"),
          "estimated USD", f"{actual:.6f}", flush=True)
    if result["model"] != MODEL or result["finish"] != "STOP":
        raise RuntimeError("report did not finish normally; preserve it and stop")
    report = json.loads(output)
    expected_ids = {row["case_id"] for row in rows}
    if set(report.get("judgments", {})) != expected_ids or type(report.get("continue")) is not bool:
        raise RuntimeError("report structure/coverage invalid; preserve it and stop")
    summary = {"status": "B_R1_COMPLETE_EXPLORATORY",
               "model": MODEL, "reasoning": "HIGH", "service_tier": usage.get("serviceTier"),
               "plan_output_limit": 55_000, "report_output_limit": MAX_OUTPUT,
               "plan_estimated_usd": PLAN_ACTUAL_ESTIMATE_USD,
               "report_estimated_usd": round(actual, 9),
               "prior_success_estimate_usd": PRIOR_SUCCESS_USD,
               "reserve_for_unmetered_402_usd": PRIOR_UNMETERED_402_RESERVE_USD,
               "combined_known_and_reserved_usd": round(prior+actual, 9),
               "new_cases_proposed": len(plan["cases"]),
               "batch_total_cases": len(rows),
               "raw_equal": sum(row["raw_equal"] is True for row in rows),
               "raw_unequal": sum(row["raw_equal"] is False for row in rows),
               "B_investigator_continue_judgment": report["continue"],
               "independent_evaluation": "NOT_RUN",
               "human_attention": "UNKNOWN"}
    save(ROOT / "summary.json", summary)
    print("B round report completed; no further rounds dispatched", flush=True)


if __name__ == "__main__":
    main()
