[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Evaluator Erasure at Layer K

## Statement

Fix one lawful admission procedure, one Pattern, one lawful root input `(F,K₀)` with complete admission frame `F` and one extensional verdict function:

```text
V : DeclaredGateInput -> VerdictResult.
```

Any two host evaluator systems conforming to `V` on every declared input reached
by the admission procedure produce the same Layer K result up to typed fresh-name
equivalence:

```text
same admitted structure;
same exact residual;
same staged ledger and reservations;
same Gate, Choice, and allocation decisions;
same bounded verdict references and any declared reason classes.
```

The result is independent of evaluator identity, implementation language,
hidden proof machinery, process topology, and internal scheduling.



**Tier qualification.** The evaluator-erasure result for a fixed lawful procedure and its admitted query view remains a separate claim. Any corollary that promotes that result to **every** ETC-valid admission procedure through Fold Canonicity is restricted to the proven Fold Canonicity tier for the Pattern, and does not apply to unrestricted Gate-bearing Parallel merely because evaluator-side information is erased.
## Adaptive queries

The fold need not query every structurally possible Gate. Ordered Choice,
residualization, and prior failures may determine which declared inputs are
reached.

This theorem fixes one admission procedure. For that fixed procedure, the
reached inputs are determined by the complete modeled frame and prior verdicts,
and evaluator erasure requires extensional equality only on those reached
inputs.

Distinct ETC-valid procedures may implement different valid Parallel query-
evaluation schedules and therefore reach different discarded-probe query
families. Cross-procedure agreement of ordinary results through Fold Canonicity requires the applicable tier and all its comparison premises. This theorem compares evaluator hosts for the fixed procedure.

## Proof

At every reached Gate, authority and structural checks prepare the same
[Gate Evaluation Occurrence](gate-evaluation-occurrence.md). Conformance supplies the same semantic verdict
result. [Admission Determinism](admission-determinism.md) therefore fixes the same local semantic result.
For the fixed procedure, replacing the host leaves the declared function on reached inputs unchanged. Host identity supplies no decision input. Use the same semantic traversal and designations for the comparison. By induction each reached reply, staged transition and issue exclusion is preserved, so this traversal is available with either host. Functional behavior of the fixed procedure then fixes the output.
[Fold Canonicity](fold-canonicity.md) promotes the result only within the applicable Fold Canonicity tier. □

## Limits

The theorem does not compare evaluator-side logs, billing, latency, rate limits,
or query emission from discarded probes. Those effects are outside the current
Layer K semantic result and remain in the Gate Query Emission Frontier.

## Companion query-instrumentation result

For a fixed lawful instrumented procedure, evaluator erasure applies on the declared inputs actually reached. Across judgments, including those using a shared valid schedule, a typed isomorphism of the logical families requires corresponding actual reached inputs, lawful issued-name designation and constructor results throughout. For Parallel-free roots the applicable designation and root-coordinate requirements depend on the number of potentially reached Gates.

Inside Parallel the two finite potential envelopes use their independently supplied candidate-local supports. Their comparison requires recursive reached-call witnesses. Selected-family support additionally requires actual complete-family selection and instrumented branch supports. The exact schedule-indexed family retains the issues of the chosen valid schedule. Agreement of extensional verdicts or common local support images alone supplies none of these formation witnesses.

## Deployment boundary

Evaluator implementation identity remains erased from verdict semantics.
Destination class, local versus remote realization, dispatch, receipt, cost,
logs, and other established effects may nevertheless be distinguished by
[Query Observation Policy](query-observation-policy.md). Those fields are not evaluator implementation
identity.

---

**Declared prerequisites**

[Admission Determinism](admission-determinism.md) · [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Fold Canonicity](fold-canonicity.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Obligation Evaluator](obligation-evaluator.md) · [Parallel Query Evaluation Schedule](parallel-query-evaluation-schedule.md) · [Pattern Structural Finiteness](pattern-structural-finiteness.md) · [Query-Instrumented Layer K Judgment](query-instrumented-layer-k-judgment.md)

**Used as a prerequisite by**

[Staged Attestation Groundedness](staged-attestation-groundedness.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
