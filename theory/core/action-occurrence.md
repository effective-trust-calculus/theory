[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Action Occurrence

## 1. Purpose

An admitted Atom needs a dynamic semantic identity that is distinct from:

```text
the reusable ActionSpec schema
the closed action application
the static Atom position
resource and capability identifiers
future FlowGraph node identifiers
```

That identity is an **Action Occurrence**.

## 2. Dynamic identifier

An ActionOccurrenceId is a fresh typed identifier:

```text
τ : ActionOccurrenceId
```

within one admission/execution episode.

It is not:

```text
a ResourceId
a capability-token id
a Pattern position
a Gate identity
an observation artifact
a FlowGraph NodeId
an implementation thread id
```

It grants no authority and discloses no private content.

## 3. Source and locus

Every action occurrence has exactly one static source Atom position and one
ordinary locus:

```text
src(τ) = p
loc(τ) = λ
```

The same static Atom position may receive different occurrence identifiers in
different episodes or bounded unfoldings.

One occurrence has only one static source.

## 4. Creation by admission

A rejected Atom creates no successful occurrence.

A successfully admitted Atom creates exactly one admitted occurrence contract:

```text
OccContract(τ)
```

The contract is the fixed admitted result of Layer K admission. It is not the
completed semantic effect of the action.

## 5. Admitted occurrence contract

The admitted contract contains at least:

```text
τ
src(τ)
loc(τ)
the closed ActionSpec application c
bound input binding family I_τ, each entry Current(ρ) or, for a prospective
  slot, Planned(ρ; τ_p, y)
input disposition map disp_τ
planned output binding family O^plan_τ
planned version-successor family V^plan_τ
planned derivation fragment D^plan_τ
the selected capability match μ_τ
the exclusive reservation footprint Foot_cap(τ)
the instantiated failure authority-rule family FailAuthRule_τ
the evidence-use map U_τ, one recorded binding per evidence-use slot (§9)
planned authority mutations AuthMut^plan_τ
planned projection artifacts Proj^plan_τ
planned auxiliary records Aux^plan_τ
```

Every family is finite. Admission instantiates the primary declaration families
itemwise:

```text
AuthMutPlanRef(tau,m) := (tau,m)
ProjPlanRef(tau,pi)    := (tau,pi)

AuthMut^plan_tau
  = < AuthMutPlan(tau,m) | m in AuthMut_a >

Proj^plan_tau
  = < ProjPlan(tau,pi) | pi in Proj_a >.
```

`AuthMutPlan(tau,m)` preserves the exact declaration `m`, its matched transforming-source tokens and successful source dispositions, the finite nonempty planned output-capability family `AuthOut^plan_tau(m)` indexed by `Index(AuthOut_a(m))`, with one reserved fresh output `CapId` per schema position, the declaration-fixed domination pairing instantiated as `j -> mu_tau(dom_m(j))`, the output/provenance contract, and its structural `AuthMutPlanRef(tau,m)`. Because the occurrence match is injective, pairwise-disjoint `TransformSrcSlots` yield pairwise-disjoint selected transforming-source token families. `ProjPlan(tau,pi)` preserves
the exact declaration `pi`, bound source, projection contract, authority-role
restriction, classification/recipient contract, any local-delivery
subdeclarations, its one reserved Observation identity `ProjObsIdPlan_tau(pi)`,
and `ProjPlanRef(tau,pi)`.

For every `pi in Proj_a`, admission forms exactly one typed prospective identity
claim for the projection artifact:

```text
ProjObsIdPlan_tau(pi) : FreshClaim[ObservationId]
key(ProjObsIdPlan_tau(pi)) = (tau, ProjPlanRef(tau,pi), ObservationId)
```

It is a fresh planned identity of the Action contract, and therefore one
`KLedger.FreshClaims` entry induced by `ActionContract(tau)`. Its key is
structural and is never published. Its supplied value becomes the committed
`ObservationId` of the projection artifact only on Success, through the one
publication role `PORoleKey(tau,pi)` ([Commit Contract Event Schema](commit-contract-event-schema.md) §3); the
claim is typed support of that role, not part of its key. The claim is the same
object whether `tau` commits in an Independent group or is contained in an Atomic
Boundary Transaction. It is not one of the transaction's Gate-native prospective
identities, and it is distinct from the projection's `ProjPlanRef(tau,pi)`, from
every `LocalDeliveryRef(tau,pi,delta)` and from the event identity
`(q,PORoleKey(tau,pi))`. Missing or multiply formed supply is an admission
failure of the occurrence.

For every index `delta in LocalDel_a(pi)` of the local delivery subdeclaration
family of `pi` ([ActionSpec Semantic Contract](actionspec-semantic-contract.md) §13), `ProjPlan(tau,pi)`
retains that subdeclaration under the structural plan reference

```text
LocalDeliveryRef(tau,pi,delta) := (tau,pi,delta)

LDDecl(tau) = { LocalDeliveryRef(tau,pi,delta) | pi in Proj_a, delta in LocalDel_a(pi) }.
```

Two subdeclarations of one `pi` with identical content have distinct indices
and therefore distinct references. `LocalDeliveryRef(tau,pi,delta)` is a plan
reference like `ProjPlanRef(tau,pi)`. It is distinct from the kind-tagged
footprint item key `LocalDelivery(tau,pi,delta)` by which realization exposes
the support role, although both are built from the same triple, as is the
structural key of that role and its edge. `LDDecl(tau)` is empty when the
selected profile supplies no local delivery declaration language.

These references are structural proof/contract identities local to the occurrence.
They are not new root identifiers, capabilities, Observation Artifacts, or Base
facts and are not thereby observer-visible.

For the auxiliary family, admission instantiates exactly one plan for every
`z in Aux_a`:

```text
Aux^plan_tau
  = < AuxPlan(tau,z) | z in Aux_a >.
```

No additional primary-declaration or auxiliary plan may be introduced downstream.

**Fresh-draw exhaustiveness.** The list above is the minimal content of the
contract; it does not authorize any further fresh allocation. In current Core,
for each admitted Action occurrence (Independent or contained), its own
contract draws from the frame's typed fresh-name supply exactly:

```text
τ                              one per admitted Atom (§§2–4),
                                 at its scoped structural Atom origin
fresh output ResourceId        one per Fresh output slot y, keyed (τ, y)  (§6)
output CapId                   one per schema position j of AuthOut_a(m),
                                 keyed (τ, m, j)
ProjObsIdPlan_τ(π)             one per π ∈ Proj_a, keyed as above
LocalDeliveryIdClaim_τ(π,δ)    one per LocalDeliveryRef(τ,π,δ)
                                 (Local delivery identity claims)
```

Every other reference of this note (`AuthMutPlanRef`, `ProjPlanRef`,
`LocalDeliveryRef`, `AuxRef`, evidence-use references, the reservation
reference of §8) is structural or reused and allocates nothing; a Preserve
revision is determined. The census counts distinct introducing origins, not
occurrences of references to their supplied values. For this count an origin
has its identifier sort and declaration-family tag, the introducing episode
and Pattern namespace and Atom position (for `τ`), or that occurrence's scoped
origin and its exact declaration indices (for its other draws). The existing
claim-key representations above are unchanged. Two distinct retained
introductions of the same sort require distinct supplied identifiers. Each
retained introduction reserves its supplied identifier against collision in the
staged fresh-name discipline. A later source extension that adds a draw family
must explicitly revise the exhaustive census and own the new typed supply and
collision rule. Declaring a key is not by itself authority to add a draw.

**Name allocation.** Each ordinary introducing position uses the declared typed
supply subject to unavailable names, established claims, and its applicable
source-owned allocation rules. A canonical rule may designate one literal
representative after semantic selection. Distinguish such designation from a
restriction on whether a compatible assignment exists. Exhaustiveness fixes
the positions that need names. It does not determine every position's eligible
subset or discharge joint assignment existence. The transaction frame and
its existing reservations continue to govern contained occurrences.

## 6. Planned output occurrence

A planned output occurrence identifies the typed resource occurrence that will be
realized if the action completes successfully.

For a Fresh output `y`, admission allocates exactly one fresh ResourceId into the
contract, keyed `(τ, y)`.
The identity is reserved against collision but is not yet a live registered
resource.

For a Preserve output, the planned occurrence is the exact next revision of the
bound input identity.

Planning an output does not add it to the resource registry or live set.

## 7. Planned derivation

The planned derivation fragment instantiates the ActionSpec relation:

```text
D^plan_τ = {
  (β_in(x), τ, β_out^plan(y))
  |
  (x,y) ∈ Rel_a
}
```

It is fixed by the admitted contract.

For a prospective slot ([ActionSpec Semantic Contract](actionspec-semantic-contract.md) §5.1), `β_in(x)` in
`D^plan_τ` denotes the anchor `ρ` of `Planned(ρ; τ_p, y)`. That incidence is
conditional. It becomes `D_res` only if both `τ_p` and `τ` commit Success; then
`ρ` is the committed input, with no rematching.

It becomes semantic derivation `D_res` only if the corresponding output effects
successfully commit.

A failed or aborted occurrence must not leave derivation incidences pointing to
outputs that never existed.

## 8. Capability reservation footprint and failure authority rule

```text
Foot_cap(τ) = image(μ_τ)
```

is reserved exclusively for the occurrence.

For each declared failure class `c in Fail_a` and requirement slot `q in Req_a`,
the admitted occurrence fixes the **occurrence failure authority rule**:

```text
FailAuthRule_τ(c, μ_τ(q))
  := FailAuthRule_a(c)(q).
```

Thus the static failure authority rule is instantiated on the exact dynamic token
identity selected at admission. No Layer R representation, executor, failure
payload, or scheduler may choose another failure authority rule for the same
occurrence and failure class. Instantiating the rule does not spend or release
anything; it records a terminal obligation on an outstanding reservation.

Reservation is admission state, not a primary authority mutation.

**Ordinary reservation reference.** For the Action-owned reservation footprint
of an ordinary occurrence (including one contained in an Atomic transaction),
the reservation of a token `κ ∈ Foot_cap(τ)` is identified structurally, in that
occurrence's episode scope, by

```text
ResvRef(τ, κ) := (τ, κ),
```

formed from the occurrence and its footprint. Under a typed correspondence it
transports to `(ι τ, ι κ)` within the corresponding episode scope. Across
episodes use the scoped reference `(η, ResvRef(τ, κ))`, transporting `η` when
the comparison permits it. No globally fresh unscoped `τ` is assumed and no
new supply draw is required. The outstanding reference is unique in scope
because `Foot_cap(τ) = image(μ_τ)` and a live token has at most one outstanding
reservation ([Linear Use Discipline](linear-use-discipline.md) §2). An Action-owned `reservation_id`
in [Linear Use Discipline](linear-use-discipline.md), [Capability Token](capability-token.md) or [Unique Ownership](unique-ownership.md)
denotes this reference. Gate-owned authority reservations and transaction-owned
capability transfer claims are outside this clause; containment of an Action
in an Atomic group does not change ownership of its own footprint.

No token in the footprint may authorize another independent occurrence while the
reservation remains outstanding.

## 9. Evidence-use references

`U_τ` is the occurrence's **evidence-use map**. It records the declared evidence
artifacts actually used to discharge non-authority predicates, indexed by the
evidence-use slots of the closed ActionSpec application:

```text
U_τ = < EvidUse_τ(u) | u in Evid_a >
```

`EvidUse_τ(u)` is the evidence use recorded at slot `u` by the canonical
selection of [Canonical Lifting Fold](canonical-lifting-fold.md) §3 steps 9–10. Its shape is the
`EvidenceUse` binding from slot `u` to artifact `e` fixed by
[Declared Admission Evidence Support](declared-admission-evidence-support.md) §10, recorded only when the support and
predicate judgments of that note's §4 held in the fixed admission frame.

The slot is part of the evidence use's identity. Two slots may bind the same
artifact. They remain two evidence uses, distinguished by `u`. Artifact identity
alone does not identify an evidence use.

Every slot of `Evid_a` carries a recorded use in an admitted contract.
[Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) requires every declared non-authority
precondition for full admission, and [ActionSpec Semantic Contract](actionspec-semantic-contract.md) §11 selects
an artifact `e` at slot `u` only when `Pred_u` succeeds on `e`. A predicate's
positive or non-positive polarity fixes how it behaves under added evidence
([Positive Evidence Stability](positive-evidence-stability.md)). It does not make a recorded use optional.

This section fixes the indexing of the map. It does not restate the predicate
semantics, polarity, or support rules that determine a selection; those remain
owned by [ActionSpec Semantic Contract](actionspec-semantic-contract.md) §11 and
[Declared Admission Evidence Support](declared-admission-evidence-support.md).

Evidence-use references:

```text
are not capabilities
are not resource inputs merely by being cited
are not automatically new observations
must preserve slot identity, artifact identity, origin, source or import
  reference, and snapshot
```

The ordinary map remains part of the Action contract. It is not reclassified as
the Gate-specific `EvidenceUses` ledger relation of [Staged Admission Ledger](staged-admission-ledger.md)
§8, whose Gate counterpart is the exact `EvidenceUseMap_ε̂` of
[Gate Evaluation Occurrence](gate-evaluation-occurrence.md).

## 10. Planned auxiliary records

For each auxiliary declaration `z in Aux_a`, admission preserves the exact
static record shape in one plan:

```text
AuxPlan(tau,z) = (
  AuxRef(tau,z),
  RecordSchema_z,
  RecordClass_z,
  AuxPayloadRole_z : PayloadSchema_z,
  loc(tau),
  static_metadata_z
).
```

The dynamic record reference is structural:

```text
AuxRef(tau,z) := (tau,z).
```

Layer K does not execute `Sem_a` and therefore does not supply the successful
payload value. Planning an auxiliary record does not publish the record or make
its payload observable.

## 11. Occurrence states

At minimum, an occurrence may pass through:

```text
Admitted
Realized
Completed
Failed
Aborted
```

The exact downstream state machine is defined with realization and execution.

This definition fixes only the semantic boundaries:

```text
Admitted:
  plan and reservations exist; primary effects do not

Completed:
  declared successful effects have committed

Failed:
  a declared semantic failure has committed without pretending success

Aborted:
  no semantic completion committed; staged reservations and names are released
  according to their typed policy
```

## 12. Completion

A successful completion realizes exactly the admitted successful-effect shape:

```text
resource dispositions
planned output occurrences
version succession
resource derivation
exactly one committed primary-authority mutation contribution for every planned output capability in every
  AuthMutPlan(tau,m)
exactly one committed classified projection artifact for every
  ProjPlan(tau,pi)
exactly one committed auxiliary record for every AuxPlan(tau,z)
exactly one committed local carriage-support anchor and exactly one DeliveryCommitment for every
  LocalDeliveryRef(tau,pi,delta) in LDDecl(tau)
capability reservation disposition
```

Every committed DA contribution retains, as proof-relevant lifecycle incidence,
its exact `AuthMutPlanRef(tau,m)`. The unique committed PO artifact for `ProjPlan(tau,pi)` has as its
`ObservationId` the supplied value of `ProjObsIdPlan_tau(pi)`, and retains the exact
`ProjPlanRef(tau,pi)` as lifecycle incidence distinct from the artifact's generic
Observation `origin`, which may remain `tau`. The incidence is not itself an
observer-visible artifact field.

For each declaration the committed DA fiber is indexed exactly by the fixed schema positions `Index(AuthOut_a(m))`, each carrying its reserved fresh output capability as typed support; source dispositions remain part of the same transformation envelope and do not create extra DA contribution identities. The committed DA family is the disjoint union of these declaration-owned output-anchored authority contribution families, and the committed PO family is the disjoint union of the
declaration-owned projection-artifact families. Hence no admitted `AuthMutPlan`
or `ProjPlan` is outcome-null on Success.

Each committed local DeliveryCommitment carries its `LocalDeliveryRef(tau,pi,delta)`
as its contract reference, cites the support anchor committed for that same
reference, and carries the fields that subdeclaration declares. The publishing
roles and the field correspondence are fixed by [Commit Contract Event Schema](commit-contract-event-schema.md)
§3.

For each `z`, the committed record preserves `AuxRef(tau,z)`, record schema,
class, locus, and static metadata, and places exactly the successful payload
returned by `Sem_a` into the distinguished
`AuxPayloadRole_z : PayloadSchema_z` field of `RecordSchema_z`. No undeclared
auxiliary record may be published.

The exhaustive commit-time publication envelope, including the exact carriage
and delivery obligations belonging to the occurrence, is fixed by `Theta(q)` and
[Semantic Commit Step](semantic-commit-step.md). This section may not be read as a narrower alternative
commit contract.

Completion may not introduce a primary effect or auxiliary record absent from
the admitted contract.

## 13. Failure and abort

A declared semantic failure is not the same as pre-commit abort.

When an ordinary occurrence `τ` owns the executable group's terminal outcome and
that group commits `DeclaredFailure(c)`, each authority reservation in
`Foot_cap(τ)` follows exactly `FailAuthRule_τ(c)`: entries declared `Spend` become
`Spent`, while entries declared `Release` return to `Available`, all under
[Linear Use Discipline](linear-use-discipline.md). This rule is already fixed by the admitted
ActionSpec and selected requirement-slot assignment; downstream execution
instantiates and applies it but does not choose it.

Atomic enclosure changes commit granularity, not the declared semantics of the
contained occurrence. A contained occurrence does not publish an independent
terminal status. If the enclosing atomic contract records that the contained
private evaluation produced `DeclaredFailure(c)`, the enclosing direct-failure
contract must preserve `FailAuthRule_τ(c)` on that occurrence's authority
reservations. If the enclosing transaction fails without `τ` contributing a
contained declared failure, `τ` obtained no committed terminal outcome of its
own and its still-outstanding authority reservations follow the enclosing
non-success release rule. The exact source-preserving atomic coherence law is
owned by the downstream atomic commit contract.

All other still-outstanding ordinary staging claims whose successful effect did
not commit — including resource claims and unpublished fresh-name claims — are
released by the fixed direct-failure claim finalization in Layer E. In
particular every `ProjObsIdPlan_tau(pi)` is released, and no projection
`ObservationId` is published.

Neither failure nor abort may publish successful resource outputs, derivation,
authority mutations, projections, local carriage-support anchors or
DeliveryCommitments for `LDDecl(tau)`, or auxiliary records from `Aux^plan_tau`. A
semantic failure record belongs to the declared failure contract rather than being
retroactively reclassified as an auxiliary success record.

## 14. Coherence, not one-node identity

One Action Occurrence is one coherent semantic origin.

It does not follow that:

```text
one occurrence = one future FlowGraph node
one occurrence = one implementation call
one occurrence = one whole-execution transaction
```

A future realization may use one primary witness and several typed satellite
records, provided every representation preserves origin `τ`.

## 15. Admission atomicity

Atom admission is all-or-nothing over the occurrence contract:

```text
rejection:
  no τ and no outstanding occurrence reservation

admission:
  one τ and the complete finite admitted contract
```

There is no valid admission state containing only half of the selected capability
footprint or only some planned output declarations.

## 16. Extensional identity

Two procedures may allocate different raw fresh identifiers while producing
extensionally equivalent occurrence contracts.

The typed correspondence must preserve:

```text
source position and locus
input bindings and dispositions
planned output identity policies and revisions
requirement-slot assignments
reservation roles
planned derivation incidence
planned authority provenance
planned projection roles
local-delivery subdeclaration indices, admitted fields, and LocalDeliveryRef correspondence
evidence-use slots and their recorded evidence-use bindings
auxiliary slot identities, record schemas, payload roles, and AuxRef correspondence
```

Ordinary alpha-renaming cannot fuse or split occurrences.

## Local delivery identity claims

For each retained `LocalDeliveryRef(tau,pi,delta)`, admission forms exactly one
`LocalDeliveryIdClaim_tau(pi,delta) : FreshClaim[DeliveryId]`, keyed by
`(tau,pi,delta,DeliveryId)`, with one supplied DeliveryId value. Formation uses
the existing canonical typed fresh-name supply and canonical declaration order.
The supplied value is fresh against committed identities and all retained
claims of that sort. Missing or duplicate supply fails the occurrence probe.
The claim is retained in the complete occurrence contract and induced exactly
once in `KLedger.FreshClaims`.

This same claim is carried unchanged through realization into the exact staged
footprint of the executable group containing the occurrence, whether Independent
or Atomic. Its sole Success consumer is `LDRoleKey(tau,pi,delta)`, which publishes
its supplied value as `DeliveryId(d)`. The support-anchor role does not consume
it. Direct failure and blocked noncommit release it under Realized Execution Problem §2.4. Discarded
admission probes restore the incoming staged ledger without publication or
semantic history for this local delivery identity claim. Issued Gate evaluation
names remain excluded for the episode. The claim is occurrence-owned and is
outside the Gate-native `GateProspectiveIds(b)` family.

---

**Declared prerequisites**

[ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Admission Determinism](admission-determinism.md) · [Atom](atom.md) · [Declared Admission Evidence Support](declared-admission-evidence-support.md) · [Event-Labelled Resource Derivation](event-labelled-resource-derivation.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Linear Use Discipline](linear-use-discipline.md) · [Locus](locus.md)

**Used as a prerequisite by**

[Action Occurrence Realization](action-occurrence-realization.md) · [Admitted Pattern Structure](admitted-pattern-structure.md) · [Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Commit Contract Event Schema](commit-contract-event-schema.md) · [Consume Adequacy](consume-adequacy.md) · [Create Adequacy](create-adequacy.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [FlowGraph Node Families](flowgraph-node-families.md) · [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) · [Generator Coordinate and Generator Instance](generator-coordinate-and-generator-instance.md) · [Layer E Fresh-Identity Support Stability](layer-e-fresh-identity-support-stability.md) · [Lineage Contribution Exhaustion](lineage-contribution-exhaustion.md) · [Local Delivery Declaration Fiber](local-delivery-declaration-fiber.md) · [Observation Artifact](observation-artifact.md) · [Observe Adequacy](observe-adequacy.md) · [Primary Declaration Lifecycle](primary-declaration-lifecycle.md) · [Primary Effect Projection](primary-effect-projection.md) · [Realization Footprint](realization-footprint.md) · [Realized Execution Problem](realized-execution-problem.md) · [Sortwise Fresh-Name Eligibility](sortwise-fresh-name-eligibility.md) · [Staged Admission Ledger](staged-admission-ledger.md) · [Structural Observation](structural-observation.md) · [Successful Primary Declaration Nonvoidness](successful-primary-declaration-nonvoidness.md) · [Transform Adequacy](transform-adequacy.md) · [Typed Semantic Carriage](typed-semantic-carriage.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
