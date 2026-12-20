# Operator relevance coding before reading pilot responses

Use the MS007A decoded 1-based line IDs as a common feature inventory for
C1 and C3. Exclude headings. Include a line for a directly represented
feature or decision procedure. Treat mixed lines as one unit. Count each
once per workload even when delivered twice. This is a broad judgment.
No target uses blank records or malformed data. Include the general scope
restriction because it constrains verdicts.

Historical lines 4–11, 14–18, 20, 23, 26–29, 33, 36, 51, 55–56, 58–59.
Fresh uses that same set plus 37, 42, 52, 57 for literal backslash
handling and Unicode. Line 42 is a related delimiter contrast only.
Count C2 by sentence (split at period followed by whitespace).
All except the T1-X2 sentence and Q3 are applicable historically.
Add Q3 for fresh. For B use three units, the warning about defaults,
preserved backslashes and quoted vs unquoted contrast. The latter and
warning apply historically, all three apply to fresh. A has no units.
B and A are independent baselines, without a C1 omission denominator.
For C2 record omitted literal details separately from relevance counts.
Do not compare unit density across different coding granularities.

Expected C0 row values for operator review are the two fields v7 and
plain, v,7 and plain, v7 and plain, v7 and a"b respectively on historical.
Fresh second fields are blue sky, blue, blue sky, b"e, 0042, literal
C:\tools!, Łódź and a-b_!. First fields follow the IDs in fresh.json,
with the comma preserved inside r,62. Check against strict CSV after freeze.
Record unsupported attribution separately from outcome errors.
