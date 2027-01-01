[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Parallel Query Evaluation Schedule

## 1. Purpose

Current Parallel semantics fixes the feasible-family set and canonical selected
family, but does not fix which losing or incomplete candidate states a valid
solver probes while establishing that result.

A **Parallel Query Evaluation Schedule** represents that semantic search path
without canonizing one universal solver algorithm.

## 2. Schedule events

A schedule may contain finite semantic steps such as:

```text
construct one branch-local admissible allocation view;
probe one branch under that view;
issue and resolve one logical Gate query;
record a certified local incompatibility;
extend or backtrack a partial allocation;
construct or reject one complete family;
select the canonical least feasible family;
or certify that no feasible family exists.
```

Schedule identity uses semantic branch positions, allocation roles, and
certificates. It does not use raw memory addresses, queue positions, or
procedure-local fresh spelling.

## 3. Validity

A schedule `SQ` is valid for fixed `(P,F,K0,V)` when it is:

```text
finite and terminating;
sound for every retained or rejected candidate claim;
complete for deriving the canonical Parallel result;
constructor-local;
fresh-name invariant;
independent of evaluator host identity;
supported for every actual logical query issue by the reached local path witness of Local Potential Query Envelope §5;
and consistent with current authority, linearity, residual, and transaction rules.
```

The ordinary retained result produced under `SQ` must be typed admission equivalent to the canonical fold result for the input being qualified. Exact residual syntax and the fixed identities of each issued contract remain binding. This condition requires an independently established comparator. It cannot establish uniqueness over the candidate searches used to construct that comparator. Agreement at a nested Parallel alone does not establish agreement at the enclosing root.

## 4. Schedule-indexed family

The exact logical query history of one schedule is:

```text
ReachQ[SQ](P;F,K0,V).
```

Every losing complete candidate or incomplete branch-local probe receives an
enclosing discarded disposition. The selected complete family preserves its
internal dispositions.



### 4.2 Exact issued-contract citation and terminal release

A citation preserves the issuing owner and its exact prepared contract, including e and b. Citation alone neither finalizes the derivation nor releases its plan claim. Once issued, e remains spent throughout the episode, including after discard. On actual terminal abandonment, the declared release rule may make b eligible again. The abandoned contract retains its original spelling in history. Incorporation instead subjects the plan to its retained claim rules. Joint incorporation requires compatibility of the plans surviving together in the same fixed candidate family. Alternatives considered in other families impose no additional pairwise inequality through transitive closure. Serial retention follows the evolving incoming ledger.
## 5. No universal schedule

ETC does not require one exhaustive, first-feasible, or complete-candidate-only
search discipline.

Distinct valid schedules may produce different discarded query families even when their retained results at that Parallel agree. Actual issues can leave different evaluation-name exclusions for a later preparation. Agreement at a continuation requires the applicable comparison premises.

## 6. Shared-schedule equality

Two procedures claiming the same schedule owe typed isomorphism of the exact schedule-indexed families. Deriving it requires the actual reached-input, contract and issued-name correspondence across those judgments. Local support coverage alone does not discharge it.

Procedures implementing different valid schedules are compared through
[Query Observation Policy](query-observation-policy.md) and, when occurrences are omitted relative to a
reference schedule, *Query Elision Certificate* (outside Core).

---

**Declared prerequisites**

[Admission Determinism](admission-determinism.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Complete-Candidate Potential Query Envelope](complete-candidate-potential-query-envelope.md) · [Local Potential Query Envelope](local-potential-query-envelope.md) · [Logical Gate Query Family](logical-gate-query-family.md) · [Parallel Bundle Determinacy](parallel-bundle-determinacy.md) · [Selected-Family Query Support](selected-family-query-support.md)

**Used as a prerequisite by**

[Evaluator Erasure at Layer K](evaluator-erasure-at-layer-k.md) · [Query Instrumentation Finiteness and Canonicity](query-instrumentation-finiteness-and-canonicity.md) · [Query-Instrumented Layer K Judgment](query-instrumented-layer-k-judgment.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
