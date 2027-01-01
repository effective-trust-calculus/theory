[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)


# FlowGraph Well-Formedness

A FlowGraph is **well formed** when every condition below holds.

## F-WF1 — Finite typed identities

`N` and `E` are finite. NodeIds and EdgeIds are unique and correctly typed.

## F-WF2 — Endpoint totality

Every edge has exactly one tail and one head in `N`.

## F-WF3 — Kind totality

Every node and edge has one recognized primary kind and every required classifier
is defined.

## F-WF4 — Origin integrity

Every semantic graph element is grounded in one admitted origin or in an
explicitly derived structural representation of named origins.

A Gate delivery support role and its factor edge have the same
`BoundaryTxnPlanId` origin as their containing transaction.

## F-WF5 — Source-position integrity

Action, Gate, Choice, Sequence, and Parallel representations preserve exact
Pattern structural identities.

Every Gate delivery support role preserves the source position of its Gate.

## F-WF6 — Locus integrity

Ordinary Action and local carrier nodes have singleton locus footprints matching
their admitted origins.

BoundaryCommit nodes have exactly the declared presenting and receiving loci.

Each Gate evaluation support role `eval_R^sigma(b)` has the singleton footprint
`{lambda^sigma}` of its Gate side, matching the retained side-local authority
match/footprint of the accepted `GateEvalContract`. It is an ordinary
singleton-locus node and belongs to `N_ord`.

Each structural-record support role `rec_R(b,j)` has the transaction-association
footprint `{lambda^-,lambda^+}`. It is boundary-associated and nonordinary. This
footprint does not assert record production, availability, portability, or
observer access.

A Gate delivery support role has exactly the ordered source and receiving loci
retained by its closed plan as an unordered footprint. Those loci are distinct
and together equal the Gate's declared presenting/receiving pair. Such a role is
boundary-spanning and is not in `N_ord`.

## F-WF7 — Commit-group integrity

Every execution-relevant node has one valid CommitGroupId.

When a fixed current-Core `RFrame` selects the **reference-node
discipline**, classify each required admitted role host by [Realization Commit Groups](realization-commit-groups.md) §2.1. Its `commit_N` assignment is its
owner's `Independent` or enclosing `Atomic` group, independent of the provenance
of any cited carrier. Representation-only interiors under that fixed frame may remain
`NonCommitting`. No node assignment is inferred from a foreign source artifact
identity; no new group is formed by sharing a citation. This canonical check
is narrower than a still-open all-profile execution-duty classifier.

Every Boundary Transaction footprint is one complete atomic group. Every Gate
delivery support role and factor edge belongs to that same group.

## F-WF8 — Occurrence closure

Every represented ActionOccurrence has a complete required `RFoot(τ)`. For the general trigger, including partial representations, see [Realization Footprint](realization-footprint.md) §5.

## F-WF8a — Ordinary local-delivery support closure

For every admitted local delivery subdeclaration `(tau,pi,delta)` represented by
one ordinary Action occurrence, there is exactly one same-occurrence
local-delivery-support role and exactly one edge of kind:

```text
LocalDeliverySupportPlan
```

from the projection-plan role for `pi` to that support role.

The role and edge are keyed by the same structural source `(tau,pi,delta)`,
belong to the occurrence's one executable group, and carry the same exact
local-delivery-support item fixed by the subdeclaration. The group is
`Independent` when the occurrence is unenclosed and the enclosing transaction's
`Atomic` group after containment absorption.

No unmatched support role or duplicate `LocalDeliverySupportPlan` factor is
well formed for that subdeclaration.

## F-WF8b — Exact ordinary assignment/use incidence closure

For each represented admitted ordinary Action Occurrence `τ`, the semantic
incidence exposure in [Realization Footprint](realization-footprint.md) §2.2 is **exactly**:

```text
{ (τ,CapabilityAvailability,q) | q ∈ Req_a }
⊎
{ (τ,AuthorityUse,v) | v ∈ Use_a }.
```

