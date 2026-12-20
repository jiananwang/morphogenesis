# Results

The private key was opened only after Evolution, Worker A, and Worker B responses had been frozen in separate append-only attempt files.

- Key commitment from preregistration: `3512fe33209930eb2f18f77558cddb8b10458fe8b8a5560d37124c6772b46dc4`
- Selected rule: R6, abs(x-y) >= 7.
- Worker A exact-match accuracy: 20/24 (10/12 positive and 10/12 negative).
- Worker B exact-match accuracy: 20/24 (10/12 positive and 10/12 negative).

Both workers returned identical held-out predictions. Their accuracy is below perfect because the Evolution packet and both workers inferred opposite-sign membership, while the hidden generator selected a different deterministic predicate. B's extra evidence packet did not change its predictions in this one trial.

This is one synthetic task with one response per arm. It does not estimate a stable treatment effect, support statistical testing, or establish generalization to other tasks. The agents had no technical isolation from tools or file access. No API request or candidate-code execution occurred.

The scoring key includes the seed, full registered predicate family, training labels, and held-out labels. Its canonical JSON SHA-256 is `3512fe33209930eb2f18f77558cddb8b10458fe8b8a5560d37124c6772b46dc4`.


## Post-unseal protocol note

The preregistration did not specify the task-generation seed or the acceptance check. The task was generated deterministically from seed 9001 using the recorded finite rule family. Generation accepted the first candidate whose 16 training labels uniquely distinguished the selected predicate within that family. This detail was not declared before the run, so the task should not be described as an independently random draw. The committed key preserves the exact examples and labels. This is a protocol deviation and further limits interpretation.
