[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Action Occurrence Realization

## 1. Input

Let `OccContract(τ)` be one admitted ordinary Action Occurrence contract.

The canonical Layer R operation:

```text
RealizeAction(τ)
```

produces `RFoot(τ)`.

## 2. Distinguished origin node

Create one:

```text
act_R(τ) : ActionPlan
```

with:

```text
origin = τ
source = src(τ)
loc_R = {loc(τ)}
```

The node belongs to the occurrence's commit group.

## 3. Input interfaces

For each bound input occurrence, represent one typed input carrier role and a
`ResourceAvailability` dependency into `act_R(τ)`.

The carried view is exactly the ActionSpec input view, `ResView_{P_R}(T)` for the
slot's required resource type `T` ([ActionSpec Semantic Contract](actionspec-semantic-contract.md) §4). The item
is mandatory, and admission check V3 makes it
typable. It need not expose private content to graph inspection.

Write `in_R(τ,x)` for the occurrence's existing typed input-interface role of bound
input slot `x`. This names a semantic role and does not commit the resource.

For a prospective binding ([ActionSpec Semantic Contract](actionspec-semantic-contract.md) §5.1), the input
role names the planned occurrence `ρ` and the `ResourceAvailability` edge is a
planned requirement. `ρ` becomes current only at Layer E. The role is also the
head of the prospective supply edge ([Canonical Realization](canonical-realization.md) §9.1).

Borrow, Advance, and Retire remain annotations on the occurrence plan. They do
not commit during realization.

## 4. Capability interfaces and ordinary authority-incidence constructors

For each admitted requirement slot `q ∈ Req_a`, expose one occurrence-local
selected capability-interface role `cap_R(τ,q)` representing exactly the token
`μ_τ(q)` and its reservation (the `Assign(τ,q)` item). In the canonical
representation this is a typed `CarrierInterface` role in `RFoot(τ)`.
Distinct requirement slots remain separate semantic roles and selected tokens;
they never share a capability-interface node, and no capability interface
shares a node with `act_R(τ)` or a use-destination role ([Realization Footprint](realization-footprint.md)
§2.2, capability-node exclusivity).

The source-keyed `CapabilityAvailability` constructor requires one **semantic
incidence** for each `q`, with key `(τ,CapabilityAvailability,q)`:

```text
  cap_R(τ,q)  --CapabilityAvailability[τ,q]-->  act_R(τ).
```

This represents the admitted **assignment availability**. It does not itself
perform a capability use. The source is `Assign(τ,q)` from the admitted Action
Occurrence, not a new external authority or a representation edge invented by
Layer R.

For each `v ∈ Use_a`, let `q(v)` be its unique requirement slot under the
independent `Req_a` partition; interpret its destination using the explicit
ActionSpec destination partition:

```text
  UseDest_R(τ,v) =
    input interface role for x        if UseTarget_a(v) = Input(x);
    output interface role for y       if UseTarget_a(v) = Output(y);
    projection-plan role for pi (§7)  if UseTarget_a(v) = Projection(pi);
    act_R(τ)                          if UseTarget_a(v) = Action.
```

Each role is occurrence-specific, is realized in `RFoot(τ)`, and has a typed
endpoint-port interpretation under the realization profile of the fixed `RFrame`.
The canonical reference realization uses the represented input/output interfaces,
the one projection-plan role of §7 for `ProjPlan(τ,pi)`, and the Action-plan node;
this does **not** fix a universal node family or co-location rule for other
profiles.

The `AuthorityUse` constructor requires one separate semantic incidence for
each `v`, keyed `(τ,AuthorityUse,v)`:

```text
  cap_R(τ,q(v))  --AuthorityUse[τ,v]-->  UseDest_R(τ,v).
```

This represents the distinct admitted **use site**. `CapabilityAvailability`
and `AuthorityUse` remain two incidences when their endpoint pair is identical,
as for an Action-wide site. Several uses may have one `q(v)` and therefore the
same selected capability interface; they do not create multiple selected
requirement slots, token reservations or capability spending events.

The canonical constructor emits one direct typed `F_dep` edge for each key,
from a capability-interface node distinct from its head. A lawful
representation may refine that edge into the one keyed path of
[Realization Footprint](realization-footprint.md) §2.2 (INC-PATH). Every refinement interior node
is private to its own incidence key; two keys may share licensed terminal roles,
but may not splice their paths through a shared interior. This is **one semantic incidence per
admitted source key**, not one `NodeId` per obligation; one edge never carries
two keys ([FlowGraph Edge Semantics](flowgraph-edge-semantics.md) §1). No key may be omitted, doubled as a
semantic obligation, assigned a different target by Layer R, or inferred
merely from incidental graph reachability. The realization profile of the fixed `RFrame` must validate
all `F_dep` acyclicity, intra-group, same-locus and edge-origin rules; this
section grants no blanket node-sharing license, and no node of a keyed path is
shared with another occurrence's footprint.

Both kinds remain mandatory dependencies when their `Carry_F` family is empty.
`CapabilityAvailability` permits at most the exact capability identity or
authority item licensed by [FlowGraph Edge Semantics](flowgraph-edge-semantics.md) §3.5; `AuthorityUse`
permits at most the exact authority-use item licensed there. Either may carry
**nothing**. A nonempty `Carries_F(e,γ)` requires a distinct applicable declared
carriage contract for that *exact item and route*. A requirement match, an
ActionSpec use-site declaration, and the §3.5 kind permission are not by
themselves such a carriage license. No admission authority or observer
availability is created by a carriage annotation.

The successful disposition and the exact failure-class-indexed
`FailAuthRule_τ` obligation of every reservation remain attached to the commit
group. Layer R may transport that obligation but may not choose, weaken, or
replace a `Spend` / `Release` entry.

Every declared failure class `c ∈ Fail_a` remains identifiable in the realized
occurrence together with its entries `FailAuthRule_τ(c,·)`. This holds also when
`Req_a` is empty and the class therefore has no rule entries.

For each `c ∈ Fail_a`, realization contains one occurrence-local
**failure-support role** `fail_R(τ,c)` retaining the exact declaration and class
`c` and the entries `FailAuthRule_τ(c,·)`, including the empty map when `Req_a`
is empty. The failure-support constructor requires one semantic incidence keyed
`(τ,FailureSupportPlan,c)`:

```text
  act_R(τ)  --FailureSupportPlan[τ,c]-->  fail_R(τ,c).
```

`Fail_a = ∅` gives no such incidence. The incidence plans support for a
possible `DeclaredFailure(c)` publication. Layer R does not select the failure
class, commit, release or spend a reservation, or produce the failure payload.
The canonical constructor emits one direct edge; a refinement is the one keyed
path of [Realization Footprint](realization-footprint.md) §2.3. The role's node hosts only
failure-support roles of `τ`, and no dependency edge other than failure-support
edges meets it (support-node exclusivity).

Reservation representation is not `DA`.

## 4a. Evidence-use bindings

Expose every binding `EvidUse_τ(u)` of the evidence-use map `U_τ`
([Action Occurrence](action-occurrence.md) §9) as one item keyed by `Evidence(τ,u)`
([Realization Footprint](realization-footprint.md) §2.1). The exposure preserves
the slot `u`, artifact identity, artifact origin, source or import reference, and
snapshot identity.

An evidence-use binding is an admission record retained for provenance. It is
not a capability, a carrier movement, a Base fact, an Observation Artifact, or a
DeliveryCommitment, and realization publishes nothing for it.

The item may be exposed through an evidence-use role, an annotation, or an
indexed relation recognized by the realization profile
([Realization Footprint](realization-footprint.md) §2). Independently of that exposure, realization
contains one occurrence-local **evidence-use role** `ev_R(τ,u)` per slot. It
belongs to this occurrence's citation, not to the cited artifact: two
occurrences citing one artifact have two evidence-use roles on distinct nodes
([Realization Footprint](realization-footprint.md) §2.3). Several evidence-use roles of `τ` may share one node
(support-node exclusivity).

The evidence constructor requires one semantic incidence keyed
`(τ,EvidenceAvailability,u)`:

```text
  ev_R(τ,u)  --EvidenceAvailability[τ,u]-->  act_R(τ).
```

The canonical constructor emits one direct edge; a refinement is the one keyed
path of [Realization Footprint](realization-footprint.md) §2.3. The incidence is mandatory and may have
empty carriage. If a carriage contract separately and exactly licenses an item,
the item is the admitted binding (slot, artifact identity, origin, source or
import reference, snapshot), never the artifact payload; payload movement needs
its own authorized route, and a carried binding implies no availability. The
incidence does not alter Layer K `EvidenceSupport` and does not govern Gate
evaluation evidence.

## 5. Planned output interfaces

For each planned output, represent one receiving carrier role and at least one
`PlannedResourceOutput` dependency from `act_R(τ)` into that role. This is the
only dependency kind whose orientation runs from the Action-plan role to a
resource-output role ([FlowGraph Edge Semantics](flowgraph-edge-semantics.md) §3.2). Several
representation edges may refine that dependency. The role is the edge's head
that [Canonical Realization](canonical-realization.md) §9.1 takes as the tail of a prospective supply
edge.

The role names the planned occurrence but does not add it to the live resource
registry.

## 6. Planned version and derivation

For each planned same-identity advance, represent `ResourceVersionPlan`.

For each planned incidence:

```text
(i, τ, o) ∈ D^plan_τ
```

represent `ResourceDerivationPlan` carrying the exact typed derivation fact or
input view required by the ActionSpec. In current Core the carried item is the
input view of the source input `i`, typed as in §3; a derivation-fact item with
its own view constructor would need a future Core carriage-license design.

These edges are plans. Committed `V` and `D_res` arise only on successful
completion.

## 7. Primary authority, projection, and auxiliary-record plans

For every admitted `AuthMutPlan(tau,m)`, realization contains exactly one
declaration-indexed mutation-plan role preserving:

```text
AuthMutPlanRef(tau,m)
the exact admitted transformation declaration and matched transforming sources
successful source-disposition and output/provenance contract
loc(tau).
```

Under the fixed **reference-node discipline**, the role is a distinct `SemanticSupport` plan-node host keyed by `AuthMutPlanRef(tau,m)` (reference-profile plan-role classification, FlowGraph Node Families §5; declaration-node exclusivity), not a carrier node for a future capability result. The choice fixes the reference encoding; it does not deny other lawful frames their separately audited representation freedom.
Write `mut_R(tau,m)` for that declaration-indexed mutation-plan realization role. Its existence does not itself publish created authority.

**Mutation-plan incidence (CMP).** Each admitted `m` requires exactly one direct, unrefined `CapabilityMutationPlan` edge, keyed `(tau,CapabilityMutationPlan,m)`, from `act_R(tau)` to `mut_R(tau,m)`. The two hosts must be distinct. The canonical constructor emits that edge, and **CMP-SINGLE** requires precisely that edge in every lawful `RFrame`. No representation-only interior node, path refinement, branch, substitute, duplicate, unmatched edge or shared-key encoding can replace it. The edge is `Dep`, `Internal`, same-locus, occurrence-origin, in the exact executable group, and bears one exact `key_tau` identity under [Realization Footprint](realization-footprint.md) §2.4 and F-WF8e. This expressly withdraws the old licence for several CMP representation edges. It supplies the H-WIT_7 `act_R(tau) -> mut_R(tau,m)` witness directly; it does not create a second declaration, commit group or output authority.

**Planned capability-provenance incidence (CPP).** For each declared pair
`(j,q) ∈ Prov_m` as fixed by ActionSpec §12, the constructor emits exactly
one direct, unrefined `CapabilityProvenancePlan` edge:

```text
cap_R(tau,q) --CapabilityProvenancePlan[tau,m,j,q]--> mut_R(tau,m).
```

Its declaration key is `(tau,CapabilityProvenancePlan,m,j,q)`, its admitted
origin is `tau`, and its group is the occurrence's executable group (the
enclosing Atomic group after containment). Every lawful frame obeys the
all-frame **CPP-SINGLE** exactness rule of Realization Footprint §2.4 and
F-WF8e: no representation path refinement, duplicate or unmatched CPP edge.
The edge is mandatory even with empty carriage. Nonempty carriage requires a
separate exact license; the declared provenance pair is not that license.
The edge represents planned provenance, not another capability use, spent
token, output capability, or already committed relation. Its successful
committed counterpart is the output-source provenance in the DA publication
for `DARoleKey(tau,m,j)`; failure commits none of that successful DA provenance.

