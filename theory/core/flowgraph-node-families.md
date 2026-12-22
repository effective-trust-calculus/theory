[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# FlowGraph Node Families

## 1. Node kinds

The current FlowGraph node-kind vocabulary is:

```text
ActionPlan
BoundaryCommit
CarrierInterface
SemanticSupport
Structural
```

Every node has exactly one primary kind. Typed annotations refine that kind.

## 2. Action-plan node

For each admitted ordinary Action Occurrence `τ`, the canonical realization has
one distinguished node:

```text
act_R(τ) : ActionPlan
```

It preserves:

```text
ActionOccurrenceId
source Atom position
ordinary locus
ActionSpec identity
commit group
```

It represents the planned local semantic operation. It is not a committed
Action event.

## 3. Boundary-commit node

For each Boundary Transaction plan `b`, the canonical realization has one
distinguished node:

```text
bnd_R(b) : BoundaryCommit
```

It preserves:

```text
BoundaryTxnPlanId
GateKey
GateEvaluationRef
presenting locus
receiving locus
atomic CommitGroupId
```

Through its complete boundary realization footprint, the node also preserves every exact Gate-attestation structural-record plan reference and prospective Observation identity retained by the admitted Boundary Transaction.

Every boundary-classified dependency and every presenting-to-receiving carrier
segment owned by `b` factors through this node. Non-carrying constructor control
among contained occurrences may cross realized domains without becoming a
boundary segment.

The node represents a possible atomic commit. It is not already a Successful
Gate Crossing.

## 4. Carrier-interface node

A `CarrierInterface` node represents one typed semantic carrier role relevant to
realization, such as:

```text
committed input resource occurrence
planned output resource occurrence
capability reservation or pre-existing/committed capability carrier view
separately represented planned capability-result interface when an admitted
  plan and fixed profile license it (not the mutation-plan host)
pre-existing/committed classified projection artifact carrier view
occurrence-owned carrier/reference interface for an admitted projection source
boundary-presented or boundary-received carrier role
bounded attestation or declared-fact role
```

The node may refer to private content without containing or disclosing that
content.

## 5. Semantic-support node

A `SemanticSupport` node represents a typed execution or validation fact that is
not itself the primary action or boundary commit, including:

```text
planned version succession
planned resource derivation record
capability provenance plan
evidence-use reference
discharge obligation
declared failure-class support
auxiliary record plan
projection-source relation
mutation-plan role keyed by AuthMutPlanRef(tau,m)
projection-plan role keyed by ProjPlanRef(tau,pi)
local-delivery-support role keyed by (tau,pi,delta)
bounded structural record plan
Gate-evaluation local authority support
Gate-delivery compact support
```

**S20-P4 reference-profile plan-role classification (D-P4-1).** The
distinguished mutation-plan, projection-plan and ordinary
local-delivery-support plan roles are `SemanticSupport` when the fixed
realization frame selects the current P4 reference-node discipline. Their admitted
keys are `AuthMutPlanRef(τ,m)`, `ProjPlanRef(τ,π)`, and `(τ,π,δ)`. These nodes
retain declarations and exact future-effect/view contracts; they are *not* the
committed authority result, a committed classified Observation Artifact, or a
DeliveryCommitment. A local-delivery plan still preserves the declared view role.
A Gate's `ContainedProjection(τ,π)` and any internal `AuthorityUse` to that
projection resolve to the **projection-plan role**, not an invented artifact
carrier node. A separate artifact/value view may be represented only when its
admitted contract and selected profile actually require it; representing a plan
never creates or exposes its eventual payload.

This classification does **not** apply to ordinary planned resource outputs:
these have output `CarrierInterface` roles and may feed prospective consumers
through `PlannedResourceSupply` ([Canonical Realization](canonical-realization.md) §9.1). Nor does it
claim all future capability outputs can be consumed inside the same admission;
[ActionSpec Semantic Contract](actionspec-semantic-contract.md) §5.1 forbids using a not-yet-created capability
to satisfy a requirement.

For one admitted ordinary Action Occurrence `τ`, the P3 rules additionally
specify the following three private `SemanticSupport` role families
([Action Occurrence Realization](action-occurrence-realization.md) §§4, 4a, 7):

```text
ev_R(τ,u)    evidence-use reference, one per evidence-use slot u
fail_R(τ,c)  declared failure-class support, one per class c in Fail_a
aux_R(τ,z)   auxiliary record plan, one per auxiliary declaration z
```

Each has the singleton footprint `{loc(τ)}`. A role node that is
execution-relevant, in particular one through which a failure-class or
auxiliary-plan outcome is validated or committed, belongs to `τ`'s executable
group. That group is `τ`'s `Independent` group, or the enclosing `Atomic` group
when a Boundary Transaction contains `τ` ([Realization Commit Groups](realization-commit-groups.md) §§4.1–4.2).
Only a node that is genuinely representation-only may instead be
`NonCommitting` (§2). That is a representation choice. It never removes the
role, or the failure-class entries, auxiliary plan or evidence binding it
records, from `τ`'s commit semantics.
Declared failure-class support retains the class and its
`FailAuthRule_τ(c,·)` entries for a possible declared-failure publication; it
is distinct from the discharge obligation of a successful use. An auxiliary
record plan is a planned record shape, not a committed record. Under
[Realization Footprint](realization-footprint.md) §2.3 (D-P3-1), a node hosting a role of one of these
families hosts only roles of that family from `τ` and meets no dependency edge
other than that family's keyed edges. This is the S20 SQ4 node-family rule for these three families; the
families of projection-plan, mutation-plan and local-delivery-support roles
remain open for other lawful realization frames (S30); under the P4 reference-node
discipline they are fixed by the classification above.

For one admitted Boundary Transaction plan `b` associated with accepted Gate
evaluation `epsilon`, the canonical realization uses two distinguished **Gate
evaluation support roles**:

```text
eval_R^-(b) : SemanticSupport at lambda^-
eval_R^+(b) : SemanticSupport at lambda^+
```

Each is side-local. It retains the exact selected local Gate authority footprint
for that side and belongs to the transaction's one Atomic group. Representation
of the support role grants no authority and does not move the selected capability
to the other side.

For every retained `j in StructuralRecordPlan_b`, canonical boundary realization
uses one **boundary record-plan support role**:

```text
rec_R(b,j) : SemanticSupport
```

It preserves the exact structural-record plan reference, `GateEvaluationRef`,
`BoundaryTxnPlanId`, declared record schema/source role, and the transaction's
one Atomic group. Its locus footprint is the Gate pair `{lambda^-,lambda^+}` as
a transaction-association footprint. That footprint does **not** assert that the
record exists, is available at either side, is portable, or is visible to any
recipient; those are later production/delivery/visibility questions. The role is
therefore nonordinary.

A Gate-delivery support role `sup_R(d)` is also a `SemanticSupport` node, but is
the current explicit boundary-spanning exception owned by [Boundary Transaction Realization](boundary-transaction-realization.md). It carries exactly one `GateDeliverySupport` item and is not an
ordinary local support node.

Support nodes do not gain authority from being represented.

## 6. Structural node

A `Structural` node represents ratified organization required for:

```text
Sequence control
Parallel grouping
selected Choice correspondence
entry or exit frontier packaging
commit-group containment
```

Structural nodes are non-committing unless a separate semantic rule says
otherwise.

## 7. Locus footprint

Each node has a finite locus footprint:

```text
loc_R(n) ⊆ Λ
```

Ordinary Action, local carrier, local support, and side-local Gate evaluation
support nodes have singleton footprints. In particular:

```text
loc_R(eval_R^-(b)) = {lambda^-}
loc_R(eval_R^+(b)) = {lambda^+}.
```

A BoundaryCommit node has exactly the presenting and receiving loci declared by
its Gate schema.

For one structural-record plan `j` retained by Boundary Transaction `b`:

```text
loc_R(rec_R(b,j)) = {lambda^-, lambda^+}.
```

This footprint records transaction association only; it is not an observer-view
or availability footprint.

For one closed Gate delivery plan `d`, the boundary-spanning support role has the
exact two-side footprint fixed by that plan:

```text
loc_R(sup_R(d)) = {source_locus(d), receiving_locus(d)}.
```

Current Core admits no other multi-locus `SemanticSupport` form merely by
representation convention. A structural node has either a derived finite
footprint or no semantic locus.

## 8. Node identity

`NodeId` is representation identity only. It is distinct from every semantic
origin and carrier identity.

No NodeId grants authority, ownership, observability, or provenance.

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Locus](locus.md) · [Realization Commit Groups](realization-commit-groups.md) · [Realization Footprint](realization-footprint.md)

**Used as a prerequisite by**

[FlowGraph](flowgraph.md) · [FlowGraph Edge Semantics](flowgraph-edge-semantics.md) · [Structural Observation](structural-observation.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