Every ordinary `CapabilityAvailability` or `AuthorityUse` edge with origin `τ`
carries exactly one key under `key_τ`, of its own kind, and for every key `k`
the keyed edge set `E_k` satisfies INC-PATH: exactly one simple directed
`F_dep` path from `tail(k)` to `head(k)`, distinct endpoint nodes, and
representation-only interior nodes licensed by the selected profile and
incident to no edge outside `E_k`, including another keyed incidence or a
dependency of another kind. For each `q`, `tail(k)` is the selected
occurrence-local capability interface for `μ_τ(q)` and `head(k)` is `act_R(τ)`.
For each `v`, `tail(k)` is the interface of `μ_τ(q(v))` and `head(k)` is the
exact occurrence-local destination derived from `UseTarget_a(v)`. Every keyed
edge has the Action source `τ` under `origin_E`, belongs to `RFoot(τ)` and to
the correct `Internal`, same-locus and same-group dependency structure. No
zero-length path or directed self-edge can discharge an incidence (F-WF11).
The capability-interface node of `q` is the tail of no key whose slot is not
`q` and the head of no key (capability-node exclusivity). Finally,
no node of a keyed path is shared with another occurrence's footprint.

One edge never represents two keys ([FlowGraph Edge Semantics](flowgraph-edge-semantics.md) §1);
unlabelled reachability proves no incidence. Neither the `Assign` listed item
by itself nor optional `Carries_F` constitutes incidence exposure. These checks
preserve existing F-WF4, F-WF10–11a, F-WF13–16 and F-WF21 obligations. They
neither impose universal one-node-per-role representation nor prescribe
Gate-side authority emission, `OriginIndex_τ`, or the evidence,
failure-support and auxiliary-plan kinds of F-WF8c.

## F-WF8c — Exact ordinary evidence, failure-support and auxiliary incidence closure

For each represented admitted ordinary Action Occurrence `τ`, the keys of
[Realization Footprint](realization-footprint.md) §2.3 on `E_P3(τ)` are exactly:

```text
{ (τ,EvidenceAvailability,u) | u ∈ Evid_a }
⊎ { (τ,FailureSupportPlan,c) | c ∈ Fail_a }
⊎ { (τ,AuxiliaryPlan,z) | z ∈ Aux_a }.
```

Every `EvidenceAvailability`, `FailureSupportPlan` or `AuxiliaryPlan` edge
carries exactly one key of its own kind, and every key's edge set satisfies
INC-PATH: one simple directed `F_dep` path from `ev_R(τ,u)` to `act_R(τ)`, from
`act_R(τ)` to `fail_R(τ,c)`, or from `act_R(τ)` to `aux_R(τ,z)`, with distinct
endpoint nodes and key-private representation-only interior nodes. Every keyed
edge has the Action source `τ` under `origin_E`, belongs to `RFoot(τ)`, is an
`Internal`, same-locus dependency and respects the occurrence's commit group.
Each node hosting an evidence-use, failure-support or auxiliary-plan role hosts
only roles of that family from `τ`, meets no dependency edge other than keyed
edges of that family, and is no frontier node (support-node exclusivity). In particular no evidence-use role node is shared with another
occurrence, and neither a failure-support nor an auxiliary-plan role shares the
node of `act_R(τ)`.

Optional carriage on these edges is no incidence exposure. These checks
preserve F-WF4, F-WF10–11a, F-WF13–16 and F-WF21, and prescribe nothing for
Gate-side evidence or for the committed auxiliary event.

## F-WF8d — Canonical ordinary plan-role node integrity

For ordinary realizations under a fixed `RFrame` selecting the
**reference-node discipline**, every admitted
`AuthMutPlanRef(τ,m)`, `ProjPlanRef(τ,π)`, and `(τ,π,δ)` has one exact
declaration-indexed `SemanticSupport` role on its own distinct plan node,
private from all other declaration-indexed plan roles, carrier interfaces,
Action-plan, evidence, failure-support and auxiliary-plan nodes, and other occurrences (reference-profile plan-role classification,
FlowGraph Node Families §5; declaration-node exclusivity, Action Occurrence
Realization §7). This constrains the
**selected reference representation**, not arbitrary canonical realizations
relative to other lawful fixed frames. F-WF8d is not an unconditional
all-profile test.

