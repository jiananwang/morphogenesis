# Windows Docker and WSL follow-up

Docker Desktop was launched from its installed Windows executable. Its processes appeared, but the Linux engine remained unavailable. `docker info` still exited nonzero. Both WSL probes returned `Wsl/E_ACCESSDENIED`, so the backend needed by the selected `desktop-linux` context cannot be reached from this environment.

The captured command outputs, exit codes, environment summary, and SHA256 values are in `preflight.json`. All output text is stored as UTF-8 without BOM with LF line endings. No container was created, no candidate code ran, and no model call was made.