This constructor does not affect projection or auxiliary-plan representations,
and does not by itself determine a concrete `CarriageItem_P`.

For every admitted `ProjPlan(tau,pi)`, realization contains exactly one
projection-plan role preserving:

```text
ProjPlanRef(tau,pi)
the exact bound projection source and projection contract
classification and recipient contract
authority-role restriction and local-delivery subdeclarations
loc(tau).
```

Write `proj_R(τ,π)` for that declaration-indexed projection-plan semantic role
in every frame; it does not mandate one `NodeId` per role.

Under the fixed reference-node discipline, the projection-plan role is a
distinct `SemanticSupport` node keyed by `ProjPlanRef(tau,pi)`
(reference-profile plan-role classification, FlowGraph Node Families §5; declaration-node exclusivity), not the produced Observation Artifact.

**All-frame projection source-role and origin law.** Each admitted
`ProjPlan(τ,π)` has exactly one **semantic source role** `srcRole_R(τ,π)`
scoped to that declaration and occurrence. If its admitted source is the bound
input slot `x_π`, the role is `in_R(τ,x_π)`; otherwise it is an
occurrence-owned source-reference role `ref_R(τ,π)` retaining the complete
admitted typed source binding/reference, source-view/schema identity, source
origin witness and applicable source/locus restrictions. The latter role is a
reference to its source, **not** that external source's FlowGraph node, an
extra `In(τ,x)` item, a data read, an artifact copy, or a new resource hook.
Its admitted source family is determined by the projection contract and the
selected lawful source profile; no five-constructor source taxonomy is imposed.
Every frame must represent the role on an ordinary, same-locus graph host
within `RFoot(τ)` and its executable group so that the source-to-plan edge
has a genuine endpoint. The role may share a graph host with other lawful
roles when their independent co-location laws permit; it is not required to
use a private `CarrierInterface` node. Identity and exact declaration
ownership survive any such co-location.