The `ProjectionSourcePlan` under this discipline is the same direct PSP-SINGLE edge
required by F-WF8f: an input source uses the occurrence's input interface;
for a non-input admitted source reference it represents `ref_R(τ,π)` as an
occurrence-owned private `CarrierInterface` source-reference role which retains
the exact cited identity, not the referenced artifact's representation node
(private source reference). The canonical
source-reference host is private to the projection declaration even when the
admitted referenced artifact identity is shared. Both endpoints
remain within `RFoot(τ)` and in the occurrence's one executable group.
No second carrying source route, produced artifact node or output-effect
publication is inferred by this role typing. Gate-side `ContainedProjection`
correspondence resolves to the projection-plan role without a new edge.

The family/role discipline remains subject to F-WF4/7/10/11/15/19.

## F-WF8e — Exact ordinary capability-provenance and mutation-plan closure

For every represented admitted ordinary Action occurrence `τ`,
`CapabilityProvenancePlan` dependencies sourced by `τ` are **exactly** the
CPP-SINGLE family of Realization Footprint §2.4. Each declaration pair
`(j,q) ∈ Prov_m` has one direct, distinct, key-bearing `Dep`/`Internal`
source-capability-interface-to-mutation-plan edge with origin `τ` and in its
executable group. Every such edge carries precisely its own
`(τ,CapabilityProvenancePlan,m,j,q)` key under `key_τ`; there is no
unmatched, repeated, self-loop, alternate-route or refined CPP edge. The
source is the selected `cap_R(τ,q)` role, not a new `AuthorityUse` site;
no committed capability or provenance fact is inferred at Layer R.

Separately, for every `m ∈ AuthMut_a` the ordinary `CapabilityMutationPlan` incidence has **exactly one direct edge** from the host of `act_R(τ)` to the distinct host of `mut_R(τ,m)`, bearing the sole key `(τ,CapabilityMutationPlan,m)` under `key_τ`. It is `Dep`, `Internal`, same-locus, origin `τ`, contained in `RFoot(τ)` and its exact executable group. There is no unmatched or duplicate CMP edge, self-loop, alternative route or representation-path refinement. This **CMP-SINGLE** requirement makes the `act_R → mut_R` H-WIT_7 witness unconditional for lawful ordinary realizations, without determining endpoint item exposure.

These are explicit **all-frame** conformance restrictions. F-WF8b/c continue
to own their five prior ordinary kinds, F-WF8a continues to own local delivery,
and F-WF8d is still a node-host rule for the reference-node discipline only. F-WF10/11/15,
carriage restrictions, resource-edge questions and Gate-side semantics remain
applicable independently.


## F-WF8f — Exact ordinary projection-source closure

For each admitted ordinary Action occurrence `τ` and each `π ∈ Proj_a`,
`RFoot(τ)` contains precisely one `ProjectionSourcePlan` edge with the key
`(τ,ProjectionSourcePlan,π)` under the `key_τ` relation of [Realization Footprint](realization-footprint.md) §2.5. No PSP edge with Action origin `τ` is unmatched; no key
is missing, duplicated, split over a path, or rematched to a different source.
Every such edge directly connects the host of the unique occurrence-owned
semantic source role `srcRole_R(τ,π)` to the **distinct** host of the exact
projection-plan role. Both hosts are ordinary, same-locus at `loc(τ)`, part
of `RFoot(τ)` and in the occurrence's executable group (the enclosing Atomic
group on absorption). The edge is `Dep`, `Internal` and source-grounded in
`ProjPlan(τ,π)`, not in the identity of the referenced source artifact.

