[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)


# FlowGraph Edge Semantics

## 1. Edge identity

A FlowGraph edge has its own typed identity:

```text
e : EdgeId
```

with directed endpoints:

```text
tail(e), head(e) ∈ N.
```

Distinct semantic relations between the same endpoint nodes remain distinct
edges.

## 2. Recognized edge kinds

The current recognized vocabulary contains twenty-three kinds:

```text
Action and evaluation support
  ResourceAvailability
  PlannedResourceOutput
  ResourceVersionPlan
  ResourceDerivationPlan
  CapabilityAvailability
  CapabilityProvenancePlan
  AuthorityUse
  EvidenceAvailability
  CapabilityMutationPlan
  ProjectionSourcePlan
  LocalDeliverySupportPlan
  AuxiliaryPlan
  FailureSupportPlan

Prospective supply
  PlannedResourceSupply

Pattern control
  ControlDependency

Boundary Transaction
  BoundaryInput
  BoundaryOutput
  BoundaryPayload
  AttestationDependency
  GateDeliveryFactorPlan

Derived or representation support
  CommitDependency
  StructuralContainment
  JournalOrder
```

The headings are expository. They are not a primary-role partition and do not
replace the independent classifiers of §3.

### 2.1 Constructor-emitted and reserved kinds

A **constructor-emitted edge kind** is one produced by at least one current
canonical realization constructor.

The current constructors emit:

```text
ResourceAvailability
PlannedResourceOutput
ResourceVersionPlan
ResourceDerivationPlan
CapabilityAvailability
CapabilityProvenancePlan
AuthorityUse
EvidenceAvailability
CapabilityMutationPlan
ProjectionSourcePlan
LocalDeliverySupportPlan
AuxiliaryPlan
FailureSupportPlan
PlannedResourceSupply
ControlDependency
BoundaryInput
BoundaryOutput
AttestationDependency
GateDeliveryFactorPlan
```

The recognized but currently constructor-free kinds are:

```text
BoundaryPayload
CommitDependency
StructuralContainment
JournalOrder
```

These are **reserved edge kinds**. Their classifiers and admissible meanings are
fixed below, but their presence in the vocabulary does not assert that the
canonical realizer currently emits them.

A future constructor may not begin emitting a reserved kind merely because the
name exists. It must satisfy the source, endpoint, group, carriage, and validation
conditions stated here and in the source-owning realization note.

## 3. Independent edge classifiers

Each edge has independent typed predicates:

```text
Dep(e)       semantic dependency
Internal(e)  ordinary non-boundary semantic relation by kind
Boundary(e)  Gate-mediated boundary relation by kind
Struct(e)    representation or containment relation
Journal(e)   deterministic inspection order
```

These predicates do not form one arbitrary primary-role partition.

Required exclusions include:

```text
Internal(e) -> not Boundary(e)
Journal(e) -> not Dep(e)
Struct(e) alone does not imply Dep(e)
```

### 3.1 Total kind classification

Classification is total. No kind acquires or loses a predicate by omission.

```text
kind                      Dep  Internal  Boundary  Struct  Journal
ResourceAvailability       Y      Y         N        N       N
PlannedResourceOutput      Y      Y         N        N       N
ResourceVersionPlan        Y      Y         N        N       N
ResourceDerivationPlan     Y      Y         N        N       N
CapabilityAvailability     Y      Y         N        N       N
CapabilityProvenancePlan   Y      Y         N        N       N
AuthorityUse               Y      Y         N        N       N
EvidenceAvailability       Y      Y         N        N       N
CapabilityMutationPlan     Y      Y         N        N       N
ProjectionSourcePlan       Y      Y         N        N       N
LocalDeliverySupportPlan   Y      Y         N        N       N
AuxiliaryPlan              Y      Y         N        N       N
FailureSupportPlan         Y      Y         N        N       N
PlannedResourceSupply      Y      Y         N        N       N
ControlDependency          Y      N         N        N       N
BoundaryInput              Y      N         Y        N       N
BoundaryOutput             Y      N         Y        N       N
BoundaryPayload            Y      N         Y        N       N
AttestationDependency      Y      N         Y        N       N
GateDeliveryFactorPlan     Y      N         Y        N       N
CommitDependency           Y      N         N        N       N
StructuralContainment      N      N         N        Y       N
JournalOrder               N      N         N        N       Y
```

### 3.2 Admitted source and orientation

