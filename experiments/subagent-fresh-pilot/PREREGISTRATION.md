# Subagent Fresh Synthetic Pilot — preregistration

Status: protocol frozen before any subagent response. Exploratory and descriptive.

## Question
Does giving an independent subagent another subagent's evidence packet improve held-out rule-prediction accuracy on one synthetic binary task?

## Arms
- A: stateless worker receives frozen training examples and held-out input pairs.
- B: separate stateless worker receives the same material plus the unedited Evolution-agent evidence packet.

A separate Evolution subagent first receives training examples only and returns a structured hypothesis packet. The workers have separate stateless contexts and are instructed not to use tools or inspect files.

## Freeze and scoring
The task is sampled once from a predeclared finite family of deterministic predicates over integer pairs in [-8, 8]^2. There are 16 labeled training examples, balanced 8/8, and 24 held-out examples, balanced 12/12. SHA-256 commitment to canonical JSON task/key is `3512fe33209930eb2f18f77558cddb8b10458fe8b8a5560d37124c6772b46dc4`. The key and held-out labels stay private until both worker responses are frozen and hashed.

Primary descriptive outcome: exact-match accuracy on 24 held-out predictions per arm. Also report correct counts by class. One task and one response per arm do not support statistical significance, generalization, or causal claims. Invalid or missing predictions count as incorrect. Responses are not retried.

## Boundaries and limitations
Subagents are the sole experiment participants. No external model/API requests or API outputs. No candidate code execution. The prompt boundary is procedural rather than a technical sandbox. Model build, compute, token accounting, and platform billing are not independently verified. The small synthetic task and single draw support only a descriptive case study.

## Protocol deviations
None at preregistration.

