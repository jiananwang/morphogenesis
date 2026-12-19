# MS009 Candidate Executor Setup

Use a fresh disposable Linux executor dedicated to candidate verification. Do not convert the coordinating machine into the candidate executor: it contains API bindings and custodian-held evaluation material, and its filesystem isolation is not available.

## Required configuration

- **Instance:** separate, disposable machine or container with a unique executor ID; no shared user profile, shell history, memory, or workspace with the coordinator or investigators.
- **Mounted data:** only a reviewed source snapshot and the deterministic checks needed for the selected candidate. Do not mount repository history, other arms, private evaluation material, credentials, or unrelated workspace files.
- **Filesystem:** baseline source and evaluation scripts read-only; candidate copy writable; execution output written to a new run directory. The candidate process must not be able to traverse to coordinator or evaluator files.
- **Credentials:** no API keys, tokens, SSH agents, cloud identities, or inherited secret environment variables. Use an explicit allowlist of ordinary runtime variables.
- **Network:** deny egress at the executor or container network boundary. A missing proxy or failed connection alone does not establish network isolation.
- **Execution:** run the frozen command on the selected candidate only. Preserve stdout, stderr, exit code, start/end time, runtime identity, and hashes. Do not retry, normalize, or edit results in place.
- **Evaluation:** private evaluation remains with the custodian. The executor receives no private fixtures or expected outcomes; the custodian records the evaluator result separately after candidate execution is frozen.

## Evidence to return

Provide the executor ID and configuration revision, the reviewed source snapshot digest, a credential-absence check that reveals no values, positive and negative filesystem access probes, a network-denial probe, and one captured test execution with its command and exit code. The custodian verifies these records before changing `OWNER_APPROVAL.json` from `SUSPENDED_PENDING_ISOLATED_EXECUTOR` to `READY`.

Passing this setup gate establishes only the executor boundary for the recorded run. It does not establish candidate correctness or independent semantic evaluation.

## Request to an environment administrator

> Please provision a disposable Linux executor for Morphogenesis MS009 candidate verification. It must be separate from the coordinating machine, have network egress disabled at the machine boundary, receive no credentials or shared profile, and mount only a reviewed source snapshot and public deterministic checks. Keep evaluator materials and answers outside the executor. Return the executor ID/configuration and evidence for network denial, credential absence, filesystem isolation, and a captured test run. No package installation from the network is needed unless separately reviewed and recorded.
