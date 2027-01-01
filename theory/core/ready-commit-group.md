[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Ready Commit Group

## 1. Definition

For a semantic executor state `S_E`, `Ready_X(S_E,q)` holds exactly when the following conditions hold.

## 2. Pending status

`Status(q) = Pending`. Terminal groups are never Ready again. `Ready` is not a stored status; it is the predicate defined by this note.

## 3. Quotient predecessors

Every strict predecessor has Succeeded. If a predecessor Failed or was Blocked,
blocking completeness marks `q` Blocked; it never waits indefinitely.

## 4. Admitted carrier validity

Every staged claim named by `Theta(q)` remains valid and assigned to `q`. In
particular, every authority-reserved capability remains the exact live reserved
token selected for that group; every ownable capability transfer claim still
names the exact live source carrier, remains exclusive against independent
authority or transfer use, and preserves the source ownership required until
atomic commit; and every required current resource occurrence remains live under
its claim. A transfer claim need not put the capability token in `Reserved`
state. A planned resource claim ([Staged Admission Ledger](staged-admission-ledger.md) §3.1) is valid when
its producer has Succeeded, the exact planned occurrence is current and owned
at the consumer's locus, and the claim is still outstanding and assigned to
`q`. Before the producer succeeds the claim is dormant and cannot make `q`
Ready. If the producer fails, §3 blocks `q`. These validity conditions are explicit fields of the fixed problem; they
are not supplied by scheduler discretion.

### 4.1 E-publication fresh-claim validity (RV-FRESH)

For every E-publication supply `c ∈ footprint(q)` with derived source-owned
`PubTarget(c)=(q,ρ,T,v)` ([Realized Execution Problem](realized-execution-problem.md) §2.4.1), the fresh
claim is valid at a Pending group's attempted readiness exactly when:

```text
RV-FRESH-1  c occurs once in Theta(q)'s exact staged-claim footprint and
            remains Outstanding in ReservationState, assigned to q;
RV-FRESH-2  PubTarget(c) names the already fixed success role ρ of
            EventSchema(q), with supplied value v of its declared sort T;
RV-FRESH-3  no other executable group owns c; by unique claim
            finalization, its Outstanding state entails that the value
            has not yet been consumed and published by an E-success role;
RV-FRESH-4  the source, namespace, typed disjointness and no-orphan rules
            were established by the admitted/realized assembly, rather
            than inferred from an executor-time fresh-name choice.
```

`RV-FRESH` is a predicate over the fixed problem and its semantic executor
state. Conditions 2 and 4 are established by well-formed `EAIn`/`Theta`, not
fresh admission decisions at readiness. `ReservationState` supplies the
current outstandingness and ownership facts. Condition 3 is a consequence
of the fixed single-consumer finalization law and this current state, not
a demand to search or reinterpret an EventStore. The checks are neither
contingent on an uncommitted publication being already present nor on a
future result. Checking a prospective identity does not consume or publish it.

No name supply can be minted, reassigned, or recovered from a different
contract at Layer E. A citation by another role, a structural key, a
`GateEvaluationRef` whose query has already been issued at K, or a future
planned producer output is not an extra **fresh publication claim owned by q**
merely because it is mentioned in `Theta(q)` or `Capsule(q)`. Resource planned
claims retain their distinct, producer-predecessor-gated validity rule in §4.

If a required E-publication supply is absent from the ledger-to-group mapping,
its typed role is absent, or two roles try to consume the same supply,
`EAIn` is invalid under Realized Execution Problem §2.4.1; the executor cannot reinterpret that
assembly defect as a scheduler-chosen non-Ready state. If a genuinely
outstanding claim has been invalidated in a reachable state, the relevant
execution-preparedness/conflict-completeness law must account for the invalidation;
readiness cannot silently repair it. The separate claim that every
predecessor-complete Pending group becomes Ready still belongs to
[Execution Completeness Conditions](execution-completeness-conditions.md) and [Pipeline Readiness Completeness](pipeline-readiness-completeness.md),
not this definition.

### 4.2 First-scope outstandingness instance (relative)

For the one-record, one-Deliver `W1Scope(b)` instance of Realized Execution Problem §2.4.3, the
E-publication part of `RV-FRESH` checks exactly the crossing claim, the
record Observation claim and the Gate DeliveryId claim. All three are
outstanding and assigned to `q_b` in `Start_E(X)` by the canonical initial
executor state. Their designated consumers are respectively `GXRoleKey(b)`,
`StructuralRecordRoleKey(b,j)` and `GDRoleKey(b,s)`; none has published at
readiness. Issued `GateEvaluationId` and `BoundaryTxnPlanId b` are not
additional E-publication checks. This is a conditional discharge of the
fresh-claim component of Ready §4, not an independent construction of
`AtomicClosure`, a result of `Theta(q_b)`, or an unconditional claim of
execution readiness.

## 5. Atomic completeness

For an Atomic group, the fixed realized problem contains the complete Atomic
contract structure. Every contained occurrence and transaction plan required
by its Boundary Transaction is represented in the group and complete Theta(q),
including declared validation operations, named input references and successful
output roles. Check this structure against [Boundary Transaction Realization](boundary-transaction-realization.md),
[Realization Commit Groups](realization-commit-groups.md) and [Realized Execution Problem](realized-execution-problem.md) §2.3.

Current claim validity, carrier liveness and predecessor-produced input
availability are checked by §4. Successful contained computation results need
not exist before the attempt. Content-dependent checks execute inside Theta(q)
under §6. Readiness authorizes one complete Atomic group attempt.

## 6. Outcome checks are not readiness gaps

Any content-dependent, policy-dependent, or private execution condition not
already guaranteed by §§3–5 is evaluated inside `Theta(q)` after selection and
produces Success or a declared semantic failure. A false condition may not leave
a predecessor-complete group permanently Pending.

## 7. No scheduler discretion

Readiness is a semantic predicate over fixed `X` and the complete semantic executor state `S_E`. It may inspect only the semantic fields of `S_E` required by §§2–5; implementation state is not an input. The scheduler may choose among Ready groups; it may not define readiness or write a `Ready` status into semantic state.

---

**Declared prerequisites**

[Commit Group Quotient](commit-group-quotient.md) · [Failure Propagation Contract](failure-propagation-contract.md) · [Realized Execution Problem](realized-execution-problem.md) · [Semantic Executor State](semantic-executor-state.md)

**Used as a prerequisite by**

[ETC-Valid Executor](etc-valid-executor.md) · [Execution Completeness Conditions](execution-completeness-conditions.md) · [Execution Strategy](execution-strategy.md) · [Independent Commit Commutation](independent-commit-commutation.md) · [Independent Commit Outcome Stability](independent-commit-outcome-stability.md) · [Layer E Typed-Renaming Transition Equivariance](layer-e-typed-renaming-transition-equivariance.md) · [Local Commit Determinacy](local-commit-determinacy.md) · [Pipeline Readiness Completeness](pipeline-readiness-completeness.md) · [Prospective Binding Execution Adequacy](prospective-binding-execution-adequacy.md) · [Semantic Commit Step](semantic-commit-step.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