Every dependency edge remains grounded in one of the three source classes of
[Canonical Realization](canonical-realization.md) §9:

```text
Pattern-constructor attachment;
one admitted Action Occurrence contract;
one admitted Boundary Transaction plan.
```

The recognized orientations are:

| Kind | Admitted source | Orientation |
|---|---|---|
| `ResourceAvailability` | Action Occurrence input disposition | resource-input role → Action-plan role |
| `PlannedResourceOutput` | Action Occurrence planned output | Action-plan role → resource-output role |
| `ResourceVersionPlan` | Action Occurrence planned successor | predecessor input role → successor output role |
| `ResourceDerivationPlan` | Action Occurrence planned derivation | contributing input role → derived output role |
| `CapabilityAvailability` | Action requirement assignment or Gate-side requirement assignment | selected capability interface → Action-plan or same-side Gate-evaluation-support role |
| `CapabilityProvenancePlan` | Action capability mutation | source-capability role → mutation-plan role |
| `AuthorityUse` | Action authority-use discharge or Gate-side authority-use discharge | selected capability interface → declared Action target or Gate-evaluation-support role |
| `EvidenceAvailability` | Action evidence-use binding | evidence-use role → Action-plan role |
| `CapabilityMutationPlan` | Action planned capability mutation | Action-plan role → mutation-plan role |
| `ProjectionSourcePlan` | Action projection declaration | exact declared source role → projection-plan role |
| `LocalDeliverySupportPlan` | closed ordinary local delivery plan | source projection-plan role → local-delivery-support role |
| `AuxiliaryPlan` | Action auxiliary declaration | Action-plan role → auxiliary-plan role |
| `FailureSupportPlan` | Action declared failure class | Action-plan role → failure-support role |
| `PlannedResourceSupply` | consumer Action Occurrence prospective binding | producer resource-output role → consumer resource-input role |
| `ControlDependency` | ordered Sequence attachment | earlier nonempty child exit frontier → later nonempty child entry frontier |
| `BoundaryInput` | Boundary Transaction evaluation or presenting interface | side-local Gate-evaluation-support role or presenting interface → `bnd_R(b)` |
| `BoundaryOutput` | Boundary Transaction receiving or body-entry interface | `bnd_R(b)` → receiving/body-entry role |
| `BoundaryPayload` | reserved refinement of one Boundary Transaction plan | one endpoint is `bnd_R(b)` and the other is one transaction-contained payload role |
| `AttestationDependency` | Boundary Transaction record plan | `bnd_R(b)` → `rec_R(b,j)` record-plan support role |
| `GateDeliveryFactorPlan` | one `d ∈ GateDeliveryPlanSet_b` retained by one Boundary Transaction Envelope | `bnd_R(b)` → one boundary-spanning Gate-delivery-support role |
| `CommitDependency` | reserved explicit representation of an already grounded quotient prerequisite | prerequisite-group representative → dependent-group representative |
| `StructuralContainment` | admitted constructor nesting or a licensed representation refinement | container role → contained role |
| `JournalOrder` | deterministic compatibility inspection order | earlier inspection position → later inspection position |

For ordinary Action sources, the `CapabilityAvailability` row is interpreted
**once per** admitted requirement-slot assignment `Assign(τ,q)`: the selected
capability-interface role `cap_R(τ,q)` precedes `act_R(τ)`. The `AuthorityUse`
row is interpreted **once per** admitted authority-use site `v`: its selected
capability-interface role `cap_R(τ,q(v))` precedes the occurrence-local typed
realization role corresponding to the uniquely derived `UseTarget_a(v)` of
[ActionSpec Semantic Contract](actionspec-semantic-contract.md) §10: `Input(x)`, `Output(y)`,
`Projection(pi)`, or `Action`. The keys are separately
`(τ,CapabilityAvailability,q)` and `(τ,AuthorityUse,v)`; they cannot merge even
when both terminal roles are `act_R(τ)`. Because one concrete edge has one
primary kind (F-WF3), a `CapabilityAvailability` and an `AuthorityUse`
incidence with the same endpoint pair cannot be collapsed into one
undifferentiated kind-bearing edge, though the endpoints may be shared.
Each is an exact mandatory semantic
dependency incidence under [Realization Footprint](realization-footprint.md) §2.2 and
[Action Occurrence Realization](action-occurrence-realization.md) §4. These are semantic role orientations,
not universal literal `NodeId` assignments or unique EdgeId mandates.

