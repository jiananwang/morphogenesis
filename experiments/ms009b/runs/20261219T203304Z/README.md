# MS009 preflight on default Windows checkout

FAILED before model requests. The ordinary checkout had core.autocrlf=true and default Python locale GBK. The tests observed line-ending hash mismatches and a UnicodeDecodeError. This is retained as a failed environment-specific attempt.

The exact command, environment summary, exit code and output hashes are in ttempt.json. Raw standard output and standard error are retained in the adjacent files.
