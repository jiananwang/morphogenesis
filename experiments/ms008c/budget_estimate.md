# MS008C budget estimate — not an authorization

No calls are made in MS008A. The following estimate is planning only and must be refreshed against live Gemini Helium pricing before any future paid execution.

## Basis

MS007C used 8 cases, one prediction and one review per arm. For A, C1, C3, measured total input and output (visible plus reasoning) were:

- A: 3,336 input and 17,104 output tokens.
- C1: 9,158 input and 20,721 output tokens.
- C3: 9,551 input and 17,320 output tokens.
- C4 provisionally budgeted like C3. Its actual prompt size is not yet measured.

Scale to 24 cases by 3 and three independent trials. Across four arms, prediction and review, that is 24 generations. Projected tokens are approximately 284,364 input and 652,185 output including reasoning. At the archived rates of USD 1.50/M input and USD 7.50/M output, estimated API cost is USD 5.32, approximately JPY 1,064 at the conservative 200 JPY/USD conversion.

Use a 2× planning factor for prompt/output variation, provider overhead and one incomplete attempt per call, giving a conservative planning estimate of USD 10.64 or JPY 2,128. A future request should propose a hard total cap of JPY 2,500, with per-call dynamic reservations and stop-on-cap. This estimate excludes human setup, independent operator/evaluator labor and unmetered knowledge preparation. Actual invoice and model availability are unknown. The model may have output ceilings; those must be verified and reflected in the frozen protocol.

Do not execute without a fresh explicit owner budget authorization after C4, workload, prompts, model version, rates and resource fuse are frozen.
