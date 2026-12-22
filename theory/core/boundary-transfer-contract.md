[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)


# Boundary Transfer Contract

## 1. Purpose

A Gate must declare what may cross before any witness or verdict is consulted.

The **Boundary Transfer Contract** supplies that finite static declaration.

It prevents a successful Gate verdict from becoming an open-ended permission to
move arbitrary state.

## 2. Endpoints

A boundary transfer contract has one presenting interface and one receiving
interface:

```text
λ⁻ : presenting locus
λ⁺ : receiving locus
λ⁻ ≠ λ⁺
```

The loci are semantic positions, not machines or processes.

The transfer direction is fixed by the directed Gate schema. A reverse crossing requires a separately declared Gate schema whose own `λ⁻`/`λ⁺` interfaces carry the reversed direction. The transfer slot signature has no direction coordinate; no slot within a directed Gate reverses it.

## 3. Transfer slot

A transfer slot is a finite static record:

```text
s = (
  TransferSlotId,
  carrier_type,
  source_role,
  destination_role,
  transfer_mode,
  binding_constraints,
  authority_roles,
  disclosure_class,
  provenance_policy
)
```

The slot identifies a typed role. It is not yet bound to one runtime carrier.

**Qe-F1 static output-entry specification.** For a `T_Cap` slot whose
`transfer_mode = Derive`, the existing static `binding_constraints` field may
carry a finite optional subfamily `CapOutputEntrySpec_g(s,k)` with
`k : CapOutputEntryKind = Derive | Attenuate`. Each subentry fixes a
source-backed output-entry kind, an ordered finite output-position family,
K-typed output-record shapes **without** fresh `CapId` values, exact
source-index role requirements, and terminal-disposition obligations. It is
formed as part of the Gate's declared `Xfer(g)` **before query or private
execution**. A slot carries **at most one output-producing subentry**, of
either kind; under §11 source containment two output-producing entries on one
slot would back two outputs with one source line. Its bound `Src_xfer`,
`Out_xfer`, governing frame and distinct-source injection are exact before the
query (§7) and retained unchanged to envelope closure, where they must still
satisfy §11. A missing or malformed static subentry cannot be recovered from
post-YES outcome data or Layer E.

`CapOutputEntryKind` is an *effect-entry* distinction inside a source-backed
`Derive` transfer contract; `Attenuate` is **not** a new §5 transfer mode.
A `Relocate` slot preserves the existing identity and cannot declare an
output-producing subentry. This subfamily refines the typing of the existing
`binding_constraints` coordinate; the nine-field slot signature is unchanged.
All such output-entry specifications are transported with the typed static
Gate declaration, not sorted or identified by raw fresh-name spelling.

**O1 declared sorts.** The slot field `disclosure_class` is a static `DName` or `⊥`; `provenance_policy` is a declared provenance-policy name, not a value found by inspecting runtime state. The first supported `Deliver`/same-transaction/non-attestation `BoundaryRecord` source has one formed policy `ExactSourceLineage`, requiring the exact closed `RecordPlanRef(b,j)` of the same `b` and same-b crossing lineage. A separate formed policy `ExactHistoricalCrossingLineage` applies to a `Deliver` slot whose exact closed source is a `BoundArtifact` of an independently established historical non-attestation Gate crossing record. Its closure obligation is exact source form, identity and resolution to one established entry; its full source-lineage, typing and permission conditions are checked by the post-YES fold. This policy initially supports the source artifact view at its original producer locus and positive producer-declared portability. These are the supported scope of this tag, not universal requirements of all historical deliveries. Neither policy grants permission to the other source form by analogy; unsupported or omitted policies fail closed within these scopes.

**Qe-F1 ownable provenance-policy reading.** For an ownable `Relocate` or
`Derive` slot, the complete authority source/provenance and terminal
disposition are governed by the exact §7 binding and §11 witness. The slot's
`provenance_policy` is a declared name for that discipline but is not a
separately formed, independently consumed policy in this scope; a bare
policy name is neither a capacity source nor permission to omit the witness.
The formed `Deliver` policy family retains its exact §3.1 meaning, with no
new `Deliver` permission inferred by analogy.