**PSP-SINGLE (every frame).** For each `π ∈ Proj_a`, the canonical constructor,
and every lawful other realization, contain exactly one **direct, unrefined**
`ProjectionSourcePlan` edge from the host of `srcRole_R(τ,π)` to the distinct
host of the exact `ProjPlan(τ,π)` role, keyed
`(τ,ProjectionSourcePlan,π)` under `key_τ` ([Realization Footprint](realization-footprint.md) §2.5;
F-WF8f). This `Dep`/`Internal` edge is Action-origin `τ`, at `loc(τ)`,
in `RFoot(τ)` and its exact executable group, including atomic absorption.
No extra, unmatched, duplicate, zero-length or multi-edge PSP path, interior
refinement, or rematched source is permitted. Separate `π` keys remain
separate edges even when their endpoint hosts coincide in a frame that does not select the reference-node
discipline.
This *withdraws* the former general permission to refine PSP carrier detail;
it does not restrict separately grounded carrier representation owned by
other lawful constructors. It does not claim availability, `ExecIn_a` reads,
nonempty carriage, delivery or committed PO publication.

For a projection whose declared source is a bound input, the exact source role is
the occurrence's typed input interface. For an admitted non-input source
reference, this reference-node realization creates an **occurrence-owned source-reference
interface** `srcproj_R(tau,pi)` in `RFoot(tau)` with carrier/reference semantics:
it retains the exact admitted artifact/source identity and its locus and source
provenance, but is **not** the external artifact node and creates no copy of its
payload. Its reference-profile node is distinct for each `(tau,pi)` even when two
projection declarations cite the same artifact. The `ProjectionSourcePlan` edge
runs from that interface into the
projection-plan node. Two occurrences citing one pre-existing artifact therefore
retain their distinct reference-role nodes while sharing the *semantic reference*
only (**private source reference**). For the fixed reference-node discipline both endpoints are in the one ordinary
occurrence footprint and executable group, including after atomic absorption;
the external referenced artifact is not assigned either group's identity.
The referenced source remains the **exact locally available typed source view**
selected by the admitted projection binding ([Classified Projection Observation](classified-projection-observation.md)
§2), not an invented resource input or second artifact. `srcproj_R` records its
identity, type, source-locus binding and provenance; mere reference hosting
does not prove that the view is available for an execution read, transport the
source payload, or license nonempty carriage. Source/read obligations remain
subject to the admitted projection contract and the still-open `ExecIn_a`
source-class/dataflow audit. This representation adds no independent
`ResourceAvailability`, evidence-use or carrying dependency.

