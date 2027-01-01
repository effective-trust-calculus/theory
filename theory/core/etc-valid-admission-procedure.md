[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# ETC-Valid Admission Procedure

## 1. Definition

A total procedure:

```text
L(P; F, K₀) = (K, R, K₁)
```

is an **ETC-valid admission procedure** when it satisfies every clause below for
all finite desugared core Patterns and well-formed inputs.

This is a semantic conformance contract. It does not prescribe an implementation
algorithm.



Well-formed inputs are lawful `OrdIn(F,K₀)` roots satisfying Complete Admission Frame §13's episode-entry condition. Behaviour inside an accepted Gate's guarded body is judged at `TxnIn_g` under §9.
## 2. Empty neutrality

The neutral Pattern has the unique result:

```text
L(Empty; F, K₀)
  ≃_K
(KEmpty, Empty, K₀).
```

An implementation may not allocate names, reserve carriers, emit diagnostics as
semantic structure, or alter the ledger merely because it visited `Empty`.

## 3. Constructor locality

Each constructor is handled through:

```text
its declared constructor rule
its immediate children
permitted local frame projections
transactional child ledgers
certified summaries of those inputs
```

The semantic result may not depend on:

```text
private ActionSpec execution during admission
future FlowGraph or execution state
undeclared ambient facts
uncertified Pattern rewrites
implementation address or traversal accidents
```

## 4. Grounded ordinary Atom admission

An ordinary Atom is first resolved through [Pattern Carrier Reference](pattern-carrier-reference.md).

If any input reference is unresolved, the procedure performs no authority query,
publishes no partial contract, changes no staged state, and returns the whole
Atom as residual.

If every reference resolves, the resulting closed ActionSpec proposal succeeds
exactly when it satisfies [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) against:

```text
resolved committed current resource occurrences
currently available local capability tokens
fixed declared evidence and policy snapshots
the incoming staged reservations and claims
```

On success the procedure publishes one complete [Action Occurrence](action-occurrence.md) contract
and its exact ledger extension. On rejection it returns the whole Atom as
residual with no retained side effect.

If the proposal is **prospectively closed** ([ActionSpec Semantic Contract](actionspec-semantic-contract.md)
§5.1), the same judgment is taken with every prospective slot removed from the
committed-resource inputs above. Each prospective slot is checked instead by:

```text
the prospective locality branch of Ordinary Resource Locality §2.3;
the slot conditions of ActionSpec Semantic Contract §5.1;
no PlannedResourceClaims or ResourceClaims entry on its planned occurrence;
an explicit permission of the fixed local policy for that authority-free
  prospective Borrow.
```

Every other slot, requirement, evidence predicate and policy test is evaluated
unchanged. On success the published contract keeps each prospective binding
tagged, and the ledger extension includes its planned claim. Nothing published
makes the planned occurrence live.

The selected aggregate capability match and all fresh names must agree with
[Admission Determinism](admission-determinism.md) up to [Typed Admission Equivalence](typed-admission-equivalence.md).

## 5. Aggregate staged linearity

Across every retained result:

```text
one live capability token has at most one outstanding linear staging claim across
  authority reservation and ownable capability transfer;
no live token appears in both claim classes;
one current resource occurrence has at most one outstanding use claim
one planned output occurrence has at most one outstanding planned claim, and no
  occurrence is claimed both as current and as planned
fresh typed names do not collide
ownership and provenance obligations remain satisfiable
transaction-local carrier roles do not escape their transaction
```

Rejected, failed, and unchosen probes retain no staged state.

## 6. Sequence discipline

Sequence is resolved left-to-right.

A later child may be considered only after every earlier child fully admits. It
sees the retained reservations and claims of that prefix, but not uncommitted
primary effects as though they were committed state.

At the first child with nonempty residual:

```text
the procedure stops;
the child result is retained;
the remaining suffix is unvisited and preserved verbatim.
```

No other prefix boundary is a valid semantic result for the same fixed inputs.

## 7. Parallel transactionality and canonical allocation

All Parallel branches are evaluated against the same pre-Parallel frame and
ledger snapshot.

The procedure considers the finite set of complete branch families satisfying:

```text
every branch fully admits
capability authority footprints and ownable capability transfer claims are jointly
  pairwise disjoint on live tokens;
resource claims are pairwise disjoint
planned resource claims are pairwise disjoint
fresh names and transaction plans are compatible
ownership and provenance obligations coexist
```

If the set is empty, every probe is discarded and the original Parallel remains
residual.

If the set is nonempty, the procedure retains the canonical least feasible
family under the fixed `CanonicalOrders` of the complete frame.

Branch-local greedy selection from the full context is not valid unless proved to
produce that same globally selected family.

## 8. Ordered Choice priority

Choice branches are probed in declared order against the same pre-Choice frame and
ledger.

Stop at the first fully admitting branch and select it. Later branches are unvisited. After each failed or partial probe restore the incoming ledger and preserve the issued-name exclusions of §9 for any subsequent probe.

If no branch fully admits, the original Choice remains residual and the incoming
ledger is unchanged.

## 9. Gate discipline

A Gate procedure preserves:

```text
authority before query
canonical local matches on both sides
one fixed bounded query per evaluation occurrence
snapshot-stable verdict semantics
YES as the only crossing-positive verdict
non-success non-commitment
static GateKey identity
transactionally fixed transfer bindings and exclusive ownable capability transfer claims
complete guarded-body admission
all-or-nothing boundary transaction staging
```

If and only if YES leads to provisional acceptance, the complete guarded body is probed under `BuildTxnFrame(F,GateEvalContract_L(ε̂_L))`, formed by the same typed constructor for every ETC-valid Gate procedure from **that procedure's own** exact prepared contract. Presenting-side committed state is unchanged, receiving-side access is route-scoped, and the declared Gate-flat input domain is mandatory.
The Gate succeeds only when the complete envelope can be retained atomically.
In every other completed current Core case every Gate-local contract and reservation is discarded and the
original Gate remains residual.

Every issued query in a completed current Core procedure must resolve to the declared bounded YES, NO or UNKNOWN result. A pre-verdict abort cannot discharge this requirement. Post-YES failures must have the uniquely determined classifications of Gate Evaluation Occurrence §12.

### 9.1 Typed Deliver discipline

For a Gate with `Deliver` slots, an ETC-valid admission procedure constructs
all twelve retained plan fields and the derived `DeliveryTyping_b(s)`
subrecord by Boundary Transaction Envelope §8/§8.1, reads only the declared
`ViewSpec` and exactly permitted admission-visible source metadata, and applies
G1 and G2 at [Canonical Lifting Fold](canonical-lifting-fold.md) §§7.5–7.5.1 after the successful query/body/source-closure stage.
An imported structural Observation can be used as an `ExactCarrierRef`
`Deliver` source only with `PolicySnapshot.TransferSourceSupport`, independently
of EvidenceSupport. Undefined source or record typing discards the Gate probe.
This is a new stated semantic discipline for successor procedures, not a claim
that every older admission procedure already implemented it.



Every ETC-valid Gate procedure `L`, canonical or alternative, must, exactly on provisional acceptance following YES, probe the complete guarded body under the two-locus transaction frame `BuildTxnFrame(F,GateEvalContract_L(ε̂_L))` obtained by applying the **same declared constructor** of Complete Admission Frame §10 to **that procedure's own** prepared Gate evaluation contract, as required by Canonical Lifting Fold §7.3, with the corresponding scoped root exclusion and coherent child ledger. This frame is a function of the procedure's lawfully prepared Gate evaluation, exact transfer bindings and prepared plan identity `b`, not an arbitrary receiving-side subframe or a private implementation choice. Every contained presenting-side and receiving-side Atom receives the exact projection required by its locus. The procedure may differ in implementation but cannot add ambient carriers, capability supply, undisclosed evidence, unsupported policy reads or a new body-frame representation. It must honor the static `Body_WF(g)` type and the exact pre-query claim/locality checks of Canonical Lifting Fold §7.1.

**Correspondence boundary.** Gate Transaction Determinacy §2 pairs each procedure's separately prepared `(e,b)` by structural origin; Typed Admission Equivalence §1a then compares the two exact `TxnIn_g` inputs. This comparison permits different raw spellings across distinct derivations, never a retrospective rewrite of an issued contract.


**Issued-name and visitation discipline.**

**Issued-name exclusion (EXCL).** A Gate preparation designates a `GateEvaluationId` not issued earlier in the episode (Gate Non-Success and Non-Commitment §1), including issues in discarded probes; if none is available, the preparation fails before publication.

**Visitation (VIS).** Ordered Choice and Sequence visit only the probes the Query-Instrumented Layer K Judgment visits (§§4–5), and each reached Gate position yields at most one evaluation occurrence per probe.

## 10. Positive evidence stability

For one fixed local candidate and one fixed positive predicate, a
support-preserving evidence extension may not invalidate that predicate.

This clause does not assert global Pattern monotonicity. Ordered Choice may
select a different earlier branch when the complete frame changes.

## 11. Deterministic local choices and functional behavior

For fixed `(P,F,K₀)`, one implementation of `L` is a strict semantic function: it
may not return two different results for the same input.

Every atomic or finitely coordinated local proposal satisfies
[Admission Determinism](admission-determinism.md). Local determinate semantic selections obey the
complete frame and declared constructor contracts. This does not force
all ETC-valid procedures to choose the same raw spelling for fresh identifiers.

This clause does not assume that two independently implemented ETC-valid Pattern
procedures are already equivalent. Cross-procedure agreement requires the applicable domain and premises of [Fold Canonicity](fold-canonicity.md).

Heuristic or optimized algorithms are valid only when proved to implement the
same local and constructor rules.



Every branch-family selection, fresh-name **role, sort, structural origin and feasibility**, Gate input, and transaction plan is resolved by the canonical rules declared in the complete frame and constructor contracts. Raw fresh spelling is free up to Typed Admission Equivalence, except where §9's issued-name exclusion constrains which evaluation names a Gate preparation may designate. A prepared plan name is fixed by its issuing contract once issued. Whether that dependence on spelling can change a retained Parallel result with several Gate-bearing branches is not settled by this section.
## 12. Residual exactness

The procedure returns exactly:

```text
Residual(P,K)
```

as defined by [Exact Pattern Residual](exact-pattern-residual.md).

It may not substitute a diagnostic, semantic approximation, normalized syntax,
optimized syntax, or probe-local child remainder.

## 13. Layer discipline

The procedure may publish:

```text
admitted contracts
capability reservations and resource claims
planned resource claims
fresh-name claims
bounded Gate evaluation contracts
Boundary Transaction plans
exact residual syntax
```

It may not publish committed primary effects:

```text
live resource outputs
committed V or D_res
primary authority mutations
classified projection artifacts
GateCrossingId or Disc
```

## 14. No speculative ordinary post-context

The foundational procedure does not use a planned output of one ordinary Atom
to admit a later ordinary Atom in the same fold, except through the prospective
Fresh–Borrow binding of a `FutureOutputRef`.

That binding is the prospective-planning extension this clause anticipated:

```text
ordered planned-carrier reference   FutureOutputRef, Pattern Carrier Reference §5.1
readiness constraint                Ready Commit Group §4
canonicity theorem                  Prospective Fold Canonicity
```

Every other form of speculative ordinary post-context remains excluded.

## 15. Totality scope

The procedure must return a result for every well-formed finite input in its
scope. Termination may be established by an implementation proof using
[Lifting Termination and Decidability](lifting-termination-and-decidability.md).

A timeout, crash, or unrepresented implementation exception is not a second
semantic admission result.

Using that theorem for totality requires its result-domain hypotheses throughout the claimed input scope. A missing response cannot shrink that scope after a run.

## 16. Query-interaction companion boundary

This definition governs the ordinary retained Layer K result. It does not by
itself identify or compare discarded-probe query history.

An implementation that claims query-interaction conformance additionally
supplies the companion [Query-Instrumented Layer K Judgment](query-instrumented-layer-k-judgment.md). Inside Parallel,
its logical query issues must arise under a valid [Parallel Query Evaluation Schedule](parallel-query-evaluation-schedule.md) with each actual issue supported at its reached probe path under [Local Potential Query Envelope](local-potential-query-envelope.md) §5.

In particular, fix support before comparison. Map each actual visit prefix consistently for all its descendant issues, including losing and incomplete allocations. Keep each actual issue, exact prepared contract, citation incidence and discard path in the schedule history. Local support alone licenses neither a schedule nor omission of an issue.

That companion contract does not alter the ordinary result type or the
retained-result domain of [Fold Canonicity](fold-canonicity.md).


**Query-interaction boundary.** An issued evaluation identity remains spent throughout its episode, including if Choice or Parallel discards its ordinary retained Gate claims. This actual-history obligation cannot be reconstructed from the ordinary `(K,R,K₁)` result; the query-instrumented judgment preserves actual issue events separately. Exact prepared `(e,b)` contracts are immutable within an issued history. Typed α-equivalence between different derivations and authorized later reuse of a released `b` remain lawful. For citation and terminal release in Parallel, see Parallel Query Evaluation Schedule §4.2.

---

**Declared prerequisites**

[Admission Determinism](admission-determinism.md) · [Admitted Pattern Structure](admitted-pattern-structure.md) · [Bounded Repeat Desugaring](bounded-repeat-desugaring.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Complete Admission Frame](complete-admission-frame.md) · [Exact Pattern Residual](exact-pattern-residual.md) · [Gate Non-Success and Non-Commitment](gate-non-success-and-non-commitment.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Pattern Carrier Reference](pattern-carrier-reference.md) · [Pattern Grammar](pattern-grammar.md) · [Positive Evidence Stability](positive-evidence-stability.md) · [Staged Admission Ledger](staged-admission-ledger.md) · [Typed Admission Equivalence](typed-admission-equivalence.md)

**Used as a prerequisite by**

[Atomic Admission Determinacy](atomic-admission-determinacy.md) · [Canonical Fold Conformance](canonical-fold-conformance.md) · [Exact Residual Uniqueness](exact-residual-uniqueness.md) · [Fold Canonicity](fold-canonicity.md) · [Gate Transaction Determinacy](gate-transaction-determinacy.md) · [Layer K Failure and Residual Projection](layer-k-failure-and-residual-projection.md) · [Ordered Choice Determinacy](ordered-choice-determinacy.md) · [Parallel Bundle Determinacy](parallel-bundle-determinacy.md) · [Prospective Atom Admission Determinacy](prospective-atom-admission-determinacy.md) · [Prospective Fold Canonicity](prospective-fold-canonicity.md) · [Sequential Prefix Determinacy](sequential-prefix-determinacy.md) · [Sortwise Fresh-Name Eligibility](sortwise-fresh-name-eligibility.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