The canonical route for either kind is one direct typed edge. A permitted
representation refinement replaces it with the one keyed path of
[Realization Footprint](realization-footprint.md) §2.2: every edge of the path has the same recognized
kind and the same key, interior nodes are representation-only and key-private
(no edge of another key or kind may meet them), and the whole
path satisfies INC-PATH and F-WF10–F-WF16. All execution-relevant nodes inherit
the occurrence's one executable group, while representation-only interior
nodes may be `NonCommitting` as permitted by [Realization Commit Groups](realization-commit-groups.md).
Consistent with §1, one edge carries one key. The semantic incidence is not
counted once per refined edge, and its key is never inferred from unlabelled
reachability. This is not an all-kinds graph-refinement quotient and adds no
Gate-side incidence rule.

For ordinary Action sources, `CapabilityProvenancePlan` is the exact
**planned output-to-source provenance** incidence of ActionSpec §12, not a
second authority-use dependency. For each admitted `(m,j,q)` with
`(j,q) ∈ Prov_m`, the constructor emits exactly one direct edge from the
selected `cap_R(τ,q)` role to `mut_R(τ,m)`; the full key is
`(τ,CapabilityProvenancePlan,m,j,q)`. No CPP refinement is lawful in any
frame (CPP-SINGLE, Realization Footprint §2.4, F-WF8e). The planned relation
is not committed until the success publication of the corresponding
`DARoleKey(τ,m,j)`; the publication, not the edge, owns the committed fact.

For ordinary Action sources, `CapabilityMutationPlan` represents one declared mutation-plan incidence per `m`, from the host of `act_R(τ)` to the distinct host of `mut_R(τ,m)`, with its exact semantic key `(τ,CapabilityMutationPlan,m)` on **one direct, unrefined edge in every frame**. The canonical constructor and every noncanonical lawful realization obey CMP-SINGLE (Realization Footprint §2.4 and F-WF8e); no path interior, extra edge, branch or alternative route is licensed. This is a single planned semantic relation, not an output commitment.

For ordinary Action sources, `ProjectionSourcePlan` represents **one**
admitted declaration-level source-to-projection-plan relation per
`π ∈ Proj_a`, independent of whether the admitted source is a bound input
or a profile-lawful non-input reference. Its exact edge key is
`(τ,ProjectionSourcePlan,π)`. The edge connects the all-frame semantic
`srcRole_R(τ,π)` to the plan role `proj_R(τ,π)`, with distinct hosts,
as one direct unrefined edge in every frame (**PSP-SINGLE**, [Realization Footprint](realization-footprint.md) §2.5, F-WF8f). The semantic source role is an occurrence-owned
reference role for a non-input source; only the P4 reference-node discipline
chooses a separate private `srcproj_R(τ,π)` `CarrierInterface` node. A
shared referenced artifact is not the incidence key or the edge endpoint,
and no closed five-case source-family taxonomy is imposed. PSP carrier-detail
path refinement previously permitted by [Action Occurrence Realization](action-occurrence-realization.md)
§7 is no longer a lawful refinement of this edge kind. Separate carrier
representation requires its own source and license, not another PSP edge.

The `EvidenceAvailability`, `FailureSupportPlan` and `AuxiliaryPlan` rows are
interpreted **once per** key of [Realization Footprint](realization-footprint.md) §2.3: once per
evidence-use slot `u` from the occurrence-private evidence-use role
`ev_R(τ,u)` to `act_R(τ)`, once per declared failure class `c` from `act_R(τ)`
to `fail_R(τ,c)`, and once per auxiliary declaration `z` from `act_R(τ)` to
`aux_R(τ,z)` ([Action Occurrence Realization](action-occurrence-realization.md) §§4, 4a, 7). Canonical routes and
refinements follow the same keyed-path rule as above. All three kinds are
sourced only by ordinary Action Occurrences.

`CapabilityAvailability` and `AuthorityUse` remain deliberately shared kinds. A
Gate-side use retains its Boundary Transaction or Gate-evaluation origin and
atomic group even though the kind is also used by ordinary Action realization.
Its admitted source is that Boundary Transaction or Gate-evaluation contract,
not an ActionSpec destination family, and its target is the **same-side**,
singleton-locus Gate evaluation support role
constructed by [Boundary Transaction Realization](boundary-transaction-realization.md) §2.1. These Gate-side edges
therefore remain local Internal edges rather than becoming implicit cross-locus
authority carriage.

