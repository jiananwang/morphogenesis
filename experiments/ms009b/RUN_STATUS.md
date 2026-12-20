# MOR-MS009B current run status

**Status: SUSPEND.** Three Evolution generation attempts returned HTTP 503 Service Unavailable. Provider completion and actual billing are UNKNOWN for all three. All attempts remain counted and fully reserved.

The active monetary limits are JPY 2,000 total and JPY 1,600 rate fuse. The owner authorized continued execution. To fit the unchanged frozen prompt while preserving prior input reservations, the custodian selected 450,000 counted input tokens total and for arm B as the minimum workable ceiling. The generation maximum remains 14, and the per-request output ceiling remains 55,000 tokens. Three attempts have used 442,965 counted input tokens, 165,000 output tokens of ceiling, and USD 1.9019475 in reservations, about JPY 380.39 at the frozen planning FX. Actual billed cost remains UNKNOWN. The latest one-attempt authorization has been used. No further request is authorized by the current amendment.

The latest prompt audit passed. Docker Engine 29.10.2 was available and the public isolation setup probe passed all 10 checks. The 28-test offline regression passed. The probe tested executor setup only. **No candidate code ran and no candidate implementation was validated.** No formal controlled experiment started. MS008C was not accessed and PR #1 was not merged.

See `runs/20261220T011308Z/calls/03-evolution-explicit-continuation/` for the latest request and HTTP 503 record. All earlier attempts remain unchanged in their own call directories.