**Relocate resource destination discipline (S20 RS-(E) source successor).** A live
resource Relocate slot's `destination_role` can authorize at most one same-Gate
receiving-side Action input through `TransactionInputRef(g,s)`. Such an input
may have `Borrow` or `Advance` disposition under the existing Action contract;
terminal `Retire` through that Relocate destination role is inadmissible in
current Core. Source identity by itself does not authorize use. This does not
change the lawfulness of unrelated resource retirement or other transfer modes.

### 3.1 Gate Deliver view specification

Each `Deliver` slot, and only such a slot, carries an immutable static
`GateDeliverViewSpec_g(s)` in addition to the nine coordinates of §3:

```text
GateDeliverViewSpec_g(s) = (selector_s, destschema_s, steps_s)
selector_s ∈ { ArtifactView } ⊎ { ContractView(k) | k is source-declared }
destschema_s is a static delivery-schema **name**
steps_s is a finite static sequence of delivery-transform **names**
```

The slot declares the selector, schema name and transform-step names, **not** a runtime value.
`G2` checks schema membership, step authorization and typing under the
immutable admission-selected `P_K` after source closure.
`ContractView(k)` is permitted only when the exact source's production/presentation
contract already declares the reduced view and its immutable typing; it cannot
expose an undeclared raw payload or hidden Gate witness. `ArtifactView` refers
to the exact artifact view belonging to one source Observation, not the view of
a boundary manifest. `PayloadView` is not a current-Core
selector; a slot that would need it has no formed ViewSpec (D12). The destination and Gate direction are still §2/§3 fields, not a second
recipient authorization. The selected `VProfileRef(P_K)` must be fixed by the
Complete Admission Frame. No source-view family `U_s` or independently varying
recipient selector is added for the post-closure check.

This specification restricts a pre-existing `Deliver` authorization. It cannot
create a fourth source form, a production contract, evidence support, authority,
local availability, or a new source binding.

## 4. Carrier types

Every transfer slot names a carrier type already represented in the current ETC
semantic vocabulary.

Examples may include:

```text
resource occurrence reference
capability token
classified projection artifact
bounded structural boundary artifact
```

Terms such as:

```text
proof
handle
opaque output
external fact
```

describe roles or assurance properties. They do not by themselves define a new
untyped carrier ontology.

Untyped ambient bytes are not a transfer slot.

## 5. Transfer modes

The initial transfer-mode vocabulary is:

```text
Relocate:
  the same linearly owned carrier changes owner or local availability locus;
  the source does not retain an independently usable copy.

Deliver:
  a declared non-ownable artifact or bounded view role is eligible for one
  informational boundary delivery toward the receiving locus. The slot does not
  itself create committed support, a DeliveryCommitment, effective delivery, or
  local availability. Source retention and eventual receiving availability are
  governed by the downstream carriage, delivery, visibility, and disclosure laws.

Derive:
  a new receiving-side carrier is produced with explicit provenance from
  declared source carriers; all resource or authority effects must be separately
  typed and conservation-safe.
```

The contract may later refine these modes. It may not silently use one mode while
claiming another. `Attenuate` is a statically formed *capability-output entry
kind* (§3), not a fourth transfer mode. A `Derive` transfer slot can ground
an attenuation output entry only when the explicit `CapOutputEntrySpec_g(s,
Attenuate)` and §11 witness are present.

## 6. Boundary payload shape

A boundary transfer contract is a finite ordered family:

```text
Xfer(g) = <s₁, ..., sₙ>
```

with distinct `TransferSlotId`s.

The empty family is permitted. A Gate may mediate a boundary decision without
carrying a payload.

The slot family is fixed statically. A verdict or private runtime value may bind
payload values to declared slots; it may not change slot count, carrier types,
transfer modes, or destination roles.

## 7. Transfer source binding

During one Gate evaluation, every transfer slot receives a typed **transfer source
binding** in the staged plan:

```text
β_xfer^plan(s)
  ∈ ExactCarrierRef(s) ⊎ PlannedBoundarySourceRole(s).
```

`ExactCarrierRef(s)` names an already represented carrier or a planned carrier
whose exact identity is available at Gate preparation. `PlannedBoundarySourceRole(s)`
names a structurally exact transaction source role whose dynamic semantic identity
can only be closed after the guarded body and boundary-record plans admit. The
latter form is permitted only for `Deliver` and does not itself assert that the
artifact exists, has committed, or is available.