For a bound input the source role is that occurrence's typed input interface;
for an admitted non-input source it is the exact declaration-owned `ref_R`
reference role. This role must have a graph host in every frame, but **only**
the reference-node discipline requires the separate private
`srcproj_R(τ,π)` `CarrierInterface` host. Other frames may co-locate lawful
roles while retaining their separate typed identities and EdgeIds; this
all-frame obligation does not impose a general role-to-node bijection.
The cited external source's node is not recruited into `RFoot(τ)` or the
executable group by this law. No global source taxonomy, source availability,
carriage license, execution read, or non-input source-item exposure is inferred.
F-WF8d remains the host rule of the reference-node discipline, and F-WF8a/b/c/e
are unaffected. This is a deliberate all-frame restriction: in every
frame, each projection-source key requires one direct edge between the specified
distinct hosts. Carrier-detail refinement may not replace that edge with a path
or change its specified source.

## F-WF9 — Boundary closure

Every represented BoundaryTxnPlan has a complete required `RFoot(b)`.

For every `d ∈ GateDeliveryPlanSet_b` there is exactly one Gate delivery support
role and exactly one `GateDeliveryFactorPlan` edge. No support role or factor may
exist without its closed plan, and no plan may have multiple support roles or
factors.

For every retained `j ∈ StructuralRecordPlan_b` there is exactly one
`rec_R(b,j)` support role and exactly one `AttestationDependency` edge from
`bnd_R(b)`. The role and edge preserve the same exact record-plan item. No
unmatched or duplicate record-plan role/factor is well formed.

**Relocate resource slot closure (all-frame semantic incidence).** Each
retained ordinary Relocate receiving carrier has exactly one Gate-owned
receiving role and the exact `BoundaryOutput(receive,s)` source key. If and
only if the admitted Gate body retains one same-Gate destination-role-authorized
receiving-side `TransactionInputRef(g,s)` resource consumer `(τ,x)`, every
well-formed realization must also represent the distinct **source-keyed**
`BoundaryOutput(entry,s,τ,x)` dependency from the transaction boundary to
that Action-owned input role. The owner/source key is unique, and neither
omission, duplicate semantic incidence, ungrounded target nor an unattached
annotation is well formed. `RFrame_ref` chooses exactly one **direct**
`BoundaryOutput` per key; other frames can vary encoding only when their
key-private refinement is independently licensed and preserves the exact
endpoint dependency, source, carriage and Atomic group. The extra incidence
neither replaces a preparation-bound presenting interface nor duplicates a
Gate delivery factor. The receiving and Action input roles remain distinct.

## F-WF10 — Dependency grounding

For every edge `e ∈ E_dep`, the existing edge-origin map `origin_E(e)` determines
exactly one dependency-source class:

```text
Pattern-constructor attachment
one admitted Action Occurrence contract
one admitted Boundary Transaction plan
```

The corresponding admitted Pattern position, `ActionOccurrenceId`, or
`BoundaryTxnPlanId` is the edge's dependency-source witness. No additional
untyped witness object is introduced.

The edge's endpoints, orientation, carriage, classifiers, and commit-group
relation satisfy that source's rules.

`GateDeliveryFactorPlan` is grounded by one exact `d ∈ GateDeliveryPlanSet_b` in
the Boundary Transaction Envelope. Its exact source is retained in that plan and the
typed support carrier; source correspondence does not license another edge.

Carrier, effect, and support are roles or carried content within a source. They
are not sources and do not license an edge on their own.

A `PlannedResourceSupply` edge is grounded by the consumer Action Occurrence
contract whose prospective binding it realizes. It is the one Action-source
edge whose endpoints lie in two occurrence footprints: its tail is the
producer's resource-output role and its head is the consumer's resource-input
role ([Canonical Realization](canonical-realization.md) §9.1). Its commit-group relation is the one
fixed by [FlowGraph Edge Semantics](flowgraph-edge-semantics.md) §3.3. Like every other edge, it may not
introduce an order between distinct commit groups that the Sequence
attachments do not already impose ([Planned Supply Order Redundancy](planned-supply-order-redundancy.md)).

A representation admitted under [Layer R Realization Contract](layer-r-realization-contract.md) §7 may refine
one licensed source into several representation edges. It may not introduce a
semantic prerequisite absent from the licensed source, and in particular may not
introduce an order between distinct commit groups absent from it.

