# MOR-MS004B • SUSPEND

Base e4ea7da36c55cdda2df360459210d01eac71ef12. Proposed [v2](V2.md)
is pending approval. No investigator inference, controlled round, private
challenge creation or injection took place. No model fees incurred for
investigator calls. Resolve this package's revision with
`git log -1 --format=%H -- experiments/ms004b/MANIFEST.sha256`.

## Actual capabilities and checks

- [Local capability probe](capability/0001/stdout.log) found ChatGPT login
  status via Codex CLI, no standard provider keys in the process environment,
  and no Ollama or llama-cli. Managed runtime reported no secret bindings
  or outbound identities. Other credentials were not searched. CLI supports
  ephemeral sessions and JSON events. Login does not verify usable separate
  accounts, version pinning, isolation, hard limits or billing telemetry.
- The session's agent catalog lists gpt-6.3-astra with high reasoning.
  Available child agents share the coordinator's filesystem and tools.
  No separate Codex task launcher with verified principals and metering was
  exposed. No agent was launched. Direct API model entitlement, version and
  usage fields remain untested pending authorized access. Prefer stateless
  metered requests from a custodian outside both sandboxes, no provider
  session reuse, shared memory, retrieval, shell or external tools.
- [Access log](isolation/0001/stdout.log) records two real offline Bubblewrap
  processes with separate mount, PID and network namespaces, cleared
  environment, read-only packets and private temporary storage. Each read
  its own files and wrote private scratch. Host-confirmed sibling prompt,
  operator marker, repository HEAD, handoff and host limits were invisible
  in both directions (errno 2). Packet writes failed (30), network unreachable
  (101). Docker access was denied. The default command sandbox blocked
  namespace setup, so the isolation probe ran on the outer executor.
  These were temporary process tests under the same host user. Staged
  packets remain custodian-only inputs. No sustained distinct identities,
  model transport or private custody have been certified. Repeat denials
  with the final authenticated execution path before release.
- [12 regression tests](tests/0001/stderr.log) passed. [Offline replay](replay/0001/stdout.log)
  exited 0, including two 36-case passes and archived output comparisons.
  Each operation retains argv, stdout, stderr and exit via attempt.py.
  Verify with `sha256sum -c MANIFEST.sha256` here. For another isolation
  probe use a fresh nonexistent destination outside the checkout.

## Activation receipts still required

1. Owner approval of v2, matched version, high effort, resource ceilings and
   conditional R1 execution. Provision a scoped metered API connection via
   secure environment settings. Verify effective versions, token reservations,
   pricing, transport isolation and immutable prompt hashes before freeze.
2. Codex is execution custodian only. This coordinator has read both prompts,
   the public repository, previous milestones and protocol. It can access both
   staging directories and cannot independently evaluate its own preparation
   or hold hidden answers. No independent evaluator, separate hidden operator
   or external checkpoint custodian has been verified. Obtain appointments,
   prior-exposure and conflict declarations, access-denial and custody receipts.
3. Evaluator must independently verify all eight fixed observations and
   controls, retain frozen IDs and enforce pre-suppression natural inventories.
   Obtain the hidden operator's private preparation and custody attestation
   under the existing timing rules. Keep private content outside this chat
   and repository. No such sign-offs available.
4. Establish role roster, signed human attention intervals, reviewer and
   manual comparator per MS004. Prior setup time unknown. No H4 totals.
   Restore only after all gates have independently checkable receipts.