`AttestationDependency` terminates at the exact `rec_R(b,j)` support role
constructed for one retained `StructuralRecordPlan_b` member. That role is
boundary-associated and nonordinary; its two-locus footprint is not an
availability or recipient claim.

`CommitDependency` is not a fourth dependency source. When present, it must be
a derived representation of a prerequisite already grounded in one of the three
source classes, may not invent a new order, and may not be the sole witness for a
semantic dependency absent from its source.

**Required body-entry dependency (all frames; reference direct form).** A
retained same-Gate receiving-side Relocate resource consumer with the exact
`TransactionInputRef(g,s)` binding induces the source key
`(b,BoundaryOutput,entry,s,τ,x)` in **every lawful realization frame**. It
requires a represented Boundary-Transaction-owned dependency from `bnd_R(b)`
to the contained Action's input role, distinct from the Gate-owned receiving
role. It does not create a fourth dependency-source family or a second effect.
The `(b,BoundaryOutput,receive,s)` interface key remains distinct. The
reference frame represents both keys as one direct `BoundaryOutput` edge each.
Another frame may use only an *explicitly licensed* key-private refinement
under the existing realization-incidence rules; mere omission, a disconnected
annotation or a `recv_R→in_R` bypass does not meet the obligation. No
representation refinement may introduce an ungrounded prerequisite or alter
the one Atomic commit group.

### 3.3 Commit-group behavior and readiness

Current Action-origin dependency edges have both execution-relevant endpoints in
the occurrence's one group. For an unenclosed ordinary occurrence this is one
`Independent` group. When an occurrence is contained by a Boundary Transaction,
its execution-relevant nodes and existing edges are absorbed into that
transaction's one `Atomic` group.

The single exception is `PlannedResourceSupply`. It is sourced by the consumer's
Action Occurrence contract, but its tail lies in the producer's Independent
group and its head in the consumer's. Each endpoint keeps the group of its own
occurrence footprint, so source provenance never moves an endpoint into the
consumer's group. The edge contributes the immediate quotient prerequisite
`q_p ->_cg q_c`. That prerequisite is already in the Sequence control order
([Planned Supply Order Redundancy](planned-supply-order-redundancy.md)), so the edge adds no new order.

`LocalDeliverySupportPlan` is the ordinary **same-locus** support kind for one
local delivery subdeclaration. Its source projection role and support role remain
inside the ordinary Action occurrence footprint at `loc(τ)`. It may not carry a
boundary-spanning or cross-domain support role and may never substitute for the
Gate-factored `GateDeliveryFactorPlan`.

Its commit-group assignment follows the occurrence footprint like the other
Action-origin dependency edges: `Independent` when the occurrence is unenclosed,
and absorbed into the enclosing transaction's `Atomic` group when the occurrence
is contained. This reconciles the prior Independent-only wording with
[Boundary Transaction Realization](boundary-transaction-realization.md) section 5, which absorbs every contained
Action occurrence's complete ordinary footprint without a local-delivery carve-out.

Current Boundary-Transaction-origin dependency edges have both
execution-relevant endpoints in the transaction's one `Atomic` group.
`GateDeliveryFactorPlan` is same-group by definition. Its support role, factor
edge, source record or projection role, and distinguished boundary node all
belong to the transaction's one Atomic group. It therefore imposes intra-group
order only and contributes no immediate quotient prerequisite.

`ControlDependency` may be:

```text
cross-group, for an ordinary Sequence of independently executable children;
or
same-group, after a Sequence inside a Gate body is absorbed into the enclosing
Atomic transaction group.
```

Only a dependency edge whose endpoints belong to distinct executable groups
contributes an immediate quotient prerequisite. A same-group dependency imposes
intra-group causal order and does not add a relation to `F_cg`.

`CommitDependency`, when present, is cross-group by meaning and records an
already grounded quotient prerequisite.

Structural and journal edges have no readiness effect regardless of endpoint
groups.

### 3.4 Failure ancestry

A dependency edge transmits group-level failure ancestry only through a
cross-group quotient prerequisite.

Therefore:

```text
cross-group ControlDependency transmits ancestry;
a present CommitDependency records the same already-grounded ancestry;
same-group Action and Boundary edges, including GateDeliveryFactorPlan, transmit
  no separate ancestry because the containing group succeeds or fails as a unit;
same-group ControlDependency inside an Atomic group transmits no separate
  ancestry;
StructuralContainment and JournalOrder transmit none.
```