For an ownable capability-token carrier, the binding is exact before query and
also induces one **ownable capability transfer claim** keyed by the Gate
evaluation, transfer slot, and exact carrier reference. The claim is a staging
exclusion only: it does not reserve the token as authority, change owner, change
`Available/Reserved/Spent`, or commit a `DA` effect.

A source binding is valid only when:

```text
the carrier type or planned source-role type matches the slot;
the source role is permitted by the fixed Gate / Pattern structure;
the destination role is valid at λ⁺;
all required authority roles are covered;
every ownable Relocate or Derive source satisfies its pre-query provenance obligations (transaction-root exclusion and boundary derivation witness, including output-to-source provenance and linear source dispositions);
all explicitly author-declared `Cond(g)` conditions are satisfied;
no ownable carrier is duplicated contrary to linearity;
and every Relocate or Derive source that can affect pre-query authority or
  ownership is exact before the query.
```

A `Deliver` source retained only as `PlannedBoundarySourceRole(s)` must be closed
uniquely to an exact admitted source when the Boundary Transaction plan is built.
Failure to close it aborts the Gate probe. The query may not depend on the later
fresh dynamic spelling of that source.

**O2-PQ staging.** For any `Deliver` slot, source-specific classification, disclosure compatibility and source-to-slot provenance matching are checked **after** a retained YES and successful guarded-body admission on the uniquely closed source. This holds for `PlannedBoundarySourceRole` and preparation-bound non-ownable `ExactCarrierRef` (with `TransferSourceSupport` checked by G2), even when static declarations make the answer predictable beforehand. Pre-query Deliver binding checks only formed kind, permitted planned membership and destination role; `ExactCarrierRef` additionally checks exact carrier identity/type. Ownable `Relocate`/`Derive` exactness, capability claims, and provenance remain pre-query. Query issuance and prepared query input cannot depend on post-YES source semantics except through an explicitly declared, well-staged `Cond(g)` or `QuerySpec(g)` input. This is a decision-read restriction, not a ban on carrying static declarations in the prepared contract.

**Exact resource-root exclusivity.** Two independently claimable ownable
Relocate slots cannot bind the same current live resource occurrence in the
same admitted transaction; the source binding and destination role induce one
transaction-root exclusion. A contained input can participate in that root
only via the exact same-Gate `TransactionInputRef(g,s)` route, not via an
otherwise-local direct or historical occurrence reference. This is a staging
claim, not an early relocation effect.



**S29 exact live-resource forward-Relocate preparation.** For a well-formed directed Gate, the resource Relocate mode follows the §10 owner change `λ⁻(g) → λ⁺(g)`. If `s` is an ownable current live **resource-occurrence** Relocate slot with `β_xfer^plan(s)=ExactCarrierRef(ρ_s)`, the presenting-side Gate component must actually bind that source and satisfy the **committed branch** of `ResourceLocal_{A_g^-}(ρ_s,λ⁻(g))` before query. The same source must also satisfy the following incoming-claim exclusion:

```text
ρ_s ∉ dom(ResourceClaims(K_g)),
```

where `K_g` is the **incoming Gate probe ledger**. All the section's other source typing, provenance and linearity checks remain mandatory. `PlannedResourceClaims(K_g)` is not a second check on `ρ_s`: it is indexed by planned occurrences, which cannot be the current live `ρ_s`. Every existing ordinary resource claim excludes the source, including Borrow; the sole route-keyed attributed receiving Action claim can arise only later inside the prepared Gate child probe. No transaction-local receiving overlay is used to establish this presenting-side check.

**Exact staging boundary.** The check sees earlier retained Sequence claims in `K_g`, but not a separate Parallel sibling's future claim: sibling Gate and Atom branches probe from the same pre-Parallel snapshot. A sibling source conflict is still rejected at Parallel selected-family feasibility, potentially **after** the Gate query has issued. This preparation rule does not move `Deliver` source-specific closure, G1/G2 or envelope checks ahead of YES.
## 8. Payload manifest