The `BoundaryOutput(entry,s,τ,x)` source is exactly one retained Boundary
Transaction plan, source slot, and its authorized transaction-root-attributed
**ordinary** `ResourceClaims` input binding. It has BoundaryTxnPlan origin,
despite its contained Action-owned head; it is not an invented fourth
dependency-source family or an unlicensed Action edge.

## F-WF11 — Dependency acyclicity

`F_dep` is acyclic.

A realization whose admitted constraints induce a dependency cycle is invalid for
Layer E.

## F-WF11a — Commit-group quotient acyclicity

Let `Q_exec` be the family of `Independent` and `Atomic` CommitGroupIds. For
distinct executable groups, define the immediate quotient dependency:

```text
q →_cg r
```

when some dependency edge runs from a node in `q` to a node in `r`.

Define the quotient order by strict transitive closure:

```text
q <_cg r   iff   q →_cg+ r
```

The immediate quotient graph `(Q_exec, →_cg)` must be acyclic; equivalently,
`<_cg` must be irreflexive and therefore a finite strict partial order. The
commit-group quotient is `F_cg = (Q_exec, <_cg)`.

Node-level dependency acyclicity alone is insufficient. A path may leave one
atomic group and later re-enter another node of the same group without forming a
node-level cycle. Such a realization has no valid all-or-nothing execution order
and is rejected.

A `GateDeliveryFactorPlan` is same-group and therefore adds no immediate quotient
edge.

## F-WF11b — Atomic-group external closure

An atomic group may have incoming and outgoing quotient dependencies, but no
external group may be required to commit between two semantically inseparable
parts of the atomic group.

Every internal prerequisite needed for atomic validation or commitment remains
inside the group or is satisfied before the group becomes ready.

Every Gate delivery source role, support role, factor edge, record role,
contained Action role, and distinguished boundary node needed by one transaction
remains inside its Atomic group.

## F-WF12 — Planned/committed distinction

Planned resource, authority, projection, and crossing relations are not labelled
as already committed semantic facts.

The carriage label of a `PlannedResourceSupply` edge names the consumer's
future input view. It does not assert that the producer's output content exists
at Layer R.

A `GateDeliveryFactorPlan` is not a DeliveryCommitment and establishes no
effective delivery or destination availability.

## F-WF13 — Information/dependency discipline

```text
E_info ⊆ E_dep
```

Every `Carries` label is typed, finite, and supported by the edge kind and
admitted origin.

**Frame-relative formation.** For one completed realized
`F : FlowGraph[P_R]`, every actually used `Carries_F(e,γ)` is typed by the
same fixed `P_R` and retains exact `view_(P_R)(γ)`. Its exact edge-kind upper
bound and its own admitted declaration/transfer/Gate license are each checked.
The graph does not become well formed by selecting a different profile for
one malformed edge. No carriage is inferred merely because an edge is a
semantic dependency, including CPP-SINGLE, CMP-SINGLE or PSP-SINGLE.
Empty permitted carriage remains empty. The `P_R` typing index is fixed by
its realization frame and cannot be deduced from `E_info` when that set is
empty.

**F-WF13 formation discipline.** For a pipeline-derived realized graph, F-WF13 is judged under the immutable `P_R` of the validated admission-frame selection and checks every emitted `(e,γ)` against its *actual* view and source-owned license. The validation is over a completed candidate graph, never a presupposed pre-realization property. It does not certify full downstream Base, presentation, delivery or Gate crossing. A failed item/kind/contract check rejects the output. Empty carriage requires no item proof but does not infer or erase the retained `RTypingCert` instance. The kind-to-source ownership matrix is [FlowGraph Edge Semantics](flowgraph-edge-semantics.md) §3.5.

## F-WF14 — Carrier exactness

An edge carries only the exact declared carrier view. Identity, content,
ancestry, provenance, authority, and classified projection views are not
silently conflated.

An ordinary local delivery support role carries exactly one support item fixed by
its admitted local delivery subdeclaration. Its unique `LocalDeliverySupportPlan`
edge carries exactly that same item.

A Gate delivery support role carries exactly one `GateDeliverySupport` item. Its
factor edge carries exactly the same item, including transaction, evaluation,
declaration, slot, closed source, ordered loci, support role, and all four
Gate typing reference fields.

