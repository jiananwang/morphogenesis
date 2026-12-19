# MOR-MS009B current run status

**Status: SUSPEND.** The first Evolution request and the one owner-authorized resumption attempt both returned HTTP 503 Service Unavailable. Provider completion and actual billing are UNKNOWN for both. Their generation attempts remain counted, and both full reservations remain in the ledger.

The owner-amended limits are JPY 2,000 total, JPY 1,600 rate fuse, 300,000 counted input tokens total and for arm B, 14 maximum generation requests, and the unchanged 55,000-token per-request output ceiling. Two attempts have used 295,310 counted input tokens, 110,000 output tokens of ceiling, and USD 1.267965 in reservations (about JPY 253.59 at the frozen planning FX). Actual billed cost remains UNKNOWN. No further request is authorized by the resumption amendment.

The repeated prompt passed leakage audit. Docker Engine 29.10.2 was available, the public isolation setup probe passed all 10 checks, and the 28-test offline regression passed. The probe tested executor setup only. **No candidate code ran and no candidate implementation was validated.** The first request's incomplete status remains preserved, as does the new incomplete attempt in `runs/20261219T205754Z/calls/02-evolution-resumption/`.

No formal controlled experiment was started. MS008C was not accessed and PR #1 was not merged. See `runs/20261219T205754Z/` for the owner amendment, budgets, gates, requests, errors, logs, hashes, and regression attempt history.
