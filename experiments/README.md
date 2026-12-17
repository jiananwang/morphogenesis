# Initial Experiments — Proposed, Not Yet Run

Use an isolated repository with original or appropriately licensed synthetic examples. No proprietary engineering material is required.

## E01 — Evolution of parity cases

Create versioned sets of cases for the same small behavioral contract. Include boundaries, invalid inputs, state changes and intentionally hidden defects. Preserve a fixed baseline. Let the proposed protocol inspect the population, propose changes to the case set, execute those cases, interpret discrepancies and record stopping decisions.

Compare against ordinary AI-assisted review and the unchanged baseline. Keep execution settings, task scope and available evidence comparable. Use held-out defects and clean controls that the investigator cannot read in advance. Check whether new cases add useful evidence rather than simply increasing test counts.

## E02 — Horizontal implementation variation

Create multiple small implementations of the same contract, including valid alternative styles, intentional behavior violations and potentially useful improvements. Ask the investigator to identify meaningful differences, explain their authority and scope, verify real effects, and propagate only supported findings.

The most common implementation is not the oracle. The authorized contract and independent tests are the reference for the labeled properties.

## Measurements

Record detection and false positives against held-out labels, independently confirmed novel findings, missed defects, exploration cost and latency, stopping reasons, repeated-error cost, and reproducibility of the inherited checks. Keep model, tool, source and environment versions. Include unknown and not-run results. Do not interpret finding counts alone as defect prevalence or improvement.

## Success and failure criteria

The first experiment should demonstrate at least one complete, traceable local loop: hard trigger, bounded exploration, evidence, selection, recorded conclusion, and a reusable check or a justified reason why it cannot yet be mechanized.

Failure is informative. A protocol that consumes more resources without generating better evidence, repeatedly closes questions incorrectly, or fails to stop must be revised before expanding scope. Do not claim broad effectiveness from a single successful case.
