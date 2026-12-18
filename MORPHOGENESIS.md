# Local Evolution Protocol — v0.1

## Local function

`F(object, laws, attractor, evidence) → {Expand, Close, Suspend, Transform, Generalize}`

An object can be a code fragment, a contract, a test case, a reviewer, an assumption, a decision or an existing engineering rule. This is a conceptual protocol, not a formal executable specification.

| Action | Meaning |
| --- | --- |
| Expand | Seek additional evidence or refine the hypothesis. |
| Close | Record a conclusion supported within a stated scope and assumptions. |
| Suspend | Preserve uncertainty and a concrete condition for resumption. |
| Transform | Propose a new implementation, test, tool or rule. |
| Generalize | Test whether a local discovery applies to other objects. |

## Signals and propagation

Candidate signals include law conflicts, unexplained semantic differences, evidence gaps, complexity pressure, recurring patterns and novel observations. Prefer hard anchors such as a failing test, a parity discrepancy, an observed regression, or repeated confirmed findings. Subjective discomfort can initiate a hypothesis, but is not by itself a justification for a change.

Propagate downward into implementation details, upward toward decisions and assumptions, or horizontally across similar components. Propagate the verified insight before propagating a patch; different business contexts may require different implementations.

## Stopping and reopening

Every investigation has a scope and resource budget. Close only when evidence supports the conclusion under explicit assumptions. Exhausting the budget means Suspend, not Pass. A suspended investigation needs a wake-up condition. Record the tool, version, environment and assumptions in `closed_under`; invalidate dependent closures when these premises change or fail.

## Two cognitive roles

Local cognition understands and advances the immediate investigation. External cognition independently challenges assumptions, reconstructs the reasoning and seeks counterexamples. These are roles, not a requirement for two particular models or agents. Neither role has unconditional decision authority.

## Inheritance

Prefer turning repeated, validated judgments into deterministic tests, generators or executable rules. Keep intelligent exploration available for genuinely new questions. Retire obsolete rules explicitly when their assumptions cease to hold.

Record concise state changes in `EVOLUTION.jsonl`, and unresolved work in `FRONTIER.jsonl`. Treat the event log as an audit trail, not a permanent prompt. Project validated results into current engineering assets and compact the working context without destroying auditability.

## Candidate evolutionary dynamics (research hypothesis)

The six primitives describe the system; dynamical laws describe its transitions. Candidate laws of variation, selection, convergence, inheritance and recursion are proposed for empirical testing, not as new fundamental laws. Reflection may yield no new lesson. A local protocol, coordinator or verification mechanism can itself become an object of evolution, subject to external authority and independent evidence. Internal structures are possible phenotypes rather than required components. See [research hypotheses](docs/research-hypotheses.md) and [Exp-03](experiments/exp-03-minimal-law/PLAN.md). No sufficiency or minimality claim is established.
