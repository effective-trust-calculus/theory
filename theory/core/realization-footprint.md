[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Realization Footprint

## 1. Definition

A **realization footprint** is the complete finite Layer R representation required
for one admitted semantic origin.

For origin `x`, write:

```text
RFoot(x) = (
  N_x,
  E_x,
  Entry_x,
  Exit_x,
  Carrier_x,
  Commit_x,
  OriginIndex_x
)
```

where every component is typed and finite.

`Carrier_x` is the finite family of typed semantic carrier views represented by
the footprint. It records the carrier-side semantic views associated with the
origin independently of whether the fixed realization profile encodes them on
carrier-interface structure, typed `Carries` labels, annotations, or indexed
relations. It is not the set of `CarrierInterface` `NodeId` values; those remain
representation identities.

## 2. Ordinary occurrence footprint

For an admitted Action Occurrence `τ`, `RFoot(τ)` must preserve:

```text
one distinguished Action-plan origin
src(τ)
loc(τ)
the ActionSpec identity of the closed application
input occurrence bindings, with the Current/Planned tag and the producer role
  of every prospective binding
planned output occurrence bindings
Borrow / Advance / Retire dispositions
planned V and D_res relations
capability reservation and failure-authority-rule obligations: every selected
  requirement-slot assignment (q, μ_τ(q)) with its reservation, and every
  declared failure class c ∈ Fail_a with its entries FailAuthRule_τ(c,·),
  which are empty when Req_a is empty
planned primary authority mutations, including every `AuthMutPlanRef(tau,m)`, its fixed schema-position family `Index(AuthOut_a(m))`, its finite nonempty `AuthOut^plan_tau(m)` reserved output-capability family, and its exact declaration-indexed realized role
planned classified projections, including every `ProjPlanRef(tau,pi)`, its one reserved projection Observation identity `ProjObsIdPlan_tau(pi)` (Action Occurrence §5), and its exact declaration-indexed realized role
every local delivery subdeclaration (tau,pi,delta) with its exact
  local-delivery-support role, and its LocalDeliveryIdClaim_tau(pi,delta)
  (Action Occurrence), exact key and supplied value, exposed as a field
  of that role
the evidence-use map U_τ: every binding EvidUse_τ(u), keyed by its slot u, with
  artifact identity, origin, source or import reference, and snapshot
planned auxiliary-record roles, including AuxRef(tau,z), RecordSchema_z, its distinguished AuxPayloadRole_z : PayloadSchema_z, and its exact declaration-indexed realized role
```

See [Action Occurrence](action-occurrence.md).

For each ordinary projection `π`, all lawful frames now retain the semantic
source role `srcRole_R(τ,π)` of [Action Occurrence Realization](action-occurrence-realization.md) §7, hosted
inside the footprint. For a bound input it is the existing input role; for an
admitted non-input reference it is the occurrence-owned `ref_R(τ,π)` role.
Under the reference-node discipline that latter role is represented by
`srcproj_R(τ,π)` as an occurrence-owned carrier/reference interface.
It preserves the source **field of the existing `Proj(τ,π)` item**, not an
independent `In` or new listed-item key. The all-frame semantic role and
PSP-SINGLE edge do not mandate the reference-node discipline's private node representation or a new
source-item-exposure theorem.

Each entry of this list is a **listed footprint item**.

The footprint need not use one node for every listed item. It must expose each
item through a typed graph node, edge, annotation, or indexed relation recognized
by the realization profile.

### 2.1 Item keys and exposure exactness

Every listed item of `OccContract(τ)` has one **item key**, the triple

```text
(τ, κ, i)
```

of its occurrence `τ`, a kind tag `κ`, and its admitted declaration index `i`.
It is written `κ(τ,i)`. Inside one fixed `RFoot(τ)` it may be abbreviated `κ(i)`.
Statements relating two footprints, or two realizations, use the full form.

Distinct kinds never share a key, even when their indices coincide: an input
binding and its Borrow / Advance / Retire entry both index by slot `x`, and a
planned version succession and a planned derivation incidence may both index by
the same pair `(x,y)`. Distinct occurrences never share a key, even when they
instantiate one ActionSpec. This matches `AuxRef(τ,z) := (τ,z)`
([ActionSpec Semantic Contract](actionspec-semantic-contract.md) §14) and the role keys `(τ,y)` and `(τ,x)` of
[Canonical Realization](canonical-realization.md) §9.1, whose prospective supply edge joins an output key
of the producer's footprint to an input key of the consumer's.

| Kind tag `κ` | Index `i` | Full key | Listed item |
|---|---|---|---|
| `Origin` | none | `Origin(τ)` | Action-plan origin with `src(τ)`, `loc(τ)` and ActionSpec identity |
| `In` | input slot `x` | `In(τ,x)` | input binding, with Current/Planned tag and producer role |
| `Disp` | input slot `x` | `Disp(τ,x)` | Borrow / Advance / Retire entry `Disp_a(x)` |
| `Out` | output slot `y` | `Out(τ,y)` | planned output binding with identity policy |
| `Version` | preserved pair `(x,y)` | `Version(τ,x,y)` | planned version succession |
| `Derivation` | `Rel_a` pair `(x,y)` | `Derivation(τ,x,y)` | planned derivation incidence |
| `Assign` | requirement slot `q` | `Assign(τ,q)` | assignment `μ_τ(q)` and its reservation |
| `FailClass` | failure class `c` | `FailClass(τ,c)` | declared failure class with entries `FailAuthRule_τ(c,·)` |
| `AuthMut` | declaration `m` | `AuthMut(τ,m)`, naming `AuthMutPlanRef(τ,m)` | planned authority mutation and its realized role |
| `Proj` | declaration `π` | `Proj(τ,π)`, naming `ProjPlanRef(τ,π)` | planned classified projection, its reserved `ProjObsIdPlan_τ(π)`, and its realized role |
| `LocalDelivery` | `(π,δ)` | `LocalDelivery(τ,π,δ)` | local-delivery-support role, carrying `LocalDeliveryIdClaim_τ(π,δ)` with its exact key and supplied value |
| `Evidence` | evidence-use slot `u` | `Evidence(τ,u)` | evidence-use binding `EvidUse_τ(u)` |
| `Aux` | declaration `z` | `Aux(τ,z)`, naming `AuxRef(τ,z)` | planned auxiliary-record role |

A key scoped by `τ` is exposed only by primitives of `RFoot(τ)`. A primitive that
several footprints share under §6 may expose keys of each of them.

Exposure of the listed items satisfies:

```text
COVER   every listed item of OccContract(τ) has at least one exposure, and every
        exposure preserves the item's key and listed fields;

EXACT   every exposure of a τ-scoped key of a listed kind exposes the key of an
        item that OccContract(τ) contains;

ONE     several exposures of one key represent that one item and are not
        additional items.
```

Comparisons between realizations of different occurrences relate keys through a
declared correspondence that maps `τ` to `τ'`. They do not require equal raw
occurrence identities.

COVER restates the exposure requirement of §2. EXACT and ONE are item-level
representation constraints. For authority mutations, projections,
local-delivery-support roles, auxiliary-record roles, planned derivations and
version successions they agree with existing non-invention rules
([Layer R Realization Contract](layer-r-realization-contract.md) §5, [Action Occurrence](action-occurrence.md) §§5 and 8). For input
bindings and entries, planned outputs, requirement-slot assignments, failure
classes and evidence-use bindings they add exactness that no earlier clause
stated.

This section fixes which admitted items the footprint represents and with which
fields. It does not by itself fix node kinds or edge emission. Sections 2.2
and 2.3 separately fix the five ordinary source-keyed dependency obligations;
neither defines the content of `OriginIndex_τ`.

### 2.2 Ordinary source-keyed dependency incidence exposure

The **listed-item exposure** of §2.1 and **dependency-incidence exposure** are
different invariants. The former identifies admitted data even if the data is
represented only as an annotation. A required dependency must additionally have
an actual directed witness in `F_dep`. Neither item presence nor a
`StructuralContainment`/`JournalOrder` relation suffices as that witness.

For one admitted ordinary occurrence `τ`, define the currently activated
**source-keyed dependency obligations**:

```text
K_CA(τ) = { (τ, CapabilityAvailability, q) | q ∈ Req_a }
K_AU(τ) = { (τ, AuthorityUse, v) | v ∈ Use_a }
K_P2(τ) = K_CA(τ) ⊎ K_AU(τ).
```

The third coordinate is a typed admitted requirement-slot identity or
schema-local authority-use site identity; it is not a representation `NodeId`.
`(τ,CapabilityAvailability,q)` is grounded in listed item `Assign(τ,q)`.
`(τ,AuthorityUse,v)` is grounded in the admitted `Use_a` site and its unique
`q(v)` and `UseTarget_a(v)` under [ActionSpec Semantic Contract](actionspec-semantic-contract.md) §10.
It is **not** another requirement slot, reservation or authority-use event.
These two typed kinds never share a key, even if the selected capability and
realized endpoint nodes coincide. Keys from distinct occurrences never coincide.

**Key assignment.** Let `E_P2(τ)` be the set of `CapabilityAvailability` and
`AuthorityUse` edges whose admitted origin is `τ`. `RFoot(τ)` contains the
indexed relation

```text
key_τ : E_P2(τ) -> K_P2(τ),      kind(e) = kind(key_τ(e)).
```

Every such edge has exactly one key. One edge never represents two keys; this
is the existing rule of [FlowGraph Edge Semantics](flowgraph-edge-semantics.md) §1 that distinct semantic
relations between the same endpoint nodes remain distinct edges, not a new
per-incidence `EdgeId` requirement. Because `key_τ` belongs to `RFoot(τ)`,
[Typed FlowGraph Isomorphism](typed-flowgraph-isomorphism.md) preserves it as part of the complete
realization footprint.

**Routes.** For `k ∈ K_P2(τ)` let `tail(k)` be `cap_R(τ,q)` for
`k = (τ,CapabilityAvailability,q)` and `cap_R(τ,q(v))` for
`k = (τ,AuthorityUse,v)`; let `head(k)` be `act_R(τ)` for availability and the
occurrence-local role for `UseTarget_a(v)` for use
([Action Occurrence Realization](action-occurrence-realization.md) §4). Write `E_k := key_τ⁻¹(k)`.

```text
INC-COVER   for every k ∈ K_P2(τ), E_k is nonempty;

INC-PATH    E_k is the edge set of exactly one simple directed path from
            tail(k) to head(k), and tail(k), head(k) are distinct nodes; every
            interior node of the path is a representation-only node of RFoot(τ)
            licensed by the realization profile, and no edge outside E_k
            has it as an endpoint (including another `K_P2` key or another edge kind);

INC-EXACT   every edge of E_P2(τ) is Dep and Internal, has admitted origin τ,
            lies in RFoot(τ), is same-locus and respects the occurrence's commit
            group; no CapabilityAvailability or AuthorityUse edge with origin τ
            lies outside E_P2(τ);

INC-ONE     E_k represents one semantic incidence however many edges it has;
            distinct keys are distinct incidences even when their paths share
            nodes.
```

INC-PATH excludes dangling, branching and parallel same-key edges, and an
edge of key `k` that ends anywhere but on the path to `head(k)`. The canonical
unrefined `E_k` is one direct correctly typed edge. A longer path is a
**refinement** of that one incidence. The orientation row of
[FlowGraph Edge Semantics](flowgraph-edge-semantics.md) §3.2 applies to the whole path. The same-kind
restriction is a sufficient rule for `K_P2` keys, not a claim that every imaginable
mixed-kind representation refinement is lawful. Such an extension requires its
own typed edge-role and source audit. This is a local key-to-path exposure
rule, **not** a universal graph-refinement quotient.

**Consequences.**

- `tail(k)` and `head(k)` are distinct nodes, so a profile that exposes
  `Assign(τ,q)` only as an annotation on `act_R(τ)` cannot satisfy INC-PATH:
  every selected assignment needs a capability-interface node distinct from
  `act_R(τ)`. The same holds for any `UseTarget_a(v)` role and its capability
  interface.
- No node of a path `E_k` is a primitive shared under §6 with the footprint of
  another occurrence. (This is **path exclusivity**;
  parallel to the cross-occurrence isolation of evidence tails in §2.3.)
- A realization may otherwise share terminal nodes among the paths of `τ`
  only when every `F_dep` DAG, locality, grouping and source-integrity
  check still passes. Refinement interior nodes are private to their own key:
  paths for different keys may not merge or split through a shared interior
  (this is **path-interior exclusivity**). Reachability *alone* never recovers, merges
  or invents an incidence key. No one-node-per-role, `OriginIndex_τ`-content
  or all-nodes-one-domain rule is implied.
- **Capability-node exclusivity.** The node of `cap_R(τ,q)` is the tail only of keys whose slot is
  `q` and is the head of no key. Distinct slots never share a
  capability-interface node, and no capability interface shares a node with
  `act_R(τ)` or a use-destination role.

**Lemma INC-REACH.** Under INC-PATH, path-interior exclusivity and capability-node exclusivity, for every `q ∈ Req_a`
the nodes reachable from `cap_R(τ,q)` along edges of `E_P2(τ)` are exactly that
node, the heads of the keys whose slot is `q`, and the interior nodes of their
paths.

*Proof.* An edge of `E_P2(τ)` leaves only a tail or an interior node of its key.
The edges leaving `cap_R(τ,q)` belong to keys whose slot is `q` (capability-node exclusivity). An
interior node meets only edges of its own key (path-interior exclusivity), so a walk that enters
it follows that key's simple path to its head. A head is not a tail (capability-node exclusivity)
and not an interior node of any key (path-interior exclusivity), so no edge of `E_P2(τ)` leaves
it. □

Reachability is never used to recover a key, but under these rules it cannot
suggest an assignment or use relation that the keys do not contain.

These rules cover **only** ordinary `CapabilityAvailability` and `AuthorityUse`.
Section 2.3 covers `EvidenceAvailability`, `FailureSupportPlan` and
`AuxiliaryPlan`; §2.4 adds the distinct CPP-SINGLE and CMP-SINGLE requirements. Gate-side capability and authority uses remain under the
Boundary Transaction source contract.

### 2.3 Evidence, failure-support and auxiliary-plan incidence

For one admitted ordinary occurrence `τ` with schema `a`, define:

```text
K_EV(τ) = { (τ, EvidenceAvailability, u) | u ∈ Evid_a }
K_FS(τ) = { (τ, FailureSupportPlan,  c) | c ∈ Fail_a }
K_AX(τ) = { (τ, AuxiliaryPlan,       z) | z ∈ Aux_a }
K_P3(τ) = K_EV(τ) ⊎ K_FS(τ) ⊎ K_AX(τ),     K_SQ1(τ) = K_P2(τ) ⊎ K_P3(τ).
```

Each key is grounded in one listed item of §2.1: `(τ,EvidenceAvailability,u)`
in `Evidence(τ,u)`, the one recorded binding `EvidUse_τ(u)` of slot `u`
([Action Occurrence](action-occurrence.md) §9); `(τ,FailureSupportPlan,c)` in `FailClass(τ,c)`;
`(τ,AuxiliaryPlan,z)` in `Aux(τ,z)`. A key is not a second binding, failure
event or record. `Fail_a = ∅` gives no failure-support key; `Fail_a ≠ ∅` gives
one key per class even when `Req_a` is empty.

Let `E_P3(τ)` be the `EvidenceAvailability`, `FailureSupportPlan` and
`AuxiliaryPlan` edges with admitted origin `τ`, and `E_SQ1(τ) = E_P2(τ) ⊎
E_P3(τ)`. The relation `key_τ` of §2.2 extends to `key_τ : E_SQ1(τ) ->
K_SQ1(τ)`, again with `kind(e) = kind(key_τ(e))` and one key per edge.

The terminal roles are ([Action Occurrence Realization](action-occurrence-realization.md) §§4, 4a, 7):

```text
key                         tail(k)        head(k)
(τ,EvidenceAvailability,u)  ev_R(τ,u)      act_R(τ)
(τ,FailureSupportPlan,c)    act_R(τ)       fail_R(τ,c)
(τ,AuxiliaryPlan,z)         act_R(τ)       aux_R(τ,z)
```

INC-COVER, INC-PATH, INC-EXACT and INC-ONE of §2.2 hold for every
`k ∈ K_P3(τ)`, with `K_P3(τ)` and `E_P3(τ)` in place of `K_P2(τ)` and
`E_P2(τ)`. In particular each `E_k` is exactly one simple directed path from
`tail(k)` to `head(k)` with distinct endpoint nodes, and every interior node is
representation-only and meets no edge outside `E_k` (path-interior exclusivity).

**Support-node exclusivity.** Call `ev_R`,
`fail_R` and `aux_R` roles the evidence, failure-support and auxiliary
families, collectively the **P3 roles**. A node hosting a role of one family hosts only roles of that family
from the same occurrence `τ`, and every dependency edge incident to it is a
keyed edge of that family in `E_P3(τ)`. Hence:

- several evidence-use roles of `τ` may share one node; so may several
  failure-support roles, or several auxiliary-plan roles;
- no evidence-use role node is shared with another occurrence, even when both
  occurrences cite the same artifact;
- no failure-support or auxiliary-plan role shares `act_R(τ)`'s node, a capability interface, an input, output or projection
  role, or another family's role;
- no P3 role node is an entry or exit frontier node.

Support-node exclusivity is a current-Core Layer R rule for the present dependency-edge
vocabulary. It makes these role nodes pendant: their incidences attach them to
the domain of `act_R(τ)` and change no other domain relation
([Ordinary Footprint Domain Connectivity](ordinary-footprint-domain-connectivity.md) (C3)). It grants no carrier or
sharing license. An extension that needs any further dependency edge at one of
these role nodes must revise this rule explicitly. A future committed auxiliary
publication is a Layer E event and adds no `F_dep` edge by itself.

The node family of all three roles is `SemanticSupport`
([FlowGraph Node Families](flowgraph-node-families.md) §5).

Write `E_EV(τ)`, `E_FS(τ)` and `E_AX(τ)` for the edges of `E_P3(τ)` whose key
lies in `K_EV(τ)`, `K_FS(τ)` and `K_AX(τ)`.

**Lemma INC-REACH-P3.** Under the rules above:

```text
(i)  for every node N hosting evidence-use roles of τ, the nodes reachable from
     N along E_EV(τ) are N, act_R(τ), and the interior nodes of the evidence
     keys whose tail role is on N;
(ii) the nodes reachable from act_R(τ) along E_FS(τ) ⊎ E_AX(τ) are act_R(τ),
     the failure-support and auxiliary-plan role nodes of τ, and the interior
     nodes of their paths.
```

*Proof.* An edge leaves only a tail or an interior node of its key. Interior
nodes meet only their own key's edges (path-interior exclusivity), so a walk that enters one
follows that key's simple path to its head. (i) The evidence edges leaving `N`
belong to keys whose tail role is on `N` (support-node exclusivity), and every evidence key ends
at `act_R(τ)`, which is the tail of no evidence key. (ii) Every failure-support
and auxiliary key starts at `act_R(τ)`, and its head node meets no other edge
(support-node exclusivity). □

**Proposition INC-ACYC-P3.** No edge of `E_P3(τ)` lies on a directed cycle of
`F_dep`.

*Proof.* Take an edge of `E_k`, `k ∈ K_P3(τ)`, on a directed cycle of `F_dep`. Interior
nodes of `E_k` meet only edges of `E_k`, which form a simple path. Following
the cycle backwards for an evidence key, or forwards for a failure-support or
auxiliary key, stays on that path until it reaches `tail(k)` or `head(k)`
respectively. Under support-node exclusivity an evidence-use role node has no incoming edge and a
failure-support or auxiliary-plan role node has no outgoing edge, so the cycle
cannot continue. □

**Consequences.**

- The admitted items of §2.1 may still be exposed by annotation; for instance
  the entries `FailAuthRule_τ(c,·)` may annotate the node of `fail_R(τ,c)`. But
  a profile exposing an evidence binding, failure class or auxiliary plan only
  as an annotation on `act_R(τ)` has no distinct tail or head and cannot
  satisfy INC-PATH.
- The incidence carries no failure class choice, commitment, reservation
  release or spend, record publication, payload value, availability or
  delivery. Layer R plans support; Layer E decides and publishes.

The broader node-family policy for projection-plan, mutation-plan and
local-delivery-support roles in other realization frames is not closed by this section.

### 2.4 Ordinary capability-provenance and mutation-plan incidence

**Scope and prerequisites.** This section states the rules
PROV-SRC, PROV-EQ, CPP keys `(m,j,q)`,
CPP-SINGLE, empty-permitted license-required CPP carriage, and CMP-SINGLE direct edges.
It is not a completed `OriginIndex_τ`, a general path quotient, a resource
incidence law, or a Gate-side incidence law.

For an admitted ordinary occurrence `τ` with schema `a`, write:

```text
J_m := Index(AuthOut_a(m)); T_m := TransformSrcSlots(m)
Prov_m := { (j,dom_m(j)) | j ∈ J_m } ⊆ J_m × T_m
K_CPP(τ) := { (τ,CapabilityProvenancePlan,m,j,q)
              | m ∈ AuthMut_a, (j,q) ∈ Prov_m }
K_CMP(τ) := { (τ,CapabilityMutationPlan,m) | m ∈ AuthMut_a }
K_SQ3(τ) := K_CPP(τ) ⊎ K_CMP(τ)
E_CPP(τ) := { e | origin_E(e)=τ, kind(e)=CapabilityProvenancePlan }
E_CMP(τ) := { e | origin_E(e)=τ, kind(e)=CapabilityMutationPlan }.
```

Each CPP key is grounded jointly by `AuthMut(τ,m)` and `Assign(τ,q)`;
its `j` is the index of an output of `m`, not a separately selected authority
use. Each CMP key is grounded in `AuthMut(τ,m)`. These are dependency-incidence
keys rather than new listed-item kinds. Extend the existing `key_τ` relation
from `E_SQ1(τ)` to the disjoint family `E_SQ1(τ) ⊎ E_CPP(τ) ⊎ E_CMP(τ)`;
one edge carries exactly one same-kind, same-origin key. Neither source
position nor key may be read from graph reachability alone.

**CPP-SINGLE (every frame).** For every `k=(τ,CapabilityProvenancePlan,m,j,q)`:

- `key_τ⁻¹(k)` contains exactly one edge `e_k`;
- its tail is the node hosting `cap_R(τ,q)` and its head is the node hosting
  `mut_R(τ,m)`; the terminal nodes must be distinct;
- `e_k` is `Dep`, `Internal`, same-locus at `loc(τ)`, in `RFoot(τ)` and in the
  exact executable group of the occurrence, including Atomic absorption;
- no `CapabilityProvenancePlan` edge sourced by `τ` lacks such a key, and no
  key emits another edge or an interior refinement node.

The selected `RFrame` cannot refine CPP-SINGLE into a longer path. Distinct
keys remain distinct edges even if a different future provenance rule would
allow equal endpoint pairs. The scope restriction is intentional and
all-frame; it follows the exact-one-edge precedent for local-delivery support,
without identifying these two different semantic families.

**CMP-SINGLE (every frame).** For each `k=(τ,CapabilityMutationPlan,m)`, `key_τ⁻¹(k)` contains exactly one edge `e_k`. Its tail is the host of `act_R(τ)` and its head is the host of `mut_R(τ,m)`, necessarily distinct. The edge is `Dep`, `Internal`, same-locus at `loc(τ)`, sourced by `τ`, in `RFoot(τ)` and in its exact executable group (including Atomic absorption). No CMP edge sourced by `τ` is unmatched, and no key has a duplicate, self-loop, representation-only interior, multi-edge refinement, branch or alternative route. The profile cannot loosen this direct-edge obligation. This is an intentional all-frame strengthening of the old unspecified representation-edge permission.

**Order and domain consequence.** Under the existing §2.2 CA path for each
`q ∈ Req_a`, the CMP-SINGLE direct edge for `m`, and acyclicity F-WF11, there is already a
nonempty dependency path `cap_R(τ,q) ⇝ act_R(τ) ⇝ mut_R(τ,m)`. Hence the
CPP terminals are distinct and a direct CPP edge does not change strict causal
order among pre-existing nodes, nor make a cycle. Because the edge is an
ordinary same-locus Internal edge joining roles in one already connected
realized domain, it does not alter realized-domain membership. This does not
make the provenance edge semantically optional or prove any new carrier or
publication by reachability. The committed provenance remains Layer E owned.

**Count and successful fiber (conditional on PROV-EQ).** The incidence count is

```text
|K_CPP(τ)| = sum_{m∈AuthMut_a}|Prov_m|
           = sum_m |J_m| = sum_m |T_m|.
```

There is a canonical bijection
`(τ,CapabilityProvenancePlan,m,j,dom_m(j)) ↦ DARoleKey(τ,m,j)`.
On Success the target publication retains the complete mutation envelope and
committed output-to-source provenance of its paired output; on DeclaredFailure
no successful DA provenance from these declarations commits. Neither the
presence of the planned edge nor its optional carriage is a committed fact.

**Readout limitation.** Under the Item-Exposure `H-INC(a)` hypothesis that
the two terminal hosts expose `Assign(τ,q)` and `AuthMut(τ,m)` exactly, each
CPP-SINGLE edge supplies one direct `KInc` record of this kind. CPP-SINGLE
cannot discharge `H-INC(a)` itself, nor the other kind instances of `H-INC`.
Under PROV-EQ the declared source set for `m` equals `T_m`, eliminating
`H-LIC` as an independent CPP source-licensing hypothesis. The earlier
refined CPP-PATH alternative would not give this direct-edge `KInc` readout;
a path-quotiented consumer is separate Research, not part of this section.

**Node-family boundary.** [FlowGraph Node Families](flowgraph-node-families.md) §5's descriptive mention of a possible “capability provenance plan” `SemanticSupport` fact does not itself emit a node. CPP-SINGLE forbids **refinement interiors for CPP edges**, not independently grounded nodes owned by some other lawful constructor. No second provenance-plan node, edge or committing fact may be inferred solely from a CPP edge; independently justified extra support and its execution relevance remain open questions.


### 2.5 Exact ordinary projection-source incidence

**Declaration and source-profile scope.** For one admitted ordinary Action
occurrence `τ`, let `Proj_a` be its finite schema-local projection declaration
family. Each `π` retains one exact source binding or admitted source reference,
even where its typed source view has internal components. The source is fixed
by the admitted contract and selected lawful source profile, not inferred
from ambient state. This rule does not close or enumerate all possible source
families; the Research PSFI five-way source example is not a universal Core
enumeration.

```text
K_PSP(τ) := { (τ,ProjectionSourcePlan,π) | π ∈ Proj_a }
E_PSP(τ) := { e | origin_E(e)=τ and kind(e)=ProjectionSourcePlan }
tail(k) := host(srcRole_R(τ,π))
head(k) := host(proj_R(τ,π))
```

`srcRole_R(τ,π)` is the role of [Action Occurrence Realization](action-occurrence-realization.md) §7: the
existing `in_R(τ,x_π)` for a bound input, otherwise an occurrence-owned
`ref_R(τ,π)` for the admitted non-input source. Both terminal roles must have
hosts in `RFoot(τ)` at `loc(τ)`, in the correct executable group. `ref_R`
retains the admitted source's identity, schema/view and origin witness; it is
not the external artifact/record node, an execution read, or an extra `In`
item. Role identity is occurrence-and-declaration-scoped even if a lawful
profile without the reference-node discipline co-locates graph hosts; `srcproj_R` is one encoding only.

**PSP-SINGLE (exact all-frame fiber).** Extend the existing `key_τ` relation
from `E_SQ1(τ) ⊎ E_CPP(τ) ⊎ E_CMP(τ)` to the disjoint union with
`E_PSP(τ)`. Every key `k=(τ,ProjectionSourcePlan,π)` has **exactly one**
representing edge `e_k`, and every ordinary `ProjectionSourcePlan` edge of
origin `τ` bears exactly one such key. Its tail and head are the distinct
source-role and projection-plan-role hosts fixed above. It is `Dep`,
`Internal`, same-locus, occurrence-origin, belongs to `RFoot(τ)` and to the
exact executable group, including atomic absorption. No other edge or
refined multi-edge route may bear that key; no unmatched PSP edge is lawful.
Distinct keys require distinct `EdgeId`s even if the terminal `NodeId` pair
is identical. A self-loop cannot discharge a key (F-WF11). No source-reference
role is inferred from a pre-existing artifact node or from raw graph reachability.

**Count and boundaries.** `|E_PSP(τ)|=|K_PSP(τ)|=|Proj_a|`. This is one
*planned source-to-plan relation* per declared projection, **not** per
component of a structured `SourceView` and not per external source artifact.
An occurrence with no projections has no PSP edges. The edge is exact despite
empty carriage. `FlowGraph Edge Semantics` §3.5 continues to bound possible
carriage by one projection item; this section does not create a new license,
require a carried item, assert that an admitted source is currently readable,
or infer `ExecIn_a` dataflow or committed observation/delivery.

**Item-exposure and realized-domain limits.** For an input-sourced `π`, the
direct edge supports the existing conditional `KInc` record
`(ProjectionSourcePlan,In(τ,x_π),Proj(τ,π))` **only if** the terminal hosts
expose those keys as H-INC(a) requires. The constructor does not discharge
all of H-INC(a,c), or the other obligations of L1-M.E. For a non-input
reference, `ref_R` denotes a field of `Proj(τ,π)` and has no independent
source-item key; no new `(In,Proj)` or `(Proj,Proj)` theorem is implied.
An occurrence's projection roles need not share `Dom_F(act_R(τ))` merely
because PSP-SINGLE connects the source role to its projection role: in
particular an admitted non-input reference without projection authority use
may remain outside that component under [Ordinary Footprint Domain Connectivity](ordinary-footprint-domain-connectivity.md).
This section does not establish availability, a new boundary crossing,
source-profile exhaustiveness, `OriginIndex_τ`, Stage 2 or P-CENSUS.

## 3. Boundary transaction footprint

For Boundary Transaction plan `b`, `RFoot(b)` must preserve:

```text
BoundaryTxnPlanId b
GateKey and exact GateEvaluationRef
presenting and receiving loci
two side-local Gate-evaluation authority-support roles bound to that exact evaluation, one at each locus
reserved prospective crossing name
transfer manifest bindings
resource-placement plan
capability-mutation plan
closed Gate delivery plan family, including exact Deliver-slot, closed-source, support-role, `DeliveryTyping_b(s)` and `steps_s` bindings
contained local Action Occurrence contracts
structural-record plan, including one exact rec_R(b,j) support role for every retained member and any GateAttestationPlanSet_b members with exact GateAttestationPlanRef and GateAttestationObsIdPlan, together with every member of GateProspectiveIds(b) (Boundary Transaction Envelope §10.4)
one atomic commit group
```

The boundary footprint must include one distinguished boundary-commit node and
the two side-local Gate evaluation support roles. The selected capability
interfaces and authority-use incidences feeding each evaluation support role are
local to that role's locus. Each evaluation support role then contributes one
non-carrying `BoundaryInput` prerequisite into the distinguished boundary node.

Every retained structural-record plan contributes one boundary-associated
`rec_R(b,j)` support role and one exact `AttestationDependency` edge from the
distinguished boundary node. The support role's two-locus footprint records the
transaction association only and does not imply record production, availability,
portability, or observer access.

Every boundary-classified carrier relation between presenting and receiving
sides factors through the distinguished boundary node. Non-carrying constructor
control among contained occurrences remains explicit but is not itself a
boundary-transfer factor.

## 4. Entry and exit frontiers

`Entry_x` and `Exit_x` are finite node families used by constructor realization.

They identify where an enclosing Pattern constructor may attach control
prerequisites and completion dependencies.

They are not automatically information-carrying interfaces.

For an atomic ordinary occurrence, the fixed realization profile may use the same Action
node for both frontiers.

For an atomic Boundary Transaction, the fixed realization profile uses the distinguished
boundary-commit node as the control frontier while retaining presenting and
receiving carrier interfaces separately.

## 5. Origin closure

**Occurrence closure** is the defining property of an occurrence-closed realization. A realization is **occurrence-closed** when representing any execution-relevant
part of `τ` entails representing all required members of `RFoot(τ)`, including
every declaration-indexed primary mutation/projection plan role, every
occurrence-owned projection source role required by §2.5 (with the
  `srcproj_R` concrete interface when the reference-node discipline is selected), and
every declaration-indexed planned auxiliary-record role fixed by the admitted
occurrence.

A realization is **boundary-closed** when representing any execution-relevant
part of `b` entails representing the complete atomic `RFoot(b)`.

Diagnostic slices may be incomplete. They must be labelled as slices and must
not be passed off as complete Layer R realizations.

## 6. Footprint disjointness and sharing

Distinct ordinary occurrences retain distinct origin identities.

They may refer to the same pre-existing carrier only where the admitted ledger
permits that relation. They may not silently fuse occurrence identities.

Two occurrences may cite the same evidence artifact. The artifact may then be a
shared pre-existing carrier, but each citation keeps its own evidence-use role,
and no evidence-use role node is shared between the occurrences (§2.3).

Likewise two projections may cite the same admitted non-input source. Under the
reference-node discipline each keeps its own occurrence-owned
source-reference interface, and the source is shared by identity only
([Action Occurrence Realization](action-occurrence-realization.md) §7, private source reference).

The prospective supply edge ([Canonical Realization](canonical-realization.md) §9.1) relates a
producer's output role to a consumer's input role. It belongs to neither
footprint and fuses neither.

Contained Action occurrences inside one Boundary Transaction retain their own
`RFoot(τ)` while also belonging to the transaction's atomic commit group.

## 7. No committed event inference

Membership in `RFoot(x)` means:

```text
this semantic plan is represented in the realized execution object
```

It does not mean:

```text
this semantic event has committed
```

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Layer R Realization Contract](layer-r-realization-contract.md) · [Pattern Structural Identity](pattern-structural-identity.md) · [Typed Semantic Carriage](typed-semantic-carriage.md)

**Used as a prerequisite by**

[Action Occurrence Realization](action-occurrence-realization.md) · [Boundary Transaction Realization](boundary-transaction-realization.md) · [FlowGraph](flowgraph.md) · [FlowGraph Node Families](flowgraph-node-families.md) · [FlowGraph Well-Formedness](flowgraph-well-formedness.md) · [Ordinary Footprint Domain Connectivity](ordinary-footprint-domain-connectivity.md) · [Pipeline Independence Completeness](pipeline-independence-completeness.md) · [Primary Declaration Lifecycle](primary-declaration-lifecycle.md) · [Realization Commit Groups](realization-commit-groups.md) · [Realization Soundness](realization-soundness.md) · [Realized Execution Problem](realized-execution-problem.md) · [Reference Realization Existence](reference-realization-existence.md) · [Typed FlowGraph Isomorphism](typed-flowgraph-isomorphism.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
