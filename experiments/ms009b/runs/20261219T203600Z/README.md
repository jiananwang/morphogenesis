# MOR-MS009 executor readiness record

The recorded Docker executor isolation probe supports `OWNER_APPROVAL.json` entering READY for the frozen request path. Its scope is limited to executor isolation. It does not validate candidate implementation correctness. The selected candidate must later be reviewed and executed in a separate disposable container with only candidate source and required public deterministic checks mounted.

All four dispatcher isolation flags are supported by the probe: filesystem isolation, network denial, credential absence and absence of evaluator files. The test directory contained only the custodian-authored probe. Public answer files were not mounted. The candidate source digest is null because no candidate exists yet.