When both receiving and body-entry `BoundaryOutput` edges arise from the same
Relocate resource slot, they preserve the same exact source-slot item and
reference fields wherever G1 prescribes an item. The ordinary Action
`ResourceAvailability` edge preserves its own independent admitted `ResView`.
No assertion of identical views between different edge kinds follows.

## F-WF15 — Internal locality

Every edge classified `Internal` has ordinary singleton-locus endpoints at the
same locus. Therefore every current-Core Internal edge belongs to `E_int`.

For Gate-side authority support, each selected capability interface connects only
to the same-side Gate evaluation support role. The two evaluation support roles
are distinct singleton-locus nodes; neither is boundary-spanning.

`GateDeliveryFactorPlan` and `AttestationDependency` are Boundary and never
Internal. Their `sup_R(d)` / `rec_R(b,j)` support endpoints are nonordinary and
boundary-associated. No Internal edge may terminate at either role.

## F-WF16 — Control/boundary closure and factorization

Every boundary-classified dependency belongs to one admitted Boundary Transaction
and satisfies that transaction's `BoundaryCommit` factorization rule. Every
ordinary Action-origin carrying relation remains local under F-WF15 and
[Action Occurrence Realization](action-occurrence-realization.md).

For each Boundary Transaction `b`:

```text
Gate evaluation support closure:
  eval_R^-(b) and eval_R^+(b) are side-local;
  their incoming CapabilityAvailability / AuthorityUse edges are same-side Internal edges;
  each has exactly one transaction-owned outgoing dependency introduced by canonical
    boundary realization, a non-carrying BoundaryInput into bnd_R(b).

Gate delivery support closure:
  each sup_R(d) is boundary-spanning;
  its unique transaction-owned incoming dependency is the exact
    GateDeliveryFactorPlan from bnd_R(b);
  canonical boundary realization gives sup_R(d) no outgoing dependency edge.

Structural-record support closure:
  each rec_R(b,j) is boundary-associated and nonordinary;
  its unique transaction-owned incoming dependency is the exact
    AttestationDependency from bnd_R(b);
  canonical boundary realization gives rec_R(b,j) no outgoing dependency edge;
  its two-locus footprint is transaction association, not availability.

Carrying-tail closure (every well-formed FlowGraph):
  by F-WF10 and the orientation table of FlowGraph Edge Semantics §3.2, no
  carrying dependency edge has eval_R^sigma(b), sup_R(d), or a Boundary
  Transaction record-plan role as its tail.
```

A Pattern-constructor `ControlDependency` may connect ordinary control frontiers
in distinct realized domains. A grounded `CommitDependency`, when present, may
likewise represent an already-existing cross-group prerequisite. Both kinds are
non-carrying. They may express only their represented readiness, causal-order,
and failure-ancestry consequences; they may not carry a resource, capability,
evidence item, projection, or Semantic View, establish boundary support, create
`DC`, or substitute for `BoundaryInput`, `BoundaryOutput`, `BoundaryPayload`, or
`GateDeliveryFactorPlan`.

No direct ordinary **carrier or boundary** bypass edge is valid. A Gate delivery
factor is a compressed transaction-local support factor, not an ordinary carrier
bypass and not a second crossing.

A relocated source slot's Gate receiving interface and its one conditional
body-input interface are separately required **source-keyed** BoundaryOutput
incidences from the same distinguished `bnd_R(b)` within the Atomic group.
`RFrame_ref` realizes them as two direct edges with distinct heads. Other
frames must preserve both semantic prerequisites and may refine only as
specifically authorized by realization-incidence rules. No `recv_R→in_R`
carrier bypass is permitted; Gate evaluation, record and delivery-support
incidence rules remain unchanged.

## F-WF17 — Resource integrity

Planned version edges respect exact next revision. Planned derivation edges agree
with the admitted `D^plan_τ` relation and producer identity.

## F-WF18 — Capability integrity

Capability-use and provenance plans preserve token identity, requirement-slot
assignment, source authority, scope, and linear disposition.

Representation grants no authority.

