# Morphogenesis

**An experimental architecture for evidence-driven, self-evolving software engineering.**

> Do not prescribe every future tool or agent. Define the laws under which useful engineering capabilities can emerge, be challenged, and become reusable.

## Why Morphogenesis?

AI makes it increasingly easy to produce and modify software. The harder problem is knowing whether the software is correct, whether our verification mechanisms are reliable, and whether our engineering system is actually improving.

A declining number of code-review findings, for example, could mean that developers have learned from previous mistakes. It could also mean that the reviewer has become less effective. Without independent evidence, these explanations are indistinguishable.

Morphogenesis explores an alternative to treating AI-assisted software development as a fixed sequence of agents and tools. It starts with stable constraints, local exploration, evidence-based selection, and the inheritance of verified knowledge. Tools, tests, skills and workflows can then emerge in response to real engineering problems.

## The core idea

Six primitives describe the proposed architecture:

| Primitive | Role |
| --- | --- |
| Law | Defines constraints, invariants and authority boundaries. |
| Attractor | Defines the intended direction of improvement. |
| State | Represents the current system, its knowledge, assumptions and unresolved questions. |
| Variation | Produces candidate explanations, tests, rules and structural changes. |
| Selection | Evaluates candidates against constraints and independent evidence. |
| Inheritance | Preserves validated knowledge as reusable engineering capabilities. |

**Reflection** runs through these primitives: What could be wrong? Why do we believe this is correct? Can our verification mechanism itself fail? Is further exploration worthwhile?

Local investigations may expand downward into implementation, upward into architectural decisions, or horizontally across similar components. Each investigation can expand, close, suspend, transform or generalize. Exploration is bounded by evidence, risk and available resources.

```mermaid
flowchart TD
    S[Engineering state] --> R[Reflect on risks and evidence]
    R --> V[Generate candidate hypotheses or changes]
    V --> E[Execute checks and gather evidence]
    E --> D{Selection under laws and attractor}
    D -->|More evidence needed| V
    D -->|Blocked or budget exhausted| U[Suspend with wake-up condition]
    D -->|Supported within scope| I[Inherit reusable knowledge]
    I --> S
    D -->|Assumption invalidated| S
```

## A practical starting point: behavioral parity

Behavioral parity is a useful experimental setting. AI proposes test cases, a deterministic runner executes them, and AI or a human interprets differences that cannot yet be classified mechanically.

This creates a dumbbell-shaped workflow:

**Intelligent case generation → deterministic execution → evidence-grounded judgment**

The research question is how much of either intelligent end can become reproducible, deterministic engineering capability without sacrificing the ability to discover new failure modes.

A second setting is a collection of structurally similar components with different implementations. Differences are signals for investigation, not automatic defects. Valid variation should be preserved, violations repaired, and demonstrably beneficial innovations considered for reuse.

## Current status

**v0.1 — conceptual research proposal (2026-12-18).** No independent runtime, experimental results, or claims of proven autonomous evolution are included in this initial public release. Recursion, convergence, reviewer reliability, and cost control are hypotheses to test.

Start with the [architecture](docs/architecture-v0.1.md), [laws](LAW.md), [attractor](ATTRACTOR.md), [local evolution protocol](MORPHOGENESIS.md), and [evaluation plan](experiments/README.md).

The initial state files, `FRONTIER.jsonl` and `EVOLUTION.jsonl`, are deliberately empty. They are intended to record actual investigations and evidence rather than fabricated examples of successful evolution.

## Public research boundaries

This repository is intended for independent research. Public experiments should use original, synthetic, or appropriately licensed materials. Do not include employer or customer source code, internal documents, proprietary test data, credentials, or confidential operational information.

Feedback, counterexamples and reproducible experiments are welcome.

## Open research, licensing and attribution

Morphogenesis welcomes academic and commercial use, independent experiments, adaptation and redistribution.

- Original software, scripts, schemas and other repository materials are licensed under [Apache License 2.0](LICENSE), except as specified below.
- Original research prose in README.md, LAW.md, ATTRACTOR.md, MORPHOGENESIS.md, docs/**/*.md and experiments/**/*.md is licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE-CC-BY-4.0). Embedded source code and executable examples remain Apache-2.0.
- Third-party materials retain their respective licenses. These grants apply only to rights held by the project contributors.

When redistributing software, retain applicable copyright, license and NOTICE statements as required by Apache-2.0. When sharing or adapting research prose, provide appropriate credit, a license link and an indication of changes as required by CC BY 4.0.

If Morphogenesis informs your research, engineering practice, publication or product, please cite the original project using [CITATION.cff](CITATION.cff). This citation request does not impose additional license restrictions on independent implementations or use of abstract ideas.

Suggested citation: Jianan Wang. *Morphogenesis: Evidence-driven, self-evolving software engineering*. GitHub. https://github.com/jiananwang/morphogenesis (identify the version or commit used).

We encourage independent verification, constructive criticism, and publication of both successful and unsuccessful experimental results.