`FailureSupportPlan` names support for a possible declared-failure publication.
It does not itself make its occurrence a failure ancestor of another group.

### 3.5 Carriage and visibility boundary

The current carriage permissions are:

```text
ResourceAvailability, PlannedResourceOutput
  resource identity or content items

ResourceVersionPlan, ResourceDerivationPlan
  resource identity or ancestry items

CapabilityAvailability
  capability identity or authority items; for an ordinary Action source,
  only when separately and exactly licensed

CapabilityProvenancePlan
  capability identity or authority items

AuthorityUse
  one ordinary or Gate authority-use item; for an ordinary Action source,
  only when separately and exactly licensed

EvidenceAvailability
  one evidence-use item, only when separately and exactly licensed: the
  admitted binding (slot, artifact identity, origin, source or import
  reference, snapshot), never the artifact payload

CapabilityMutationPlan
  one capability-mutation item

ProjectionSourcePlan
  one projection item

LocalDeliverySupportPlan
  one local-delivery-support item

AuxiliaryPlan
  one auxiliary item, only when separately and exactly licensed: the declared
  plan and record shape (AuxRef, record schema and class, payload-role
  definition, locus, static metadata), never the payload value

PlannedResourceSupply
  resource identity or content items: exactly the ActionSpec input view of the
  consumer slot, ResView_{P_R} of its required type, as a planned carriage label

FailureSupportPlan
  one declared-failure item, only when separately and exactly licensed: the
  declared class and its FailAuthRule entries, never the failure payload

BoundaryInput, BoundaryOutput, BoundaryPayload
  exact Boundary Transaction slot items admitted by the source and orientation

AttestationDependency
  one Gate-record item

GateDeliveryFactorPlan
  one exact Gate-delivery-support item
```

For ordinary `ProjectionSourcePlan`, the above **one projection item**
listing remains an upper bound, not mandatory carriage and not a new
`CarriageItem_P` constructor. Its direct keyed incidence can be present with
empty carriage. Any nonempty carriage must satisfy the otherwise applicable
exact typing and source/visibility permissions; the PSP key does not grant
those permissions. No bound input, non-input source reference or selected
projection alone proves runtime availability or admits an `ExecIn_a` read.

A `BoundaryInput` emitted specifically from a side-local Gate evaluation support
role into `bnd_R(b)` carries **no** capability or authority item. It records the
transaction prerequisite that the already-local retained Gate authority footprint
remains the support for the accepted evaluation. Ordinary presenting carrier
`BoundaryInput` edges may still carry exactly the transfer item licensed by the
Boundary Transaction contract.

The following kinds are non-carrying:

```text
ControlDependency
CommitDependency
StructuralContainment
JournalOrder
```

A `ControlDependency` may therefore order children whose ordinary control
frontiers lie in distinct realized domains. Such an edge represents readiness,
causal order, and where applicable failure ancestry; it does not carry a
resource, capability, evidence item, projection, or Semantic View, does not
create `DC`, and cannot substitute for required Gate support. A present
`CommitDependency` has the same non-carrying restriction.

Carriage-kind listings above give **upper bounds on admissible item types**,
not obligations to carry a nonempty item. In particular, the six mandatory
ordinary incidence kinds `CapabilityAvailability`, `AuthorityUse`,
`EvidenceAvailability`, `FailureSupportPlan`, `AuxiliaryPlan` and
`CapabilityProvenancePlan` may have empty carriage on every representing edge.
The mandatory `CapabilityMutationPlan` (CMP-SINGLE) and `ProjectionSourcePlan`
(PSP-SINGLE) incidences are likewise empty-permitted (§3.5.1).
For these six ordinary kinds, a nonempty
carried item requires its own applicable declared exact carriage license; no
admitted capability match, use-site declaration, evidence binding, failure
class, auxiliary declaration or provenance pair supplies that license merely
by existing. A refined
route may not synthesize extra carriage by splitting an incidence into edges.
An independently admitted authority-derived value in `ExecIn_a` requires a
separately declared execution-input/dataflow treatment and cannot be inferred
from a `CapabilityAvailability` or `AuthorityUse` incidence; likewise an
evidence-derived value cannot be inferred from an `EvidenceAvailability`
incidence. Classification of all `ExecIn_a` source classes remains the open S20
`ExecSourceOK` Research question.

