[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Layer K Failure and Residual Projection

## 1. Purpose

Two canonical fold runs may return residual Patterns that look similar while
having materially different semantic histories:

```text
an unresolved future-dependent input;
a failed capability match;
a failed non-authority predicate;
no globally feasible Parallel allocation;
no fully admitting Ordered Choice branch;
a Gate rejected before query;
a Gate verdict of NO;
a Gate verdict of UNKNOWN;
a guarded body that residualized;
a boundary transaction plan that aborted.
```

Several of these outcomes return the unchanged source constructor. They are not
therefore one semantic result class.

This note defines the interface-relative admission failure and residual object
used by *Pattern Subsumption* (outside Core).

## 2. Canonical admission derivation

Fix one canonical fold result:

```text
fold_lift(P;F,K0) = (K,R,K1).
```

The **canonical admission derivation** is the finite constructor-local proof
object recording the semantic decisions of that fixed result for this projection. It is extracted from the actual admission traversal and includes the applicable items below.

```text
resolved or unresolved declared references;
canonical aggregate matches;
selected Ordered Choice branch, if any;
existence and canonical choice of a complete Parallel allocation;
Gate preparation, query, verdict, guarded-body, and transaction-plan stages;
retained staged-ledger extensions;
exact residual reconstruction.
```

This projection omits the following implementation details.

```text
solver search order;
backtracking history;
wall-clock timing;
implementation exception paths;
which failed branch happened to be inspected first.
```

It does not replay the search or infer that omitted probes had no effect on eligibility. Use the actual traversal for issue exclusions and the applicable uniqueness premises for comparisons across traversals.

## 3. Admission disposition

The **admission disposition** is:

```text
Full:
  R = Empty;

PrefixResidual:
  R != Empty and Covered(K) != ∅;

WholeResidual:
  R != Empty and Covered(K) = ∅.
```

`Covered(K)` is the source coverage of the admitted structure
([Admitted Pattern Structure](admitted-pattern-structure.md) §9). The three cases are exhaustive and mutually
exclusive for every canonical fold result.

The classification is invariant under presentation normalization of empty child
witnesses ([Typed Admission Equivalence](typed-admission-equivalence.md) §8): an admitted `Empty` contributes no
covered position. In particular, a Sequence whose admitted prefix consists only of
`Empty` children, and whose next child residualizes without coverage, is
`WholeResidual` even though its residual omits the admitted `Empty` children
([Exact Pattern Residual](exact-pattern-residual.md) §4).

A non-empty Sequence residual with no admitted coverage therefore falls
under `WholeResidual`.

In the current core, `PrefixResidual` arises only through Sequence or bounded
Repeat desugared to Sequence: only a Sequence retains admitted children beside a
non-empty residual. Parallel, Ordered Choice, and Gate are
transactional whole-constructor units.

Disposition is not an ordering. In particular, no rule says:

```text
Full is always safer than PrefixResidual;
PrefixResidual is always safer than WholeResidual.
```

A refusal or residual may be a security-enforcing result.

## 4. Admission stop classes

The **admission stop class** records the semantic reason the canonical fold did
not fully admit the next protected constructor.

### Atom classes

```text
UnresolvedDeclaredInput
MalformedClosedProposal
ResourceOccurrenceRefusal
OwnershipOrLivenessRefusal
ProtectedResourceAlreadyClaimed
CapabilityAggregateMismatch
NonAuthorityPredicateRefusal
FreshnessOrProvenanceRefusal
```

`UnresolvedDeclaredInput` is not malformedness. It records a lawful
future-dependent Atom left for a later residual episode.

Refusals of a prospective binding ([ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) §4) use
the existing classes:

```text
no anchored producer, or published-but-unresolvable role
                                       -> UnresolvedDeclaredInput
planned occurrence already claimed     -> ProtectedResourceAlreadyClaimed
prospective type or locality mismatch  -> ResourceOccurrenceRefusal
policy refusal of the prospective Borrow
                                       -> NonAuthorityPredicateRefusal
```

### Parallel classes

```text
NoCompleteParallelPlan
```

The class means that the finite family of globally compatible complete branch
plans is empty. It does not select one branch as the unique culprit.

### Ordered Choice classes

```text
ChoiceExhausted
```

The class means that all branches were reached in order and none fully admitted from the restored pre-Choice ledger under the issue exclusions then in force. Probe-local residuals remain discarded. The semantic projection may
record the finite branch disposition vector when the interface protects it; it
never records implementation probe timing.

### Gate classes

```text
PresentingAuthorityRefusal
ReceivingAuthorityRefusal
PreQueryStructuralRefusal
VerdictNO
VerdictUNKNOWN
GuardedBodyResidual
BoundaryTransactionAbort
```

These classes are distinct by default even though each produces no crossing and
returns the unchanged whole Gate residual.



A current live-resource Relocate source refused by the presenting-side committed `ResourceLocal` check of Boundary Transfer Contract §7, a Relocate source already appearing in `dom(ResourceClaims(K_g))`, and infeasibility/collision of the names required to publish the prepared Gate evaluation contract are classified as `PreQueryStructuralRefusal` with query stage `NotPrepared`. These are source-formation/pre-query validity checks performed before publication of a prepared `GateEvalContract(ε̂)`; they do not obtain a verdict, and their mere attempted allocation does not create `PreparedAndNotIssued`. If the future source defines a distinct **after-preparation, before-issue** failure, apply §5's own rule instead of rewriting that event as `NotPrepared`.
## 5. Gate query stage

The projection records one Gate query-stage value:

```text
NotPrepared
PreparedAndNotIssued
IssuedNO
IssuedUNKNOWN
IssuedYESBodyResidual
IssuedYESPlanAbort
IssuedYESAdmitted
```

`PreparedAndNotIssued` is available only when the current Gate schema has a
semantic pre-issuance refusal after preparation. It is not inferred merely from
an implementation retry path.

The query stage preserves authority-before-query. A replacement may not convert
`NotPrepared` into a verdict-bearing result while claiming that only a reason
label changed.

In completed current Core admission the three pre-query stops of §4 have stage `NotPrepared`. VerdictNO and VerdictUNKNOWN use IssuedNO and IssuedUNKNOWN respectively. GuardedBodyResidual uses IssuedYESBodyResidual. PostVerdictReservationInvalidation and BoundaryEnvelopeValidationFailure both give BoundaryTransactionAbort at IssuedYESPlanAbort. GateAdmitted uses IssuedYESAdmitted without a local stop. Enclosing discard preserves this local classification. There is no stage for an issued pre-verdict abort.



**Prepared-name staging.** `NotPrepared` applies when structural and name-formation refusal occurs before a prepared Gate evaluation is published. It must not collapse `PresentingAuthorityRefusal` or `ReceivingAuthorityRefusal` into structural refusal. A post-preparation, pre-issue stop remains `PreparedAndNotIssued` where that source-specific case actually occurs.
## 6. Probe outcome projection

The **probe outcome projection** contains only constructor decisions that the
canonical semantics makes meaningful:

```text
Ordered Choice:
  the least fully admitting branch, or ChoiceExhausted;
  optionally the protected abstract branch-disposition vector;

Parallel:
  whether the complete feasible-family set is empty;
  on success, the canonical selected allocation family;

Gate:
  preparation stage, fixed verdict class, guarded-body full/residual class,
  and transaction-plan retain/abort class.
```

A probe discarded by a transactional constructor publishes no staged ledger
extension. Its semantic outcome may still matter to selection or query-emission
frontiers; publication and semantic occurrence are not the same claim.

## 7. Residual interface projection

Take this projection from the fixed derivation of §2. Uniqueness of the ordinary triple alone does not determine the stop classes recorded by that derivation.

For substitution interface `chi = (I,rho_1,rho_2)`, define:

```text
ResProj_I(P,K,R,K1)
```

as the finite typed projection containing:

```text
AdmissionDisposition;
StopClass and GateQueryStage where applicable;
abstract roles already covered by retained admitted structure K;
abstract roles still represented in exact residual R;
protected residual constructor envelopes;
residual incidence and required order;
retained staged claims, reservations, Gate plans, and evidence-use maps;
selected branch or allocation roles protected by I;
typed fresh-name support;
abstract OutcomeRoles realized by the result.
```

A protected residual Gate remains a Gate envelope. A protected residual Choice
remains an ordered selection envelope. A protected residual Parallel remains an
all-or-nothing allocation envelope. Residual projection does not normalize
these constructors into a bag of pending operations.

## 8. Admission outcome observation policy

An **admission outcome observation policy**:

```text
Omega_FR
```

is a finite typed interpretation of the interface `OutcomeRoles`. It declares:

```text
which dispositions are externally distinguished;
which stop and reason classes are distinguished;
whether NO and UNKNOWN remain distinct;
whether branch/allocation probe summaries are protected;
whether the exact residual projection is protected;
which covariant residual classes permit certified additional progress.
```

The default policy is exact on every declared OutcomeRole.

A lawful abstraction is a typed function from concrete semantic classes to an
abstract interface class. It may map `NO` and `UNKNOWN` to one declared
`NonPositive` class only when the interface does not rely on the distinction.
It may not pretend that the two concrete verdicts are definitionally equal.

## 9. Phase-preserving abstraction

Outcome abstraction is **phase preserving** when it never identifies:

```text
Layer K refusal or residualization
```

with:

```text
Layer E direct failure or blockage.
```

The default policy is phase preserving. Moving a validation from admission to
execution is not a local reason-code rewrite: execution may reserve, commit,
disclose, or fail after events that the original never permitted.

A future failure-deferral theorem may permit such a move only with a complete
proof of no earlier protected effect, no earlier disclosure, equal atomicity,
and compatible failure closure. No such theorem is implicit here.

## 10. No first-failure projection

For Parallel infeasibility, Choice exhaustion, and overlapping failure causes,
the projection never chooses an arbitrary first cause.

It records the canonical semantic object:

```text
empty feasible-family set;
complete protected branch-disposition family;
complete declared failure-cause family at Layer E.
```

Scheduler or solver order is not a semantic optimization boundary.

## 11. Scope

This note defines the projected object. It does not yet say when a replacement
may make additional residual progress, when two projected outcomes refine one
another, or how refinement composes. Those are
*Certified Residual Progress* (outside Core), *Failure and Residual Refinement* (outside Core), and
*Failure-Residual Refinement Composition* (outside Core).

---

**Declared prerequisites**

[Admitted Pattern Structure](admitted-pattern-structure.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Exact Pattern Residual](exact-pattern-residual.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Gate Non-Success and Non-Commitment](gate-non-success-and-non-commitment.md) · [Layer K Contextual Admission Semantics](layer-k-contextual-admission-semantics.md) · [Pattern Substitution Interface](pattern-substitution-interface.md) · [Staged Admission Ledger](staged-admission-ledger.md)

**Used as a prerequisite by**

[Canonical Fold Conformance](canonical-fold-conformance.md) · [Gate Transaction Determinacy](gate-transaction-determinacy.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
