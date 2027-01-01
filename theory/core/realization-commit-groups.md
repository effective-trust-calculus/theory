[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Realization Commit Groups

## 1. Purpose

Graph representation may split one semantic plan across several nodes. Execution
must still know which represented parts may commit independently and which must
commit all-or-nothing.

A **commit group** supplies that information.

## 2. Commit group identity

Every execution-relevant FlowGraph node belongs to one typed group:

```text
cg(n) : CommitGroupId
```

Representation-only nodes may either inherit the group of their semantic origin
or be explicitly marked non-committing.

### 2.1 Typed canonical role hosts and referenced identities

For the **reference-node discipline** selected by a fixed
`RFrame`, an admitted semantic role `r` has an
owner `Own(r)` read from its typed occurrence/transaction and declaration/slot
key. `Own(r)` is not the identity or origin of the **carrier referenced** by the
role. In particular, an occurrence-owned `srcproj_R(τ,π)` can cite a previously
committed artifact without making that artifact a node of the occurrence's
executable group.

For nodes in that reference representation distinguish:

1. **Required semantic hosts:** a node realizing a distinguished required Action,
   boundary, carrier-interface, or declaration-/slot-indexed plan/support role
   **as a reference-profile endpoint/validation obligation**. It is execution-relevant
   in the group of the admitted owner: the ordinary `Independent` group or,
   after Boundary Transaction containment, the enclosing `Atomic` group.
   This includes the terminal roles of [Realization Footprint](realization-footprint.md) §§2.2–2.3, `srcproj_R`, the three declaration-indexed plan
   roles, and Gate-side support roles. One group does not imply one event or one
   independent semantic commit per node.
2. **Referenced carriers without an owned role:** a cited source or evidence
   **identity** (a cited evidence artifact, or any non-input projection source
   family of [Classified Projection Observation](classified-projection-observation.md) §2, such as an available
   Observation Artifact, a committed structural record, a boundary-delivered
   carrier view or an admitted external fact) that a role cites, without itself
   being a hosted canonical realization role, is not assigned the referrer's
   executable group. A materialized representation-only carrier reference has no semantic
   spend/commit obligation arising from citation alone. The
   reference-node discipline uses the distinct occurrence-owned role of
   [Action Occurrence Realization](action-occurrence-realization.md) §7 instead of co-hosting this artifact node.
3. **Representation-only structure:** a refinement-path interior, structural or
   indexing/inspection representation that hosts no required execution-duty
   endpoint may inherit the owning group or be `NonCommitting` under §2.

This is a **positive classification for this reference-node discipline**,
not a blanket equation
`ExecRelevant_R(n) iff Roles(n) ≠ ∅` for every alternative profile. In
particular [FlowGraph Node Families](flowgraph-node-families.md) §5 retains the genuinely
representation-only `NonCommitting` allowance for evidence, failure-support and auxiliary-plan nodes. Any all-profile typed
responsibility/readout rule must state how such copies discharge required
group semantics; no new duty-index/`OriginIndex` is invented here.

Co-hosting roles from different owners cannot combine distinct executable
groups; merely sharing an Atomic group after containment never merges semantic
role origins. Under the reference-node discipline no node hosts roles of two
owners, including two occurrences contained in one Atomic group. `origin_N` and provenance alone are not an executable-duty test.

## 3. Group modes

A commit group has one mode:

```text
Independent
Atomic
NonCommitting
```

### Independent

The group is one execution unit whose completion may commit independently after
its prerequisites are satisfied.

An ordinary Action Occurrence receives an independent group unless a stronger
admitted transaction encloses it.

This definition does not prescribe how many implementation instructions perform
the unit.

### Atomic

Every successful semantic postcondition represented by the group commits, or
none does.

Every Boundary Transaction Envelope receives exactly one atomic group.

Contained ordinary occurrences keep their ActionOccurrenceIds but inherit the
transaction's atomic commit group.

### NonCommitting

The node is a structural or inspection representation with no independent
semantic commit.

## 4. Group origin closure and separation

### 4.1 Atomic closure

If one node is required to validate or commit another node in the same atomic
semantic envelope, the complete required node family must share the same atomic
CommitGroupId.

No boundary payload node may escape the group of its Boundary Transaction.

### 4.2 Ordinary closure

For an ordinary Action Occurrence `τ` not enclosed by an admitted transaction,
every execution-relevant node of `RFoot(τ)` shares the one `Independent`
CommitGroupId assigned to `τ`.

Representation-only nodes either inherit that group or are explicitly marked
`NonCommitting`, per §2.

This is the ordinary counterpart of §4.1. [Realization Footprint](realization-footprint.md) §5 already
requires that representing any execution-relevant part of `τ` entails
representing all required members of `RFoot(τ)`; §4.2 carries that closure from
representation to commit-group membership.

### 4.3 Separation

Distinct unenclosed Action Occurrences receive distinct `Independent`
CommitGroupIds.

Distinct Boundary Transaction Envelopes receive distinct `Atomic`
CommitGroupIds.

Occurrences enclosed by one Boundary Transaction retain distinct
ActionOccurrenceIds while sharing that transaction's `Atomic` CommitGroupId, as
stated at [Realization Footprint](realization-footprint.md) §6.

### 4.4 Origin exhaustion

In a canonical realization under the current Pattern grammar, every
`Independent` CommitGroupId originates from exactly one unenclosed Action
Occurrence, and every `Atomic` CommitGroupId from exactly one Boundary
Transaction Envelope.

No executable group arises without an admitted origin.

The clause is scoped to canonical realization under the current grammar. A later
extension introducing a further executable-group origin must revise this clause
explicitly rather than relying on it silently.

## 5. Commit dependencies

Commit-group membership is not a graph edge.

Dependencies between groups are represented explicitly in `F_dep`.

Nodes in the same atomic group may have internal structural or validation edges,
but Layer E must not treat those edges as permission for partial semantic
publication.

## 6. Failure

A failed atomic group may emit only the bounded failure or non-commit outcome
allowed by its admitted contract.

It may not leave successful subgroup effects committed.

## 7. Representation neutrality

An implementation may use one database transaction, a distributed protocol, or
another mechanism. The semantic requirement is all-or-nothing commitment at the
ETC boundary.

---

**Declared prerequisites**

[Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Linear Use Discipline](linear-use-discipline.md) · [Realization Footprint](realization-footprint.md)

**Used as a prerequisite by**

[Aggregate Generator Projection](aggregate-generator-projection.md) · [Boundary Transaction Realization](boundary-transaction-realization.md) · [Commit Group Quotient](commit-group-quotient.md) · [FlowGraph](flowgraph.md) · [FlowGraph Node Families](flowgraph-node-families.md) · [Layer E Fresh-Identity Support Stability](layer-e-fresh-identity-support-stability.md) · [Planned Supply Order Redundancy](planned-supply-order-redundancy.md) · [Reference Realization Existence](reference-realization-existence.md) · [Typed FlowGraph Isomorphism](typed-flowgraph-isomorphism.md) · [Visibility Snapshot](visibility-snapshot.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