The reference-node discipline instantiates the same PSP-SINGLE edge between
its private source/plan-role hosts. Other frames retain the semantic role and
the single keyed direct edge without inheriting that private host. Carrier
detail remains a separate realization/carriage question, not permission to
refine, branch or duplicate `ProjectionSourcePlan` itself.

For every local delivery subdeclaration `delta` nested in one admitted planned
projection `pi`, realization creates exactly one **local delivery support
realization role** keyed structurally by:

```text
(tau, pi, delta)
```

and exactly one edge of kind:

```text
LocalDeliverySupportPlan
```

from the projection-plan role for `pi` to that local-delivery-support role. The
edge and role carry one exact local-delivery-support item preserving:

```text
the source projection declaration and occurrence origin;
the locally produced artifact/payload/metadata view role named by delta;
the destination-view schema;
the declared profile-authorized transformation;
the recipient policy;
the required support role;
loc(tau).
```

Under the frame's selected profile the item has the one view
`ItemView_{P_R}(LocalDeliverySupport, destschema_a(π,δ), classification of π)`,
typed at admission by check V2 of [ActionSpec Semantic Contract](actionspec-semantic-contract.md) §13. The
fields listed above are the item's reference fields, not its
view. Several subdeclarations may share one support-item view; their items stay
distinct by these fields, which `CarriageChecked` compares with the retained
declaration ([Typed Semantic Carriage](typed-semantic-carriage.md) §1.2). The support-descriptor view is not
the view of any observation the subdeclaration may later deliver; carrier
exactness of that delivery remains governed by Typed Semantic Carriage §8 and
Typed Delivery §4.

