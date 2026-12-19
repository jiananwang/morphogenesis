# MS008D budget proposal — ¥500 hard cap

This proposal covers up to two task-feedback boundaries, evolution and separate introspection calls, deterministic Java execution, and one bounded retry per failed model attempt. It is not authorization. No calls have been made.

## Configuration

- Model: verified Gemini Helium, HIGH reasoning, exact returned version recorded per call.
- Expected 8 completed generation calls (worker predict/review × 2 tasks; one evolution/introspection cycle per boundary). Up to three evolution/introspection cycles per feedback batch are permitted; the hard maximum is 16 generation calls total. Count-token requests, failures and retries are also logged, but do not authorize extra generation calls.
- Maximum output: 12,000 tokens per call where supported; no target consumption.
- Dynamic reservation from `countTokens` before generation. Archive cached-input tokens if returned; unknown otherwise.
- Rate-based fuse uses archived planning rates: USD 1.50/M input, USD 7.50/M reasoning plus visible output, and conservative ¥200/USD. Stop before a call if its worst-case output reservation would cross ¥400. The outer hard cap is ¥500; preserve ¥100 uncertainty buffer.
- Token/cost ceilings are resource protections, not optimization objectives. Reduce scope rather than raise the cap.
- Expected range: ¥100–¥300; conservative worst case: ¥500. Estimates exclude human attention and cannot predict provider cache discounts or invoice billing. Actual bill is recorded only from billing export/owner report.

The owner approved the JPY 500 cap. Suspend if actual provider pricing/config differs from this frozen proposal.

The first authorized attempt consumed four generation calls and an estimated USD 0.2414085 (JPY 48.2817 at the planning conversion). These are rate-based estimates only; invoice cost remains UNKNOWN. The global ledger carries this forward, leaving about JPY 351.72 to the JPY 400 estimate fuse and preserving the outer JPY 500 cap. The maximum 16 generation calls is global across retries; 4 have been used, so no more than 12 remain.