No edge kind creates observer-relative visibility. In particular:

```text
PlannedResourceSupply carries the consumer's input view as a planned label and
  asserts neither that the content exists at Layer R nor that any observer may
  read it;
EvidenceAvailability represents evidence support and grants no authority;
ProjectionSourcePlan supports one exact declaration-keyed planned source
  relation, not an execution read, actual availability, a projection payload,
  a new source artifact or delivery;
LocalDeliverySupportPlan supports a possible delivery commitment and creates no
  availability;
AttestationDependency supports possible record production and does not deliver
  that record to an undeclared recipient;
GateDeliveryFactorPlan supports a possible Gate DeliveryCommitment and creates
  no availability, artifact, authority, or committed delivery;
BoundaryOutput represents planned carrier or body-entry support and does not by
  itself establish destination availability.
```

Where the admitted Relocate transfer slot prescribes a carriage item, the
Gate-owned receiving and conditional body-entry `BoundaryOutput` edges copy
one exact slot identity and item under the one selected `P_K`. The Action's
separate `ResourceAvailability` edge instead carries its own required `ResView`.
Adjacency does not assert equality of these distinct views, and planned graph
incidences are not additional semantic relocation effects.

### 3.5.1 Exact-carriage formation ledger

This ledger is a **routing table**, not a new item constructor or blanket carriage license. For each actual carried incidence, the selected `P_R` types the actual item/semantic view, its edge kind supplies an **upper bound**, and the *source* below supplies the exact authorization. “Conditional” means only when separately licensed; “contract-owned” means the exact existing admitted contract itself owns the required planned item. A missing license is rejection, not automatic emptying of a mandatory item.

| Edge kind/family | Emission and carriage status | Exact existing source of item/authorization |
|---|---|---|
| `ResourceAvailability` | Required incidence; **required** input-view item `ResView_{P_R}(T_x)` | Action occurrence input role and its ActionSpec input view (Action Occurrence Realization §3); typed at admission by V3 |
| `PlannedResourceOutput` | Required incidence; nonempty only when contract-licensed; no license is defined in current Core (future Core license design, formerly SQ11; separate item if proposed) | Action occurrence output role; no future value at R |
| `ResourceVersionPlan` | Planned relation; nonempty only when exact source-licensed; no license is defined in current Core (future Core license design, formerly SQ11; separate item if proposed) | Action resource version plan with named occurrence identities |
| `ResourceDerivationPlan` | Planned relation; **required** item: the input view `ResView_{P_R}` of the derivation's source input (OC-2); a typed derivation-fact item is a future license design (future Core license design, formerly SQ11; separate item if proposed) | Action derivation-plan incidence `(i,τ,o)` (Action Occurrence Realization §6); typed at admission by V3 |
| `CapabilityAvailability`, ordinary `AuthorityUse` | Required incidence; **empty permitted** | Separate declared authority/data carriage license, not mere matching or use site |
| Gate-side `CapabilityAvailability`, `AuthorityUse` (Boundary Transaction Realization §2.1) | Required incidence into the side-local evaluation support role; **empty permitted**; no license constructor in current Core | Retained Gate authority footprint; a carried item needs a separate exact license (future Core license design, formerly SQ11; Gate-side S28) |
| `CapabilityProvenancePlan` | CPP-SINGLE required incidence; **empty permitted** | Separately licensed provenance/authority item, not `Prov_m` alone |
| `EvidenceAvailability`, `FailureSupportPlan`, `AuxiliaryPlan` | Required keyed incidences; **empty permitted** | Separately exact source license restricted to declared binding/class/plan metadata, never payload |
| `CapabilityMutationPlan` | CMP-SINGLE; optional actual carriage | `AuthMutPlan` envelope and exact admitted item license; edge existence not permission |
| `ProjectionSourcePlan` | PSP-SINGLE+ROLE; **empty permitted** | Exact projection-source declaration and separate item license; no inferred read |
| `LocalDeliverySupportPlan` | Direct planned incidence; required declared support item for the ordinary local-delivery contract, with view `ItemView_{P_R}(LocalDeliverySupport, destschema_a(π,δ), classification of π)` typed at admission by V2; the item's full declared field vector is checked for fidelity (Typed Semantic Carriage §1.2) | `LocalDeliveryRef(τ,π,δ)` and F-WF8a/14 with `LCSRoleKey`; no delivery committed at R |
| `PlannedResourceSupply` | **Required exact planned consumer input-view label** `ResView_{P_R}(T_x)`, typed at admission by the consumer's V3 | Consumer prospective source slot, producer-output reference and declared input view; future content absent at R |
| `BoundaryInput`, `BoundaryOutput`, `BoundaryPayload` | Source-and-orientation conditional; side-local support-only BoundaryInput carries **no authority item** | One admitted Boundary Transaction slot; exact presenting/receiving and transfer contract; item typed at admission by `G1` |
| `AttestationDependency` | Exact Gate record item only if required by the admitted record plan | Gate record/attestation plan and bounded record schema; item typed at admission by `G1` |
| `GateDeliveryFactorPlan` | Exact compact Gate-delivery support item under its admitted plan | One `GateDeliveryPlanSet_b` entry and realized factor; item typed at admission by `G1`; its one item view is the `ItemView` descriptor, while exact admitted source and receiving views and declared steps are F-resident **reference fields**, not carriage views or new disclosure permissions (BTR §7, O3-A) |
| `ControlDependency`, `CommitDependency`, `StructuralContainment`, `JournalOrder` | **Always non-carrying** | No carrier license exists |

