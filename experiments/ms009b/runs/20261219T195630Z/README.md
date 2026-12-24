# MOR-MS009B public executor isolation probe

This is a custodian-authored setup probe. It is not candidate code, a formal experiment, or an evaluation of private cases. It was run in a disposable container from a locally cached image with network disabled, a read-only root filesystem, dropped capabilities, no-new-privileges, resource limits, and one read-only bind mount containing only the probe script.

All checks passed. The probe confirmed the test mount was readable and read-only, the container root was read-only, `/tmp` scratch was writable, only loopback was present, an outbound connection failed, no sensitive credential variable names were present, the Docker socket was absent, and the host path `/host` was absent. The exact command, environment, exit code, output hashes, image ID and probe hash are in `execution.json`.

No candidate code ran, no private evaluation material was mounted or accessed, and no model call was made. Candidate-specific test execution and private-material custody verification remain pending.
