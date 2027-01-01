[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Query-Instrumented Layer K Judgment

## 1. Ordinary fold remains unchanged

The ordinary Layer K result remains:

```text
fold_lift(P;F,K0) = (K,R,K1).
```

Query interaction is represented by a companion judgment, not a fourth public
fold component.

## 2. Instrumented judgment

For a Parallel-free Pattern:

```text
F,K0 ⊢ P ⇓K (K,R,K1) ▹ QK.
```

For a Pattern containing Parallel and one valid query-evaluation schedule `SQ`:

```text
F,K0;SQ ⊢ P ⇓K (K,R,K1) ▹ QK.
```

`QK` is one finite [Logical Gate Query Family](logical-gate-query-family.md).

## 3. Empty and Atom

Empty and ordinary Atom admission contribute:

```text
0_Q.
```

Evidence predicates inside ordinary Atom admission are not Gate query
occurrences.

## 4. Sequence

Sequence uses the ordered sum of exactly the visited child query families.

At the first child with nonempty residual, later children are unvisited and
contribute no events.

Queries reached inside the residual child remain represented with their final
dispositions.

## 5. Ordered Choice

Choice probes branches in declared order.

If branch `i` is the least fully admitting branch:

```text
QK =
  Discard_Choice(Q1) ;_Q ... ;_Q Discard_Choice(Qi-1) ;_Q Qi.
```

Later branches are unvisited.

If no branch fully admits, every visited branch family receives the enclosing
Choice-discard disposition.

## 6. Gate

If authority or another pre-query condition fails, the Gate contributes no
logical query occurrence.

After one evaluation is prepared, the Gate contributes exactly one logical
occurrence.

Its final query state, Gate outcome role, and disposition are:

```text
NO:
  Resolved(NO), VerdictNO, Discarded([]);

UNKNOWN:
  Resolved(UNKNOWN), VerdictUNKNOWN, Discarded([]);

YES with guarded-body residual:
  Resolved(YES), GuardedBodyResidual, Discarded([]);

YES with post-verdict reservation invalidation (general vocabulary only, outside the canonical path of Canonical Lifting Fold §7.2):
  Resolved(YES), PostVerdictReservationInvalidation, Discarded([]);

YES with envelope validation failure:
  Resolved(YES), BoundaryEnvelopeValidationFailure, Discarded([]);

successful staged Gate:
  Resolved(YES), GateAdmitted, Retained.
```

Only these resolved rows complete the current Core rule. The general logical label `DeclaredAbort(reason)` has no ordinary current Core counterpart and cannot appear in a family erased by this judgment. On the canonical path of Canonical Lifting Fold §7.2 the checked path determines one role. The reservation-invalidation row does not arise (Gate Evaluation Occurrence §12).

The current Gate-flat body contributes no nested Gate query family.

### 6.1 Post-YES validation routing

Failure of `Deliver` source closure, Gate item typing `G1`, Gate delivery /
record typing `G2`, or Boundary Transaction envelope validation **after** a
resolved `YES` is represented by the existing `BoundaryEnvelopeValidationFailure`
outcome, `Resolved(YES)`, `Discarded([])`. No new outcome family is introduced.
The current Gate-flat guarded body supplies no nested Gate query occurrence.
This preserves the existing order: a failing Gate may cause Ordered Choice to
inspect further branches, so full old/new query-history equality is claimed
only where every reached added check passes.

**Pre-query nonanticipation (proof target, not a proved theorem).** For a Gate probe `x`, define `PreGate(x)` as the exact **decision read set** of the pre-query judgments of [Canonical Lifting Fold](canonical-lifting-fold.md) §7.1: local presenting- and receiving-side authority comparisons and their selected matches; declared `Cond(g)` inputs/results; exact transfer-binding and provenance decisions; for current live-resource Relocate slots, committed presenting-side `ResourceLocal` and absence of the exact source from incoming `ResourceClaims(K_g)`; ownable capability transfer claims; capability output-entry formation decisions, including the declared kinds and positions, the limit of one output-producing specification per Derive slot, and source containment against the bound carrier under [Boundary Transfer Contract](boundary-transfer-contract.md) §§3 and 11; feasibility/collision-freedom of the Gate's prepared typed evaluation and planned names, including evaluation-name exclusions from earlier issues in the episode; and the declared `QuerySpec` inputs needed to form `QueryInput_ε` and its snapshot. Carrying fields in the prepared Gate contract without reading them is not decision access. If `PreGate(x)=PreGate(x')`, then both issue or do not issue this Gate's logical query, and if issued their `QueryInput_ε`, `SnapshotId_ε` and query trace **restricted to this Gate occurrence** agree. This is not an equality of surrounding Ordered Choice query histories: a post-YES failure at g may allow a subsequent h query. No general confidentiality or no-signalling theorem follows. Proof is still required from the complete fold/judgment rules.

## 7. Parallel

Parallel uses the declared valid `SQ`.

The schedule may probe globally complete candidates and branch-local admissible
incomplete states. Every actual issue carries the reached local-support witness required by schedule validity (§3 of Parallel Query Evaluation Schedule).

Queries from losing candidates or abandoned partial states append
`ParallelCandidateDiscarded` to their enclosing discard paths. Queries internal to the selected
complete family preserve their internal dispositions.

## 8. Repeat

Bounded Repeat first desugars to finite Sequence. Its instrumentation is the
instrumentation of that desugared Sequence.

## 9. Definitional erasure

For each valid instrumented derivation, erasing `QK` gives the ordinary fold derivation with exactly its retained triple `(K,R,K1)`. The underlying derivation is the actual traversal with its reached probes and eligibility constraints. Erasure does not rerun admission. The semantic failure and residual projection of a fixed result need not record that traversal.

On a domain where the ordinary fold result is established as unique up to typed admission equivalence, this triple represents that value of `fold_lift(P;F,K0)`. Comparing results across schedules requires the applicable independent uniqueness or comparison premises. Erasure alone proves no such agreement.

Query instrumentation does not allocate retained names, reserve authority,
change branch selection, alter residual syntax, or provide input to Layer R.

## 10. Query-interaction implementation conformance

Let `L` be one [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md). A query-emitting
implementation is **query-interaction conforming** when every completed
invocation supplies one valid instrumented derivation with the same ordinary
result and:

```text
every actual semantic Gate consultation corresponds to exactly one event in QK;
every QK event corresponds to one actual logical consultation or certified
  semantic realization;
no extra logical consultation occurs outside QK;
inside Parallel, the implemented schedule is valid, including a reached local-support witness for every issue;
and transport retries remain realization events rather than additional logical
  occurrences.
```

A local evaluation or valid cache hit may realize a logical occurrence without
external dispatch.

An implementation crash outside its represented contract produces no completed
instrumented judgment. Captured invocation or transport records remain
implementation diagnostics and are not equated with `QK`.

---

**Declared prerequisites**

[Canonical Lifting Fold](canonical-lifting-fold.md) · [Exact Pattern Residual](exact-pattern-residual.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Logical Gate Query Family](logical-gate-query-family.md) · [Parallel Query Evaluation Schedule](parallel-query-evaluation-schedule.md)

**Used as a prerequisite by**

[Canonical Fold Conformance](canonical-fold-conformance.md) · [Evaluator Erasure at Layer K](evaluator-erasure-at-layer-k.md) · [Gate Transaction Determinacy](gate-transaction-determinacy.md) · [Query Instrumentation Finiteness and Canonicity](query-instrumentation-finiteness-and-canonicity.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