**Prepared shape versus fully bound manifest.** The immutable transfer slots
and the prepared `β_xfer^plan` determine a finite **prepared manifest shape**
`ManifestShape(g,β_xfer^plan)`. It has exactly one member per positioned
`(GateKey(g),TransferSlotId(s))`, recording the declared transfer mode, the
carrier or source-role sort and, when `β_xfer^plan(s)` is an
`ExactCarrierRef(s)`, that exact source. For a `PlannedBoundarySourceRole(s)`
the member records only the declared role: it contains no `BoundaryTxnPlanId`,
no transaction-plan member reference, no future Observation and no
commitment fact. Forming the shape is not a source-specific post-YES Deliver
check (§7, O2-PQ).

A **fully bound** contract yields the finite **payload manifest**, formed when
the Boundary Transaction plan is built, after the retained YES and successful
guarded-body admission. Binding leaves every member whose source was already
exact at preparation unchanged and replaces each planned source role by its
uniquely closed exact source (§7). It is defined only when every planned
source closes uniquely, and it adds no member, slot or second source choice.
This contract fixes the stage distinction and the sufficiency requirement
below; the exact bound-plan formation, including the form of an entry whose
closed source is a same-transaction structural record, belongs to the
transaction-plan owner.

The manifest records typed carrier identities or opaque references sufficient
to validate the transaction; it need not expose private carrier content.
Presentation of any manifest field is separately authorized by the selected
visibility profile. Neither the prepared shape nor the bound manifest creates
an availability or disclosure permission.

## 9. Transfer is not arbitrary effect execution

The transfer contract governs boundary carriage.

It does not by itself authorize:

```text
resource creation or derivation
capability output not justified by the source-backed conservation law of Authority Conservation §3
classified projection creation
hidden computation
nested Pattern execution
```

See [Authority Conservation](authority-conservation.md).

If the boundary transaction also commits such effects, they must be separately
declared in the transaction envelope and classified by [Primary Effect Projection](primary-effect-projection.md).

## 10. Resource relocation

A live resource identity may cross by `Relocate` without changing revision or
creating a `D_res` incidence.

The primary facts are:

```text
one successful boundary crossing occurred;
the unique owner locus changed from λ⁻ to λ⁺;
the source did not retain an independently live copy.
```

Any content transformation or lifecycle advance is a separate declared local
resource effect.

**Composition with contained Advance.** Relocate changes the identity's unique
owner locus but does not *itself* advance a revision. If the one authorized
contained Action separately declares and successfully commits `Advance` of
`ρ=(r,k)` inside the same Atomic envelope, the final state owns identity `r`
at `λ⁺` with current occurrence `(r,k+1)`. Both the receiving-side contained Action owner clause and the Gate placement
clause assign the **same** owner `λ⁺`, rather
than independently selecting two loci. Only the Action supplies the `V` /
content transition; the Gate does not emit another revision fact. No source copy
remains independently live at `λ⁻`. The revision-free Relocate case continues
to preserve `(r,k)`.

## 11. Capability relocation or derivation

A capability transfer must preserve [Authority Conservation](authority-conservation.md).

`Relocate` moves one token identity between loci. The source transfer claim is exclusive during staging; on successful commit the same live token changes owner according to the transfer contract rather than becoming a second independently usable token.

A bound `Derive` instance is valid only when it carries one finite **boundary capability derivation witness** instantiating [Authority Conservation](authority-conservation.md) §3:

```text
Src_xfer;
Out_xfer;
output-to-source provenance;
linear source dispositions;
one exact governing-frame reference B_t under Authority Conservation §3,
  referenced by the transfer and not authored or narrowed by it;
an injection m : Index(Out_xfer) -> Index(Src_xfer)
  with Out_xfer[i] ⪯env[B_t] Src_xfer[m(i)] for every i;
for every source index in image(m), a successful terminal source disposition that
  removes that old source line from independent post-commit authority use.
```

See [Authority Conservation](authority-conservation.md).

For Qe-F1 a bound output-entry position retains the K-fixed token-record
shape `Out_xfer[i]` **apart from its fresh identity**. Its `CapId` comes solely
from `GateCapOutClaim_b(s,k,i)` at envelope formation, not from an E-time
allocation policy. The complete witnessed transformation therefore joins
its independently retained output record and exact source mapping to one
prospectively supplied identity. Neither the position key nor the fresh claim
is an additional authority source.