## F-WF19 — Projection and delivery-source integrity

A planned classified projection preserves its declared source, projection
function or schema, classification, producer locus, and recipient scope.

A bound-artifact Gate delivery support item names the exact `TransferSlotId` and
exact retained non-ownable carrier reference of the corresponding Deliver slot.

A projection-sourced Gate delivery support item names the exact producing
`ActionOccurrenceId` and schema-local `ProjectionDeclarationId`; that pair
resolves to one projection-plan role in the contained body (a `SemanticSupport`
node under the reference-node discipline), and the role's locus matches the
closed source locus.

A record- or attestation-sourced item names exactly one retained member reference `RecordPlanRef(b,j)` (or the exact attestation subfamily reference), never only a record kind. Every Gate delivery support item also satisfies the [Boundary Transaction Realization](boundary-transaction-realization.md) §7.1 four-field fidelity check; same-kind record substitution or any corrupted field is rejected.

## F-WF20 — Structural and journal non-escalation

Structural or journal relations do not become dependencies or information
channels without separately admitted semantic justification.

## F-WF21 — Formal completeness

Every semantic dependency and typed carriage relation that Layer E or current
privacy theory may use is explicitly represented.

For Gate delivery, the complete Layer R representation is the closed plan,
boundary-spanning support role, exact support carrier, and one factor edge. No
unrepresented source edge is presumed.

**Gate delivery versus generic source presentation.** The one closed Deliver
plan, support role, exact support carrier and `GateDeliveryFactorPlan` comprise
the complete *delivery-specific support factor*. A preparation-bound exact
`BoundArtifact` source additionally has its ordinary *generic presenting*
interface and `BoundaryInput` under Boundary Transaction Realization §3; it is
not a second Gate-delivery factor. Contained-projection and boundary-record
planned sources have no such preparation-bound presenting interface or new
source-to-support edge.

**Execution-only input scope.** An `ExecIn_a` declaration lacking an admitted
input reference to a current-problem producer is not itself a license for an
additional in-problem dependency edge. Layer E may not treat a free-text source
class as permission to consume an unrepresented current-episode output.
Whether the declared execution-only value is actually fixed, supplyable and
locus-lawful in a valid R→E assembly remains an open
Research question; this sentence does not relax any existing completeness
obligation or assert that all declared source classes are supplyable.

**Gate completeness.** The complete semantic dependency and carriage declaration includes the exact source typing identity, admitted views and steps in the Gate support carrier as F-resident reference fields; downstream use of that support core assumes no unrepresented external source-view resolver.

## F-WF22 — No implementation leakage

Scheduler events, worker assignments, retries, caches, timestamps, and logs are
absent unless deliberately internalized as admitted semantic structure.

Gate delivery support creates no trace event or implementation receipt.

---

**Declared prerequisites**

[Action Occurrence Realization](action-occurrence-realization.md) · [Boundary Transaction Realization](boundary-transaction-realization.md) · [Canonical Realization](canonical-realization.md) · [FlowGraph](flowgraph.md) · [Realization Footprint](realization-footprint.md)

**Used as a prerequisite by**

[Commit Contract Event Schema](commit-contract-event-schema.md) · [Commit Group Quotient](commit-group-quotient.md) · [Dynamic Visibility by Typed Reachability](dynamic-visibility-by-typed-reachability.md) · [Gate-Cut Separation](gate-cut-separation.md) · [Gate-Mediated Path Factorization](gate-mediated-path-factorization.md) · [Internal Semantic Projection](internal-semantic-projection.md) · [Layer E Carriage-Support Handoff](layer-e-carriage-support-handoff.md) · [Ordinary Footprint Domain Connectivity](ordinary-footprint-domain-connectivity.md) · [Pipeline Independence Completeness](pipeline-independence-completeness.md) · [Planned Supply Order Redundancy](planned-supply-order-redundancy.md) · [Realization Soundness](realization-soundness.md) · [Realized Execution Problem](realized-execution-problem.md) · [Reference Realization Existence](reference-realization-existence.md) · [Typed FlowGraph Isomorphism](typed-flowgraph-isomorphism.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
