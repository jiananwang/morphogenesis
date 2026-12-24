# MOR-MS009B first generation attempt

The first approved Evolution generation returned HTTP 503 Service Unavailable. The dispatcher recorded one generation attempt, a successful 146,631-token count, a 55,000-token output reservation, and provider completion UNKNOWN. The full USD 0.6339825 reservation remains open. Actual billing is UNKNOWN.

The frozen stop rule requires suspending dispatch after an incomplete or interrupted request. No retry was made. No later role was called. The exact prompt, request body, count, reservation and dispatcher error are retained in `calls/01-evolution-initial/`. The request was audited and contained no MS009 task inputs, expected C0 rows, or mechanism-evaluation answers.

The Docker isolation probe remains an executor setup probe only. No candidate code ran. This attempt does not validate a candidate implementation.