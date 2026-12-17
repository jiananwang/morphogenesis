# Morphogenesis v0.1 — Architecture Note

**Status:** Research proposal, 18 December 2026.

## 1. Motivation

When AI can generate and repair software faster than a team can verify it, correctness, evidence and feedback become central engineering bottlenecks. Static workflows are useful, but no fixed list of agents or checks can be assumed to cover every future failure mode.

Morphogenesis investigates whether an engineering system can form and revise its own supporting capabilities through bounded local exploration, independent verification, and cumulative inheritance. It is not a proposal to remove human authority or deterministic controls.

## 2. Architecture

The six primitives are Law, Attractor, State, Variation, Selection and Inheritance. See [Law](../LAW.md), [Attractor](../ATTRACTOR.md) and the [evolution protocol](../MORPHOGENESIS.md).

State includes not just software and specifications, but also tests, the assumptions behind tests, evidence, decisions and unresolved hypotheses. The verification machinery itself is part of the research object. Reflection generates questions about both the system and our ability to observe it.

Local recursive exploration may follow dependencies, investigate higher-level constraints, or propagate across structurally related objects. The term *fractal* describes the intended reuse of the same local protocol at different scales; it is not a demonstrated mathematical property.

## 3. Minimal implementation surface

Start with five text files rather than a bespoke agent runtime:

- `LAW.md` — constraints and authority boundaries.
- `ATTRACTOR.md` — direction and selection criteria.
- `MORPHOGENESIS.md` — local exploration and stopping protocol.
- `FRONTIER.jsonl` — unresolved questions and hypotheses.
- `EVOLUTION.jsonl` — evidence-backed state transitions.

Existing tools can provide observations, run experiments and implement validated rules. A new runtime is justified only if experiments identify a concrete need for it.

Suggested event fields: `evolution_id`, `object_ref`, `law_ref`, `hypothesis`, `status`, `evidence`, `closed_under`, `proposed_inheritance`, `next_frontier`. Suggested frontier fields: `frontier_id`, `trigger_ref`, `hypothesis`, `scope`, `budget`, `status`, `wake_up_condition`. These are proposed field names; a formal schema can evolve from actual experiments.

## 4. Two complementary experimental surfaces

**Temporal variation:** study historical generations of machine-readable parity cases. Compare coverage of equivalent behavior, boundary conditions, exception paths and assumptions. Test new candidates through the same execution engine, preserve the historical baseline, and avoid assuming newer cases are better.

**Horizontal variation:** study independently implemented components with similar structural obligations. An implementation difference is a trigger, not a defect. Compare it against laws, authorized behavior and executable evidence. Preserve legitimate variation, correct verified violations, and test beneficial alternatives before generalization.

## 5. The intelligent-to-deterministic ratchet

A difficult problem may initially require expensive reasoning. Once its explanation and check are validated, a lighter model or deterministic tool may handle the same class of problem. This transfer is conditional, not an obligation to mechanize every judgment. The goal is to spend reasoning on unknowns, not to repeatedly rediscover known facts.

## 6. Failure modes

- Unbounded signal propagation: constrain exploration by scope, risk, hops and resource budgets.
- Unbounded history injection: preserve an audit log but maintain a compact current-state projection.
- False closure: record verification assumptions and reopen affected conclusions when evidence changes.
- Over-refactoring: demand a concrete trigger, applicable constraint and demonstrable benefit.
- Self-confirming evidence: independently check reviewer capability using held-out failures and clean controls.
- Unauthorized evolution: distinguish a proposed change from an authorized business or production change.

## 7. What is not yet established

No experiment in this repository has established superior defect detection, lower cost, autonomous convergence, or long-term stability. These are hypotheses. The initial public artifact describes an architecture and a path toward falsifiable evaluation, not a production-ready framework.

See the [evaluation plan](../experiments/README.md).
