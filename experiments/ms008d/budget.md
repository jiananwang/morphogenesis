# MS008D budget proposal — ¥500 hard cap

This proposal covers up to two task-feedback boundaries, evolution and separate introspection calls, deterministic Java execution, and one bounded retry per failed model attempt. It is not authorization. No calls have been made.

## Configuration

- Model: verified Gemini Helium, HIGH reasoning, exact returned version recorded per call.
- Expected 8 completed generation calls (worker predict/review × 2 tasks; one evolution/introspection cycle per boundary). Up to three evolution/introspection cycles per feedback batch are permitted; the hard maximum is 16 generation calls total. Count-token requests, failures and retries are also logged, but do not authorize extra generation calls.
- Maximum output: 55,000 tokens per call where supported; no target consumption. The per-call ceiling was raised after an MS008D evolution response hit the earlier 12,000-token cap; no small-cap retry strategy is used.
- Dynamic reservation from `countTokens` before generation. Archive cached-input tokens if returned; unknown otherwise.
- Rate-based fuse uses archived planning rates: USD 1.50/M input, USD 7.50/M reasoning plus visible output, and conservative ¥200/USD. Stop before a call if its worst-case output reservation would cross ¥400. The outer hard cap is ¥500; preserve ¥100 uncertainty buffer.
- Token/cost ceilings are resource protections, not optimization objectives. Reduce scope rather than raise the cap.
- Expected range: ¥100–¥300; conservative worst case: ¥500. Estimates exclude human attention and cannot predict provider cache discounts or invoice billing. Actual bill is recorded only from billing export/owner report.

The owner approved the JPY 500 cap. Suspend if actual provider pricing/config differs from this frozen proposal.

The setup-incomplete first attempt completed four generation calls for an estimated USD 0.2414085. The v2 attempt completed three more responses for an estimated USD 0.1644915; a fourth generation request was interrupted locally and retains a USD 0.1100805 worst-case reservation because provider completion is unknown. Thus 8 of 16 generation attempts are accounted for, with USD 0.405900 estimated completed and USD 0.110081 reserved (about JPY 103.20 combined at the planning conversion). About JPY 296.80 remains to the rate fuse; at most 8 generation attempts remain. Actual invoice cost is UNKNOWN.
