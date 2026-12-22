[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Linear Use Discipline

## 1. Axiom

Every live capability token and every current live resource occurrence used by an
admitted semantic operation follows one declared linear disposition.

No operation may silently duplicate, retain, resurrect, or independently reuse an
object contrary to that disposition.

## 2. Capability-token discipline

For capability use as admission authority, a live token first follows:

```text
Available
  -> Reserved(reservation_id).
```

Its terminal transition is then fixed by the owning semantic contract:

```text
Reserved(reservation_id)
  -> Spent
```

when that terminal outcome declares `Spend`, or:

```text
Reserved(reservation_id)
  -> Available
```

when that terminal outcome declares `Release`.

This use-state machine does not require every exclusive staging role of the same
ownable token to be encoded as `Reserved`. A separately typed source-carrier
movement or transformation claim may hold an `Available` token exclusively while
leaving its authority-use state unchanged, provided the admission/staging
discipline forbids any incompatible independent use and the fixed commit
contract supplies exactly one lawful success or noncommit disposition. Such a
claim grants no second authority line and is not itself a successful use.

### Exclusive reservation

An Available token may be reserved by at most one outstanding reservation.

### Exact terminal authority disposition

For an ordinary successful Action completion, every admission-authority
reservation selected for that occurrence has terminal disposition `Spend` and
becomes `Spent` exactly once. This terminal `Spend` is the capability
**discharge** of that reservation. It does not silently reappear as `Available` in the
post-state.

For a committed declared failure class, the terminal disposition of each
reservation is the `Spend` / `Release` entry that the owning occurrence contract
already fixed for that failure class before admission completed. This axiom
requires only that such an entry exist, be total over the occurrence's
reservations, be indexed by declared failure class rather than by failure
payload, and be fixed before Layer E begins; which contract supplies it is
settled downstream, at the definitions that own occurrence and boundary
contracts. A committed semantic failure therefore does not by itself imply that
every reserved authority use committed. Private failure payload, representation
choice, executor strategy, and scheduler order may not change the declared
disposition.

Atomic commit contracts must likewise fix every direct-failure reservation
disposition before Layer E begins. No executor may choose it at failure time.

### Noncommit release

If the owning staged operation does not itself commit a semantic Success or
DeclaredFailure outcome — including operational abort or terminal blockage before
that group's own commit — every outstanding authority reservation has terminal
disposition `Release` and returns to `Available`. An **abort release** is this
noncommit transition when the cause is operational abort rather than blockage.

Release is not successful use and does not create a second token. A
`DeclaredFailure`-class `Release` is also not successful use: it is the
predeclared statement that this reservation's authority use did not commit even
though the group's failure outcome did. A release may occur only through one of
these fixed declared-failure or noncommit routes; it is never an executor-selected
refund after the fact.

### No post-spend use

A Spent token cannot authorize another operation.

Historical provenance may retain its identity and discharge record.

## 3. Resource-occurrence discipline

Each bound current live resource occurrence receives one declared disposition.

### Borrow

```text
Borrow(ρ)
```

preserves the same current occurrence:

```text
current_{Σ+}(r) = ρ = current_{Σ-}(r)
```

Borrow does not imply noncontribution. A borrowed occurrence may contribute to a
new output while remaining live.

### Advance

```text
Advance(r,k)
```

replaces the current occurrence with its unique immediate successor:

```text
(r,k) V (r,k+1)
```

The prior occurrence becomes historical.

### Retire

```text
Retire(r,k)
```

consumes the current live occurrence terminally:

```text
(T, Live, k) -> (T, Consumed, k)
```

It creates no automatic successor.

## 4. One disposition per bound input

Within one committed ordinary occurrence, each bound input occurrence has exactly
one disposition:

```text
Borrow
Advance
Retire
```

A resource may not be both preserved and retired, or advanced twice, in one
occurrence.

## 5. Linearity and derivation are independent

Disposition answers:

```text
what happens to the input's liveness and identity chain?
```

Derivation answers:

```text
which outputs semantically derive from it?
```

Therefore all of the following are meaningful:

```text
Borrow + contributing
Borrow + noncontributing
Advance + contributing
Retire + contributing
Retire + successorless
```

## 6. Parallel and repeated use

Two branches or occurrences may use distinct tokens or distinct resource
occurrences.

They may not create independent uses of one live linear object.

Static repetition duplicates syntax, not runtime authority or resource
occurrences. Each dynamic repetition must independently satisfy this discipline.

## 7. Relation to ownership

[Unique Ownership](unique-ownership.md) prevents simultaneous conflicting owners.

Linear Use Discipline prevents silent temporal reuse and unlawful occurrence
evolution.

Neither axiom is derived from the other.

---

**Declared prerequisites**

[Capability Token](capability-token.md) · [Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md) · [Unique Ownership](unique-ownership.md) · [Version Succession](version-succession.md)

**Used as a prerequisite by**

[Action Occurrence](action-occurrence.md) · [ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Authority Comparison Frame](authority-comparison-frame.md) · [Authority Conservation](authority-conservation.md) · [Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Boundary Transfer Contract](boundary-transfer-contract.md) · [Delegate Adequacy](delegate-adequacy.md) · [ETC-Valid Executor](etc-valid-executor.md) · [Execution Footprint and Independence](execution-footprint-and-independence.md) · [Failure Propagation Contract](failure-propagation-contract.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Independent Commit Commutation](independent-commit-commutation.md) · [Internal Transformation Embedding Contractiveness](internal-transformation-embedding-contractiveness.md) · [Local Capability Context](local-capability-context.md) · [No Cross-Episode Authority Laundering](no-cross-episode-authority-laundering.md) · [Parallel Bundle Determinacy](parallel-bundle-determinacy.md) · [Pipeline Independence Completeness](pipeline-independence-completeness.md) · [Pipeline Readiness Completeness](pipeline-readiness-completeness.md) · [Primary Effect Projection](primary-effect-projection.md) · [Realization Commit Groups](realization-commit-groups.md) · [Root Commitments Do Not Entail Ontology Closure](root-commitments-do-not-entail-ontology-closure.md) · [Routing Reification](routing-reification.md) · [Staged Admission Ledger](staged-admission-ledger.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