Every **required** item of this ledger is typed at admission by the static realizability typing `RTypeOK` (Canonical Lifting Fold §3.1), so a validly admitted result never reaches a missing-type rejection (Canonical Realization §1, Lemma CR-TYPE). Current Core defines no constructor for the separate exact carriage licenses of the empty-permitted or license-conditional kinds; the canonical realizer therefore emits no item on them, and their license constructors are a future design (future Core license design, formerly SQ11; separate item if proposed). This ledger **does not** classify currently reserved or otherwise source-dependent edge cases as always populated. `CarriageChecked(F,P_R,w_F)` applies the actual source and kind contract, including the exact no-item rule where applicable. A kind/type upper bound never manufactures a source authorization. The identity of `P_R` is inherited from admission and retained by `RTypingCert`; the ledger is not a free-floating `DeclLicense` boolean. Gate commitments, future payload availability, Base eligibility and observer access remain downstream.


## 4. Dependency projection

```text
E_dep = { e | Dep(e) }
F_dep = (N, E_dep).
```

`F_dep` supplies the explicit prerequisite graph for Layer E.

Dependency readiness may require additional semantic-state conditions. It may
not ignore `F_dep`.

For distinct executable groups, an edge in `E_dep` contributes an immediate
quotient prerequisite exactly when its endpoints belong to those distinct
groups. Same-group dependency edges contribute only intra-group order.

Define the **control-order projection**:

```text
E_ctl = { e in E_dep | kind(e) in {ControlDependency, CommitDependency} }
F_ctl = (N,E_ctl).
```

Every edge in `E_ctl` is non-carrying. `F_ctl` records represented constructor or
quotient order that is not, merely by crossing loci or realized domains, a
Boundary Transaction or carrier path.

## 5. Internal semantic projection

Kind-level `Internal(e)` is necessary but insufficient for membership in the
internal projection.

By [Internal Semantic Projection](internal-semantic-projection.md):

```text
E_int = {
  e ∈ E_dep
  |
  Internal(e)
  and tail(e), head(e) ∈ N_ord
  and loc_R(tail(e)) = loc_R(head(e))
}.
```

For a **well-formed current-Core** FlowGraph, F-WF15 strengthens this generic
projection definition: every edge classified `Internal` has ordinary singleton-
locus endpoints at the same locus, hence belongs to `E_int`. In particular,
Gate-side `CapabilityAvailability` and `AuthorityUse` terminate at the side-local
Gate evaluation support role rather than a two-locus support node.

## 6. Boundary projection

```text
E_boundary = { e | Dep(e) and Boundary(e) }.
```

Every boundary edge belongs to one Boundary Transaction source and satisfies the
boundary factorization rules of [Boundary Transaction Realization](boundary-transaction-realization.md) and
[FlowGraph Well-Formedness](flowgraph-well-formedness.md).

For the current recognized kinds, a boundary relation is grounded in one
Boundary Transaction. Side-local Gate evaluation support roles connect to
`bnd_R(b)` by non-carrying `BoundaryInput` prerequisites. Presenting-to-receiving
carrier routes factor through `bnd_R(b)`. `GateDeliveryFactorPlan` is rooted at
`bnd_R(b)` and terminates at a boundary-spanning support role whose locus
footprint contains both Gate loci; canonical realization gives that support role
no outgoing dependency edge. It is a compressed transaction-local support
factor, not a second presenting-to-receiving crossing and not a direct ordinary
cross-domain carrier edge.