**Source containment (Qe-F1).** For an output-producing entry `e` of slot
`s`, every source index in `image(m_e)` designates the slot's own exact
pre-query ownable carrier `β_xfer^plan(s)` (§7), which holds that slot's
transfer claim. Other members of `Src_xfer` may supply provenance,
transaction authorization or side conditions only: this witness does not
terminally dispose of them and they back no output. A source line that no
slot binds carries no transfer claim and is not an admissible output source.

Because one slot binding names one carrier and `m_e` is injective, an
output-producing entry has exactly one output position, `i = 0`. Distinct
slots bind distinct ownable carriers (§7), and a `Relocate` slot forms no
output entry. So the output sources of one plan are pairwise distinct and
none is a `Relocate` carrier. The remaining comparison, against contained
`AuthMut` sources, and the explicit finite check belong to Canonical
Lifting Fold §7.5.

Thus one new independently usable receiving-side authority line is justified by
one distinct represented source line under one fixed yardstick, and that source
line cannot remain independently usable in addition to the backed output. Several
weaker sources may jointly supply provenance, transaction authorization, or side
conditions; they may not be joined into one stronger output line. A capability whose provenance category is genuine `later boundary receipt` is a permitted Authority Conservation root and is not reclassified as a represented-source `Derive` merely to satisfy this clause.

A positive Gate verdict is not itself capability provenance or a source line.

## 12. Informational delivery of existing artifacts

A `Deliver` slot may target an already represented classified projection, a
transaction-produced contained **projection-plan** role (identified by the exact producing occurrence and declaration), or a bounded Gate record /
portable attestation role permitted by the Gate schema. The static slot and its
staged source binding authorize only the prospective boundary-delivery role.

After the guarded body and structural-record plans are fixed, [Boundary Transaction Envelope](boundary-transaction-envelope.md) closes each retained `Deliver` slot to one exact Gate
delivery plan. Layer R realizes its support; Layer E may commit that support and
a DeliveryCommitment; only downstream effective-delivery / visibility rules may
make the declared receiving view locally available.

Creation of a new projection artifact is a separate primary `PO` contribution
owned by an admitted Action Occurrence. A Gate verdict, refusal record, boundary
receipt, transfer slot, or Gate delivery plan is not automatically a classified
projection artifact.

### 12.1 Source view is not the manifest item view

The `BoundaryInput` manifest/item and the committed Observation's selected
source view are distinct semantic objects. Source correspondence is the exact
carrier/source identity fixed by the binding and realized boundary item. Neither
`ItemView_P(BoundaryTransfer,...)` nor a schema containing several views uniquely
selects `artifact_view_P(o)`. The static Gate declaration §3.1 and admission
source-typing rules of [Boundary Transaction Envelope](boundary-transaction-envelope.md) §8.1 resolve the exact
source view without consulting payload or a future visibility snapshot.

A Gate `Deliver` commitment can be ineffective without being ill-typed; source
availability is a separate judgment of [Typed Delivery](typed-delivery.md) §9.

## 13. Static discipline

A valid Boundary Transfer Contract is:

```text
finite
typed
structurally identified
endpoint-fixed
shape-invariant under private runtime content
explicit about authority roles
explicit about linearity and provenance
```

It is not a dynamic crossing and contributes no primary effect by existing.

---

**Declared prerequisites**

[Authority Comparison Frame](authority-comparison-frame.md) · [Authority Conservation](authority-conservation.md) · [Capability Envelope Dominance](capability-envelope-dominance.md) · [Capability Token](capability-token.md) · [Linear Use Discipline](linear-use-discipline.md) · [Locus](locus.md) · [Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md) · [Unique Ownership](unique-ownership.md)

**Used as a prerequisite by**

[Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Complete Admission Frame](complete-admission-frame.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Gate Schema](gate-schema.md) · [Gate Transaction Determinacy](gate-transaction-determinacy.md) · [Gate Transaction-Local Resource Locality](gate-transaction-local-resource-locality.md) · [Reference Realization Existence](reference-realization-existence.md) · [Successful Gate Crossing](successful-gate-crossing.md) · [Typed Delivery](typed-delivery.md) · [Typed Semantic Carriage](typed-semantic-carriage.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
