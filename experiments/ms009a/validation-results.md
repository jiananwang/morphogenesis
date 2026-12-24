# MS009A preflight validation

This records setup checks only; it is not an experimental result.

| Check | Result | Scope |
|---|---|---|
| Starting commit and baseline file hashes | PASS | Exact requested starting commit `3c610e94952913e8b773488326fa879c6c53b9ff` |
| Historical source inventory | PASS | 721 files through MS008D; MS008C excluded |
| Public model evidence packet | PASS | 57 selected, individually hashed records; no MS009 task fixture IDs or MS008C source paths |
| Private C0 Java baseline replay | PASS | Repeated raw outputs were byte-identical; detailed records remain private |
| Private evaluator material exposure | PASS | Inputs and expected rows are outside Git; no provider request made |
| Existing and new offline regression suite | PASS | `python3 -m unittest discover -s tests -v`: 27 tests passed |
| Prompt leakage audit | PASS | Synthetic check rejects a future-task fixture in an Evolution prompt and accepts only the matching task in a Working prompt |
| Paid dispatcher activation gate | PASS | With approved spend but no executor attestation, dispatcher exits before attempt creation or provider request |
| Candidate sandbox preflight | BLOCKED | Current managed environment is unrestricted; Bubblewrap network isolation, Landlock and Docker were unavailable |
| Paid model execution | NOT RUN | Owner approval not yet recorded |

The private Java replay is a mechanical runner check against the frozen C0 rows. It does not establish parser correctness outside those fixtures. The independent evaluation materials and detailed raw replay remain private so they cannot enter investigator prompts or the public development corpus.

Commands run:

```sh
python3 experiments/ms009a/build_evidence_packet.py
python3 -m unittest discover -s tests -v
python3 experiments/ms009b/dispatch.py --run-id preflight --call-id blocked --arm B --role preflight --prompt-role EVOLUTION --prompt experiments/ms009b/prompts/evolution-initial.md
git diff --check
```

The evidence packet builder printed 57 records, 447,007 bytes, SHA256 `d7e1c22e1af2c72a0f7444dd0475ba443d7dcc789a54a4e39a7fccb44be413ca`. Exact package hashes are in `MANIFEST.sha256`.

The dispatcher preflight command is expected to exit with status 1 and print `candidate executor isolation is not attested; no request sent`. It must not create a run directory or contact the provider while the activation status remains suspended.