No direct ordinary carrier or boundary bypass edge is valid. A non-carrying
`ControlDependency` or grounded `CommitDependency` is not a boundary bypass
merely because its endpoints or represented groups lie in distinct realized
domains.

## 7. Structural, journal, and information projections

```text
E_struct  = { e | Struct(e) }
E_journal = { e | Journal(e) }
E_info    = { e | Carry_F(e) ≠ ∅ }.
```

By [Typed Semantic Carriage](typed-semantic-carriage.md):

```text
E_info ⊆ E_dep.
```

The inclusion is proper. A constructor-emitted `ControlDependency` is a semantic
dependency with empty carriage. A reserved `CommitDependency`, when present,
is likewise non-carrying.

Structural and journal reachability is representation. It does not create
execution causality or information flow.

## 8. No unclassified default and extension protocol

Every edge constructor assigns every classifier explicitly. No default applies.

A later extension defining or beginning to emit a new kind must state:

```text
the admitted source object;
endpoint kinds and orientation;
origin witness;
commit-group relation;
readiness and failure-ancestry effects;
exact carriage vocabulary;
Internal or Boundary classification;
interaction with boundary factorization and F_dep acyclicity;
constructor and validation obligations;
dependent theory notes whose statements or proofs change.
```

It must then re-establish [Canonical Realization Uniqueness](canonical-realization-uniqueness.md),
[FlowGraph Well-Formedness](flowgraph-well-formedness.md), and every affected path-factorization result.

`GateDeliveryFactorPlan` is the sole Gate-delivery-specific edge kind ratified
by this version. A separate source-slot-to-support edge is not recognized. The
exact source is checked against the realized record or contained projection and
retained in the typed support carrier; that correspondence does not license a
second graph dependency.

## 9. Planned relation discipline

`ResourceVersionPlan`, `ResourceDerivationPlan`, and
`CapabilityProvenancePlan` represent admitted future semantic relations.
For an ordinary `AuthMut` declaration, the last kind represents the
exact admitted output-to-source provenance pair selected in ActionSpec §12
and keyed by Realization Footprint §2.4. On successful commitment the
corresponding `DARoleKey(τ,m,j)` publication owns the committed provenance
relation; a CPP plan edge never directly publishes it. The edge may carry
nothing, and any nonempty carriage requires a separate exact license.

`LocalDeliverySupportPlan` represents admitted future support for an ordinary
local DeliveryCommitment. For each admitted local delivery subdeclaration
`(tau,pi,delta)`, [Action Occurrence Realization](action-occurrence-realization.md) emits exactly one such edge
from the source projection-plan role to one same-occurrence support role. The
edge and support role carry the exact local-delivery-support item fixed by that
subdeclaration.

`GateDeliveryFactorPlan` represents admitted future transaction-local support
for a Gate DeliveryCommitment.

They become committed facts or support only when the containing group succeeds.
A committed support relation is not itself a DeliveryCommitment, and a
DeliveryCommitment is not availability.

## 10. Causal order

When `F_dep` is acyclic, define:

```text
u ≺_F v
iff
there is a nonempty directed path from u to v in F_dep.
```

Journal and structural reachability do not enter `≺_F` unless separately backed
by dependency edges.

---

**Declared prerequisites**

[Authority Conservation](authority-conservation.md) · [Event-Labelled Resource Derivation](event-labelled-resource-derivation.md) · [FlowGraph Node Families](flowgraph-node-families.md) · [Pattern Grammar](pattern-grammar.md) · [Typed Semantic Carriage](typed-semantic-carriage.md)

**Used as a prerequisite by**

[Action Occurrence Realization](action-occurrence-realization.md) · [Canonical Realization](canonical-realization.md) · [FlowGraph](flowgraph.md) · [Gate-Cut Separation](gate-cut-separation.md) · [Gate-Mediated Path Factorization](gate-mediated-path-factorization.md) · [Internal Semantic Projection](internal-semantic-projection.md) · [Ordinary Footprint Domain Connectivity](ordinary-footprint-domain-connectivity.md) · [Planned Supply Order Redundancy](planned-supply-order-redundancy.md) · [Reference Realization Existence](reference-realization-existence.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