Under the fixed reference-node discipline the local-delivery-support role is a separate
`SemanticSupport` node keyed by `(tau,pi,delta)` and distinct from every other
declaration-indexed mutation, projection or local-delivery plan role (declaration-node exclusivity).
The projection-plan support item still names the planned artifact/payload/metadata
view specified by the declaration; no committed payload or receiving carrier is
created by the classification.

This is the complete ordinary local delivery-support realization for that
subdeclaration in the current reference Layer R. It remains same-locus inside the
ordinary Action occurrence footprint and may never stand in for a boundary-
spanning `GateDeliveryFactorPlan`. If the occurrence is contained by a Boundary
Transaction, this role and edge are absorbed with the occurrence's complete
ordinary footprint into the enclosing `Atomic` group, as required by
[Boundary Transaction Realization](boundary-transaction-realization.md) section 5.

It is planned support only: it does not publish a DeliveryCommitment or make the
destination view available.

For every admitted `AuxPlan(tau,z)`, realization contains exactly one
declaration-indexed **auxiliary-plan realization role** preserving:

```text
AuxRef(tau,z)
record schema and class
distinguished AuxPayloadRole_z : PayloadSchema_z in RecordSchema_z
loc(tau)
static metadata
```

Representation may refine record-shape detail. It may not drop the role, split
one plan into several roles, merge two plans into one role, or rematch the role to
another declaration. Two auxiliary declarations with identical record schemas
remain two roles, keyed by their distinct `z`.

The exactly-one requirement counts **semantic role identities**, not
FlowGraph nodes. Several separately indexed auxiliary roles of `τ` may share
one node under support-node exclusivity ([Realization Footprint](realization-footprint.md) §2.3); co-location never
merges their roles or weakens the listed-item exposure law.

Write `aux_R(τ,z)` for the auxiliary-plan realization role of `AuxPlan(τ,z)`. The auxiliary constructor requires one
semantic incidence keyed `(τ,AuxiliaryPlan,z)`:

```text
  act_R(τ)  --AuxiliaryPlan[τ,z]-->  aux_R(τ,z).
```

The canonical constructor emits one direct edge; a refinement is the one keyed
path of [Realization Footprint](realization-footprint.md) §2.3. The role's node hosts only
auxiliary-plan roles of `τ`, and no dependency edge other than auxiliary-plan
edges meets it (support-node exclusivity).
If a carriage contract separately and exactly licenses an item, it is the
declared plan and record shape, never the payload value. The committed
auxiliary record and its success event role are owned downstream.

Layer R does not execute `Sem_a`, fill the auxiliary payload value, publish the
record, or make it observer-available.

**Reference-profile declaration-node exclusivity.** When the fixed
realization frame selects the reference-node discipline,
each indexed `AuthMutPlan(tau,m)`, `ProjPlan(tau,pi)`, and local delivery `(tau,pi,delta)`
has a dedicated plan-node host. It shares no node with another declaration-indexed
plan role, Action-plan role, evidence, failure-support or auxiliary-plan role, carrier role, or other occurrence. This is a
reference representation discipline, **not** a role-to-node bijection across all
lawful realization profiles. “Canonical realization” elsewhere in Current Theory
is relative to its fixed `RFrame`; it does not by itself require every lawful
`RFrame` to select this particular reference-node discipline. In another profile,
any co-location must independently preserve exact source keys and must not introduce unlicensed `F_dep` strict
precedence; a full source-role-graph reflection criterion remains a separately
audited proof obligation, not a proved theorem of this clause.

Dependencies preserve source, requirement, classification, locus, and auxiliary
record origin as applicable. Planned authority/projection roles do not enter the
committed `DA` or `PO` coordinate before execution, and planned auxiliary roles do
not become committed records before execution.

## 8. Frontiers

The canonical Action-plan node is both the control entry and exit frontier:

```text
Entry_τ = Exit_τ = {act_R(τ)}
```

Other legally grounded carrier and data dependencies may be refined under
their own exact licenses without changing this control frontier; this does
**not** allow refinement of PSP-SINGLE, CPP-SINGLE or CMP-SINGLE edges.

## 9. Occurrence closure

A complete Action realization must preserve all required admitted fields.

Occurrence closure is defined in [Realization Footprint](realization-footprint.md) §5. The following omission cases start with the Action node present. The general requirement also applies when another execution-relevant part represents `τ` without that node. Check the prescribed origin and incidence of each member separately.

A graph containing `act_R(τ)` but omitting a required discharge, declared failure
class, evidence-use binding, output, derivation, declaration-indexed mutation-plan
role, declaration-indexed projection-plan role, local-delivery-support, or
auxiliary-plan realization role, omitting an occurrence-owned `srcRole_R(τ,π)` graph-host role of §7
(including the `srcproj_R(τ,π)` private interface required by the reference-node discipline),
omitting the exact direct PSP-SINGLE edge for any `π`, or omitting any
mandatory keyed incidence (keyed paths of §§2.2–2.3 and single edges of
§§2.4–2.5 of [Realization Footprint](realization-footprint.md)), is not occurrence-closed.

## 10. Locality

Every ordinary semantic node in `RFoot(τ)` is local to `loc(τ)`.

An ordinary Action realization may not introduce a cross-domain edge. Boundary
movement belongs to [Boundary Transaction Realization](boundary-transaction-realization.md).

The prospective supply edge is same-locus and is not introduced by
`RealizeAction(τ)`. It joins the producer's and consumer's realized domains
([Realized Domain](realized-domain.md) §4.1) rather than crossing between them.

## 11. Edge containment

Every dependency edge introduced by `RealizeAction(τ)` has both endpoints in
`RFoot(τ)`.

An ordinary Action realization introduces no edge to a node outside its own
occurrence footprint, whether or not that node shares `loc(τ)`.

By [Realization Commit Groups](realization-commit-groups.md) §§3–4.2, every execution-relevant endpoint of
such an edge shares the occurrence's one executable group. For an unenclosed
ordinary occurrence this is its `Independent` group; when the occurrence is
contained by a Boundary Transaction, the complete execution-relevant footprint
inherits the enclosing transaction's `Atomic` group. A representation-only
endpoint either inherits that group or is `NonCommitting`, and therefore does
not form a vertex of `Q_exec`.

Consequently no edge introduced by `RealizeAction(τ)` induces an immediate
quotient dependency between distinct executable groups merely because the
occurrence is realized or later absorbed into a transaction.

The single Action-sourced edge with endpoints in two executable groups is the
`PlannedResourceSupply` edge of [Canonical Realization](canonical-realization.md) §9.1. It is not
introduced by `RealizeAction(τ)`. Its quotient dependency already lies in the
Sequence control order ([Planned Supply Order Redundancy](planned-supply-order-redundancy.md)).

## Local-delivery identity preservation

Realization preserves each LocalDeliveryIdClaim of [Action Occurrence](action-occurrence.md), its
exact declaration key and supplied value, and assigns it to the executable
group containing that occurrence. Assembly carries it into that group's staged
footprint. This holds for Independent and contained Atomic occurrences.

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [FlowGraph](flowgraph.md) · [FlowGraph Edge Semantics](flowgraph-edge-semantics.md) · [Primary Effect Projection](primary-effect-projection.md) · [Realization Footprint](realization-footprint.md)

**Used as a prerequisite by**

[Boundary Transaction Realization](boundary-transaction-realization.md) · [Canonical Realization](canonical-realization.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [FlowGraph Well-Formedness](flowgraph-well-formedness.md) · [Layer E Carriage-Support Handoff](layer-e-carriage-support-handoff.md) · [Ordinary Effect Visibility Locality](ordinary-effect-visibility-locality.md) · [Ordinary Footprint Domain Connectivity](ordinary-footprint-domain-connectivity.md) · [Planned Supply Order Redundancy](planned-supply-order-redundancy.md) · [Primary Declaration Lifecycle](primary-declaration-lifecycle.md) · [Realization Soundness](realization-soundness.md) · [Reference Realization Existence](reference-realization-existence.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
