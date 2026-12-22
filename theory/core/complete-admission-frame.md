[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Complete Admission Frame

## 1. Definition

For one canonical lifting episode, the **complete admission frame** is:

```text
F = (
  Σ_committed,
  CommittedOutputIndex,
  Γ*,
  EvidenceSnapshot,
  PolicySnapshot,
  VisibilityProfileBinding,
  VerdictInterfaceSnapshot,
  PatternNamespace,
  EpisodeId_F,
  FreshNameState,
  CanonicalOrders
)
```

Every semantic input permitted to affect admission must occur in `F` or in the
Pattern itself.

### 1.1 Selected visibility-profile identity

The `VisibilityProfileBinding` coordinate of the complete admission frame is:

```text
VisibilityProfileBinding = (VProfileRef(P_K), VStatic(P_K,w_K))
```

It is selected and statically validated **before** any Atom or Gate is admitted. `P_K` is an immutable complete profile instance in the finitary static class `FinStat` ([Visibility Profile Selection Contract](visibility-profile-selection-contract.md) §3; owner choice OC-1), not a new Layer K runtime choice, a value reconstructed from `PolicySnapshot`, or a visibility snapshot. Under this exact instance the canonical fold applies the static realizability typing `RTypeOK` of [Canonical Lifting Fold](canonical-lifting-fold.md) §3.1: the ActionSpec checks of ActionSpec Semantic Contract §13 at every Atom and Gate item check G1 plus delivery/record check G2 in Canonical Lifting Fold §§7.5–7.5.1 at every retained Gate. The source-owned Gate Deliver ViewSpec is fixed statically by Boundary Transfer Contract §3.1 and resolved from exact source contracts; its source rule was ratified with the C22 P1 Boundary Transfer Contract; concrete formation and admission-typing checks remain separate obligations. A different selected profile constitutes a different admission frame, even if the same structural Pattern and resulting graph happen to be representable under both. `PolicySnapshot` still owns authority comparison policy, not this selected visibility-profile binding.

The binding is a coordinate of the frame, not a component of the admitted result `(K,KLedger)`. The association of an admitted result with its profile is carried by the exact frame reference that the Layer R realization frame and the realization-typing certificate retain, and it is validated by re-admission (Realized Execution Problem §2.0.1). The two-locus Gate transaction frame of §10 forwards this binding unchanged. Every episode frame of one residual-staging or frozen-episode protocol carries the same binding (Frozen Episode Protocol §2).

The upstream formation owner is [Visibility Profile Selection Contract](visibility-profile-selection-contract.md). Its static witness does not presuppose a FlowGraph or an executed snapshot. Actual Base eligibility, source availability, committed support and delivery/observation snapshot checks remain later judgments. Empty carriage does not erase the identity.


## 2. Committed semantic snapshot

`Σ_committed` contains the admission-visible committed semantic state needed
by Layer K, including both non-capability state and current capability-specific
state.

At minimum it contains or semantically determines:

```text
resource identities and types;
current live resource occurrences;
resource lifecycle and revision state;
resource-owner loci;
live capability-token identities and records;
capability-owner loci and current use state;
capability-specific provenance/support required by current lines;
admission-visible structural records.
```

[Committed Admission State Capability Separation](committed-admission-state-capability-separation.md) owns the typed forgetting and
reconstruction boundary:

```text
Σ_noncap = erase_cap(Σ_committed)
C_cap    = cap_slice(Σ_committed)
Σ_committed = Σ_noncap[C_cap]
```

for compatible components.

`Σ_committed` does not contain planned outputs or planned capability mutations
from the current lifting episode as if they were already committed.

### 2.1 Admission-visible structural Observation typing

For a structural Observation Artifact included among the explicitly
admission-visible structural records of `Σ_committed`, the fixed committed
record supplies a read-only projection of its immutable `Obs_{P_R}` typing,
source identity, source-contract reduced-view keys, and commit provenance.
This projection is available to source-binding validation only when the fixed
frame identifies the exact record; it is **not** an enumeration of all
historical Observations, a payload read, an availability claim, a visibility
snapshot, or permission to cite the record as evidence. Its profile reference
must equal the selected `VProfileRef(P_K)` for the current Core Gate-source
check. A projection P-Obs does not enter this class merely by being historical
or imported as evidence.

**PO-F1-SRC (source-native exactness for historical crossing records).**
In the first admitted historical crossing-record source class,
`Projection_2.1(o)` means the finite typed metadata readout fixed by the
**actual committed source** and its immutable source-typing contract:
the exact source-scoped identity, the complete immutable generic `Obs_P(o)` typing (the eleven typed coordinates of Observation Artifact, not record payload content),
the exact source-contract-authorized reduced-view key family, the profile under
which the source was typed, and its commit provenance. These are the readout
field classes, not an independent source-content grant. I2 requires the exact
source-native projection with these fields; no consumer-selected truncation,
replacement classification, or payload/content read is authorized. In this
class the commit provenance is the source's **publisher designation**: the
source-scoped identity of the one committed event whose committed output family
contains `o`.
The readout is formed under the source's own contract and the selected,
matching profile; it is not the entire crossing-record semantic core and is
not obtained by copying `grounding(core(o))` or treating a structural role
designation as proof of a publisher. Admission receives a read-only **fixed**
metadata value; it does not search a prior trace or select an alternate source.

The publisher designation is always part of the readout in this class, and it
must be the one independently established for `o` from authentic committed
history. This note fixes its field class only: its value sort and its
verification belong to the owners of committed events and of the historical
import route, both downstream of this frame, in the pattern of Gate Schema §13.
Admission visibility of the designation is not a presentation permission. This
obligation is discharged before frame
construction by the owner of the historical import route and its authentic
committed source; it gives this upstream frame no new dependency on a
particular protocol or committed-event schema. A record-content field may be
projected as metadata only when the source-typing contract independently
authorizes that field as an admission-visible typed readout within the
no-payload-read boundary of §2.1. Neither full-address nor role-only core
grounding is normalized into the other by this policy.

This clause fixes the *exactness policy* and its source/class boundary, not
a universal field-by-field metadata constructor for all Observation kinds.
Where the selected source's finite typed projection or verified provenance
readout is undefined, inaccessible, or inconsistent, the record is not
admission-visible in this class.

### 2.1a Protocol-neutral historical structural-record import interface (E2)

Within the **existing** `Σ_committed` admission-visible structural-record
component, a frame constructor may declare a finite optional imported
subfamily. This is a read-only admission projection over prior committed
history, not a twelfth coordinate, an invented committed event, or an
implicit carry. The entry type is `ImportedStructuralRecord`. Each selected entry has the shape:

```text
h = (desig, meta, histref, decl)

desig   : (ProducingEpisodeId, ObservationId) of the exact source
meta    : precisely the §2.1 immutable source-typing projection
histref : typed reference into history preceding this target episode
decl    : explicit typed import declaration and provenance for this target
```

An entry may be selected only after a **validated construction judgment**,
made using the target's preliminary frame seed before the complete frame
exists:

```text
H |-_{route} h : EstablishedStructuralImport(TargetFrameSeed).
```

The judgment is not a user-supplied Boolean, an unchecked certificate token
or a recursive assertion by the completed frame. It establishes, for this
first interface only:

```text
I1  desig uniquely denotes one exact committed historical Observation o;
I2  meta = Projection_2.1(o), under the exact selected profile;
I3  the declared producing episode is established by a lawful route and is
    earlier than the target in that route's concrete episode ordering;
I4  o has the permitted non-attestation Gate crossing-record role.
```

**PO-F1-I2 (exact source-native imported metadata).** For the
historical crossing-record subfamily, the `Projection_2.1(o)` of I2 is the
source-native typed readout of §2.1, not a metadata value reconstructed by
rewriting the record's grounding field to some correspondent representation.
The validating construction must establish, before the target complete frame
is built, equality with that *actual committed source* and agreement of its
publisher designation with the independently verified publishing event. A matching structural role, or a source history
authentic but governed by a different producer law, does not discharge I2;
that history requires its own separately licensed typed import route.

The imported subfamily is deny-by-default: absent declarations or failed
derivations produce **no entries**. Keys are unique and exact-source equality
is mandatory; a well-formed spellings-only key is insufficient. During
admission, validation reads only the fixed `meta`, `desig`, and established
entry state, not historical payloads, traces or earlier Layer K plans.

The abstract interface deliberately names no concrete protocol or execution
trace as a dependency. Its downstream route owner must discharge I1–I4
before the target frame is complete. Source-access and historicity are
explicit route premises, not powers inferred from an entry.

An established entry grants only metadata addressability. It supplies no
`TransferSourceSupport_F`, `EvidenceSupport_F`, Base, availability,
presentation, recipient permission, authority, transport, or delivery.
The producing-episode component of `desig` remains distinct from the
record's immutable episode-*use* restriction.

## 2a. Committed output index

`CommittedOutputIndex` resolves a static producer role:

```text
(PatternNamespace, AtomPosition, OutputSlotId)
```

to the **exact resource occurrence committed by that producer role**, while that
same occurrence remains current.

If `(p,y)` committed:

```text
rho_out = (r,k),
```

then a later same-identity revision advance to `(r,k+1)` does not silently
retarget the static producer role to the successor occurrence. The historical
committed trace still records that `(p,y)` committed `rho_out`, while the
`CommittedOutputIndex` entry used by [Pattern Carrier Reference](pattern-carrier-reference.md) becomes
undefined once `rho_out` is no longer current.

The index is derived from committed semantic traces, source-origin records, and
current resource state. It is not updated by an admitted contract, fresh-name
claim, or Layer R node.

The index key names a `PatternNamespace`, so a later episode reaches an earlier
episode's producer entry only when both episodes are supplied under the same
namespace. That identification is not asserted here. It is supplied by the
structural continuation rule of [Pattern Structural Identity](pattern-structural-identity.md) §1.1, and holds
for exact-residual episodes by [Exact Pattern Residual](exact-pattern-residual.md) §11. Given it, the
index supports [Pattern Carrier Reference](pattern-carrier-reference.md) resolution across exact-residual
episodes without converting producer-role reference into a moving same-identity
pointer.

For an episode supplied under a fresh namespace, the key does not match and no
producer role of the earlier namespace resolves. That is the declared limit
recorded in [Pattern Carrier Reference](pattern-carrier-reference.md) §4, not an index defect.

The index does not decide whether the resolved occurrence is admissibly local to
the consumer, whether a transaction-local ownership/use role is available, or
whether an incoming staged claim blocks reuse. Those are downstream admission
checks over the resolved binding.

### 2a.1 Committed output history

The same committed semantic traces and source-origin records determine the
**committed output history** of each producer role:

```text
History_F(ν,p,y) = the finite set of output occurrences that committed
                   history records as successfully committed by (ν,p,y)

Published_F(ν,p,y)  iff  History_F(ν,p,y) is nonempty
```

`Published_F` is monotone under extension of committed history and does not
depend on whether a recorded occurrence remains current. It is part of the
fixed frame, derived exactly as the committed output index is derived. It is
not an ambient or implementation-supplied census. For a fresh namespace it is
false for every role.

If `History_F(ν,p,y)` has more than one member, `FutureOutputRef` resolution
treats the role as published and unresolvable ([Pattern Carrier Reference](pattern-carrier-reference.md)
§5.1). This note does not decide whether one namespace may commit one producer
role twice, or what `CommittedOutputIndex` denotes if it does; that question is
routed separately.

`Published_F` is consulted only by `FutureOutputRef` resolution.

## 3. Capability state

`Γ*` is the locus-indexed **available** capability projection derived from the
committed snapshot:

```text
Γ* = Γ*(Σ_committed).
```

For a candidate at locus `λ`, the frame supplies the derived `Γ_λ`.

This coherence equation is part of frame well-formedness. `Γ*` is retained as
an explicit convenience projection; it is not a second independent authority
state.

Reservations and ownable capability transfer claims already present in the
incoming staged ledger are applied by the admission procedure beside the fixed
frame as staged compatibility constraints; they do not mutate `F`, subtract from
committed `Gamma*`, or become a second authority context. In particular, a
transfer-claimed live token may remain committed-state `Available` while being
ineligible to an independent retained use because the staged family would be
linearly incompatible. A token at another locus is not locally available.

## 4. Evidence and policy snapshots

The evidence component is:

```text
EvidenceSnapshot_F = (Artifacts_F, EvidenceSupport_F)
```

as defined by [Declared Admission Evidence Support](declared-admission-evidence-support.md). `Artifacts_F` is the
finite evidence-artifact family fixed for the episode. The support relation
states exactly which artifact may be cited by which candidate and evidence-use
slot.

Mere artifact membership, same-locus placement, locus-prefix containment, graph
reachability, or prior visibility does not create support.

`PolicySnapshot` contains every represented policy rule allowed to affect
admission without itself being capability supply. Its structural authority
interpretation is the material from which lawful local
[Authority Comparison Frame](authority-comparison-frame.md) instances are derived. In particular it fixes
the authority-comparison interpretation used to derive local admission views,
including:

```text
the authority preorder/signature/language policy;
represented-data valuation and default decoding;
the operational-predicate interpretation;
the anchor universe and anchor-resolution rule;
the finite policies used to validate evidence imports and support declarations.
```

These objects interpret declared authority demand; they do not satisfy a
requirement slot, create a capability, or strengthen a token. Changing the
policy interpretation or anchor-resolution rule creates a different
`PolicySnapshot` and therefore a different frame. Positive evidence behavior is
governed by [Positive Evidence Stability](positive-evidence-stability.md).

### 4.1 Transfer-source support policy

`PolicySnapshot` may contain an explicit finite, default-deny relation:

```text
TransferSourceSupport_F(o, GateKey(g), TransferSlotId(s)).
```

The frame builder owns and fixes each declaration and its provenance before
admission. The policy lists exactly which admission-visible committed
structural Observation `o` may be bound to the named `Deliver` slot `s` of
Gate `g`, subject to the source type, profile, classification, scope,
provenance, and Gate-source binding requirements. Where the source came from a
previous episode, the historical import and its admissible episode identity
must be independently established. `Artifacts_F` membership or an
`EvidenceSupport_F` witness does **not** imply `TransferSourceSupport_F`;
nor does the converse. This relation gives no evidence use, capability,
authority satisfaction, source-view availability, or delivery permission beyond
that already declared by `Xfer(g)`. The binding's existing type and exact identity are still validated at
the established pre-query stage. A missing `TransferSourceSupport_F`
declaration is checked by `G2` **after** the YES query and complete source
closure, and discards the Gate probe through `BoundaryEnvelopeValidationFailure`;
this does not add a new pre-query rejection. Other sources keep their current
preparation rules. The structural Observation's immutable typing is
read through `Σ_committed` §2.1, not copied into a new top-level frame
coordinate.

## 5. Verdict-interface snapshot

`VerdictInterfaceSnapshot` fixes the bounded Gate-query environment for this
lifting episode, including the permitted `SnapshotId` policy. The frame does not
expose hidden evaluator internals.

### 5.1 Obligation-resolution stability

For every `ObligationId` reachable from the episode's Pattern,
`VerdictInterfaceSnapshot` fixes **one exact obligation schema resolution** in
the sense of [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) §2.1. Changing any such
resolution yields a different `VerdictInterfaceSnapshot` and therefore a
different frame.

The resolved schema determines the Gate-facing query interpretation. In
particular, the declared query access closure and effective evaluator input view
are derived by [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) §4 from that exact schema and
`QuerySpec.input_schema`; they are not independent snapshot components.

Downstream notes may interpret the resolved subject further. [Obligation Truth Layers](obligation-truth-layers.md) owns the distinctions among `OblTrue`, `WitValid`, verdict, and
attestation; [Obligation Evaluator](obligation-evaluator.md) defines evaluator terms that consume the
bounded interface. Those are consumers of the fixed subject, not prerequisites
for defining the frame.

This clause makes explicit what §1's closure requirement already forces. The
`ObligationId`-to-schema resolution is a semantic input permitted to affect
admission, so it must occur in `F`; `VerdictInterfaceSnapshot` is the component
that fixes the corresponding Gate-facing interface snapshot. Fixing the
referent does not disclose the obligation body by [Gate Obligation Opacity](gate-obligation-opacity.md).

### 5.2 What the snapshot does not fix

`VerdictInterfaceSnapshot` does **not** fix a semantic evaluator, a host
evaluator, or an evaluator contract.

Which term realizes an obligation is outside the frame:
[Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) §1 states that the Gate-facing theory does
not internalize the consulted mechanism, and §13 that changing the
implementation may not alter authority, Gate identity, or payload permission
when the declared verdict function is unchanged. `Evaluator Erasure at Layer K`
already removes evaluator identity, implementation language, hidden proof
machinery, process topology, and internal scheduling from the retained Layer K
result for hosts conforming to one extensional verdict function.

Placing an evaluator contract inside `F` would make an evaluator substitution a
frame change, which is the distinction those results exist to erase.

## 6. Structural namespace

`PatternNamespace` and the desugared structural-origin map fix every static
position, GateKey, and requirement-slot instance used in the episode. The fold
may not derive structural identities from traversal accidents or runtime
allocation order.

## 7. Fresh-name state

`FreshNameState` is the typed collision-avoidance and allocation-supply input for
dynamic identifiers and planned fresh carrier identities.

It fixes, for each identifier sort, which names are already unavailable and a
deterministic supply from which a lawful procedure may allocate. Two otherwise
corresponding input frames or ledgers may carry fresh supplies related by an
order-preserving typed bijection. Raw spelling carries no semantic meaning.

[Typed Admission Equivalence](typed-admission-equivalence.md) is the downstream comparison relation that
formalizes transport across such corresponding complete inputs; it is not a
prerequisite for defining `FreshNameState` or the frame itself.

## 8. Canonical orders

`CanonicalOrders` fixes every total order permitted to resolve several feasible
**semantic** choices, including where needed:

```text
Pattern child order
requirement-slot order
pre-existing capability-token order
pre-existing resource-binding order
Gate transfer-slot order
semantic footprint and structural-origin order
```

The name `CanonicalOrders` is **frame-relative**. These are the declared semantic
choice orders used by the canonical fold for this complete frame; Current Theory
does not claim one theory-unique order family independently of `F`. Changing
`CanonicalOrders` changes the complete admission frame.

These orders are defined on structural positions, pre-existing identities, and
typed semantic descriptors. A procedure-local fresh spelling is never a semantic tie-breaker. After the semantic choice is fixed, `FreshNameState` determines the literal representative chosen by the canonical fold. Another admission procedure may designate a different available member of the same declared typed supply, with pre-existing names and claims fixed and every applicable collision and issue-exclusion requirement respected. Such a choice changes only representation spelling; it does not permit name reuse, change a structural origin, or change a semantic selection.

An implementation may use another algorithm only if it produces the same
canonical semantic result.

## 9. Local projection

For structural position `p` at locus `lambda`, write `F | (p,lambda)` for the
declared local projection of the frame. It projects only from:

```text
Sigma_committed        resource, capability, ownership, and other committed information the candidate may inspect
Gamma*                 the derived local available capability context Gamma_lambda
EvidenceSnapshot       supported artifacts only, per the clause below
PolicySnapshot         the represented non-authority rules
VisibilityProfileBinding  only the static visibility signature VisSig(P_K) (Visibility Profile Selection Contract §2); this does not disclose the history-indexed profile members or create a new data source
PatternNamespace       structural positions, GateKeys, requirement-slot instances
FreshNameState         the typed fresh supply
CanonicalOrders        the orders needed to resolve local semantic choices
```

It does **not** project `CommittedOutputIndex` or `VerdictInterfaceSnapshot`.
The committed output index is consumed by [Pattern Carrier Reference](pattern-carrier-reference.md)
resolution rather than exposed to a candidate predicate. The verdict-interface
snapshot is consumed by Gate query construction; in particular, the obligation
schema resolutions fixed by §5.1 are **not** exposed by frame projection to any
locus.

That exclusion is required, not incidental. [Gate Obligation Opacity](gate-obligation-opacity.md) §1 is a
universal privacy requirement: availability of `GateKey(g)` or `ObligationId(g)`
does not imply availability of any body-bearing view of `ObligationBody(g)`, and
§3 requires a separately declared production effect for a richer view. Fixing a
resolution and disclosing a body are different acts; §5.1 does the first and
nothing here does the second.

For evidence-use slot `u`, the projection exposes only artifacts `e` for which:

```text
EvidenceSupport_F(e,p,lambda,u)
```

holds. The candidate then evaluates its own declared predicate over those
supported artifacts.

Layer K may not inspect later realization, execution, or visibility state.



**S29 fold-consumer coordinate.** The complete `FrameIn` interface also forwards `EpisodeId_F`, the episode identity needed by evaluation naming. This does not enlarge local candidate predicates: `CommittedOutputIndex` remains resolver-only and `VerdictInterfaceSnapshot` query-only.
## 10. Exact Gate transaction frame and typed fold interface

### 10.1 Typed admission-frame interface and exact Gate transaction frame

A lawful `FrameIn` is a typed read interface to the frame data consumed by the canonical fold. Its ordinary implementation is the complete frame `F` of §1. It forwards the eleven coordinates, including the `CommittedOutputIndex` to its exact resolver, the `VerdictInterfaceSnapshot` only to the authorized Gate query procedure, the immutable `VisibilityProfileBinding`, and the structural, policy, evidence and fresh-name/order coordinates. It additionally defines a **local semantic-state presentation projection** `Σ_A` and a typed transaction scope/permission projection used only where the input class allows them. This interface creates no new candidate-readable data.

```text
OrdIn(F,K)          : lawful complete-frame input for a full Core Pattern
TxnIn_g(F_g^txn,K)  : lawful prepared-Gate input for Gate-flat Body_WF(g)
                       under the directed Gate schema of §10 and Gate Schema §5

BuildTxnFrame(F,GateEvalContract(ε̂)) := F_g^txn
F_g^txn = (F,Ovl_g,Scope_g)
Scope_g = (ε̂,b)
R_g = {(s,ρ_s,d_s) | s is an exact current live-resource Relocate slot
                      in β_xfer^plan of GateEvalContract(ε̂)}
Ovl_g = RolePresentation_{λ⁺(g)}(R_g)
RootSeed_g = {(b,s,ρ_s) | (s,ρ_s,d_s) ∈ R_g}
```

See [Gate Schema](gate-schema.md).

The constructor is defined only for a Gate with a well-formed directed schema, the prepared Gate contract is exact and collision-free, `b` is its unique prepared planned name, its pre-query checks have succeeded, and the Gate has lawfully entered provisional `Accepted` under Gate Evaluation Occurrence §11 after verdict YES. `BuildTxnFrame` is a **function of the fixed frame and exact prepared contract**, independent of the completed body, its eventual transaction plan, Layer E, or Visibility. An empty `R_g` is lawful.

At a presenting-side contained Atom (`λ_A=λ⁻`), `Σ_A` is the ordinary committed local projection. At a receiving-side contained Atom (`λ_A=λ⁺`), `Σ_A` contains that same committed projection plus only the exact scoped **resource carrier/use-role presentation** `Ovl_g` at the receiving locus. No committed `owns`, current occurrence, authority state, or destination capability supply is mutated. The fresh-match capability family remains exactly `Γ_{λ_A}(Σ_A)` as defined by Local Admission Comparison View §2.1. **Overlay capability-blindness (typing lemma):** `Γ_λ` reads only the capability component of its semantic-state argument; `Ovl_g` has no capability component. Therefore `Γ_{λ_A}(Σ_A)=Γ_{λ_A}(CommittedPart(Σ_A))`, equal to the ordinary committed-local capability family. Resource presentation does not introduce `T_Cap` token authority or an additional `Available` token. All other frame coordinates are forwarded unmodified.

**Staged use-state confinement.** `Σ_A` presents no staged capability-use state: staged reservations are stored solely in the evolving ledger (§11), not copied into the frame's committed or transaction-presented capability component. A staged reservation constrains a new match through Canonical Lifting Fold §3 step 7, not through a mutation of `Γ_{λ_A}(Σ_A)`. Local Admission Comparison View §2.1's existing prohibition against fresh matching of Reserved tokens remains in force.

The frame's `transaction_view_A` is derived from the same scope and the **current** child ledger to express scoped permission and retained-match validation; it does not carry the carrier. That carrier belongs to `Σ_A`. `RootSeed_g` is the finite provisional resource-root exclusion view derived from the frame, **not** a separately chosen third fold input or an independent retained ledger claim. The staged ledger, including the actual `GateEvalContract(ε̂)` origin and fresh claim for `b`, owns the corresponding reservation facts.

The Gate schema currently declares no separate body-scoped evidence-support constructor. Therefore no newly invented Gate-local evidence artifacts or support facts are added in current Core: the additional evidence-support family of `F_g^txn` is empty. Existing `EvidenceSupport_F` remains governed by its declared ordinary projection. Future Gate-body evidence extensions require their own source declaration and a renewed proof.

```text
FreshNameState(F_g^txn) = FreshNameState(F)
EpisodeId(F_g^txn)     = EpisodeId_F
CommittedOutputIndex(F_g^txn) = CommittedOutputIndex(F)
VisibilityProfileBinding(F_g^txn) = VisibilityProfileBinding(F)
CanonicalOrders(F_g^txn) = CanonicalOrders(F)
```

Collision avoidance for `b` and other retained names is enforced by coherent staged claims and lawful name formation; the transaction frame does not synthesize a second fresh supply. The inherited root-call baseline `B` of Canonical Lifting Fold §1 remains a separate **existing call parameter**, not a third frame-construction input; it is unread throughout a Gate-containing Pattern value because Pattern Carrier Reference §6 forbids `FutureOutputRef` in that Pattern value.

Every ordinary Complete Admission Frame implements `FrameIn` by identity. Every formed `F_g^txn` implements `FrameIn` on `Body_WF(g)` via the projections above. No `TxnIn_g` permits a Gate constructor at any depth. This is a typed input restriction, not an informal promise to avoid recursion. `CommittedOutputIndex` is forwarded to **reference resolution only** and the verdict snapshot to the **query constructor only**; forwarding is not candidate-visible disclosure.

Transaction-provided carriers and evidence are not globally committed or
independently available. Every body contract using one must be included in the
same [Boundary Transaction Envelope](boundary-transaction-envelope.md). If the probe is discarded, the local
frame and every transaction-local support fact disappear without semantic
effect.

No transaction-local support fact is a Base fact or DeliveryCommitment.

## 11. Fixed versus staged state

`F` is fixed throughout one fold invocation. Reservations, occurrence contracts,
Gate evaluation contracts, transaction plans, and fresh-name claims are stored
in the staged ledger, not by mutating the committed snapshot into a fictional
semantic post-state.

## 12. Admission / visibility separation

The Complete Admission Frame may be constructed from committed history that
precedes the lifting episode. A frame builder may explicitly import a committed
Observation Artifact, attestation, or verdict through an evidence import witness.

The frame does not consult the Visibility Snapshot that will result from the
same episode. In particular:

```text
EvidenceSupport_F(e,p,lambda,u)
  is not defined by
Avail_P,VS(v,lambda);

Avail_P,VS(v,lambda)
  is not derived from
EvidenceSupport_F(e,p,lambda,u).
```

Any bridge from prior committed visibility history into a later frame is an
explicit typed import, not an identification of the two relations.

## 13. Episode scope

The complete frame supplies exactly one episode scope:

```text
EpisodeId_F : EpisodeId.
```

Every Gate Evaluation Occurrence prepared by this lifting episode receives that same supplied scope. `EpisodeId_F` is a complete-input coordinate only for persistent dynamic-name designation; it does not enter local admission truth, authority comparison, evidence support, policy interpretation, or verdict input merely by existing.

**Episode-scope non-interference.** Holding every pre-RCA5 semantic input fixed, changing only the representation spelling of `EpisodeId_F` under a lawful typed episode renaming cannot change admission success, selected capabilities, residual, structural Pattern result, or semantic effects. The renamed result differs only in the corresponding scoped dynamic references.

`FreshNameState` allocates local names inside this fixed scope; it does not choose a second episode identity.


**S29 episode ENTRY and root provenance.** At formation of a root episode frame, `FreshNameState(F)` excludes every `GateEvaluationId[η]` actually issued in an earlier call of the same episode, including discarded issues. This is a frame-formation requirement, not a mechanism by which the ordinary retained ledger reconstructs issued history.

Separately, a lawful root input pair `OrdIn(F,K₀)` satisfies **ENTRY-PROV**: every retained `GateEvalContract` entering in `K₀` originated in a query actually issued by an earlier call of the same episode. The episode caller owes evidence for this formation condition; `LedgerCoherent_F(K₀)` alone is insufficient. No import of Staged Admission Ledger into this frame definition is implied. The episode-history producer and cross-call persistence remain explicit open obligations.

---

**Declared prerequisites**

[Authority Comparison Frame](authority-comparison-frame.md) · [Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Boundary Transfer Contract](boundary-transfer-contract.md) · [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Bounded Repeat Desugaring](bounded-repeat-desugaring.md) · [Committed Admission State Capability Separation](committed-admission-state-capability-separation.md) · [Declared Admission Evidence Support](declared-admission-evidence-support.md) · [Episode Scope](episode-scope.md) · [Gate Obligation Opacity](gate-obligation-opacity.md) · [Local Capability Context](local-capability-context.md) · [Pattern Carrier Reference](pattern-carrier-reference.md) · [Pattern Structural Identity](pattern-structural-identity.md) · [Positive Evidence Stability](positive-evidence-stability.md) · [Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md) · [Visibility Profile Selection Contract](visibility-profile-selection-contract.md)

**Used as a prerequisite by**

[Canonical Lifting Fold](canonical-lifting-fold.md) · [Complete-Candidate Potential Query Envelope](complete-candidate-potential-query-envelope.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) · [Frozen Episode Protocol](frozen-episode-protocol.md) · [Gate Transaction Determinacy](gate-transaction-determinacy.md) · [Gate Transaction-Local Resource Locality](gate-transaction-local-resource-locality.md) · [Layer K Contextual Admission Semantics](layer-k-contextual-admission-semantics.md) · [Lifting Termination and Decidability](lifting-termination-and-decidability.md) · [Local Potential Query Envelope](local-potential-query-envelope.md) · [Prospective Atom Admission Determinacy](prospective-atom-admission-determinacy.md) · [Realized Execution Problem](realized-execution-problem.md) · [Reference Realization Existence](reference-realization-existence.md) · [Sortwise Fresh-Name Eligibility](sortwise-fresh-name-eligibility.md) · [Staged Admission Ledger](staged-admission-ledger.md) · [Typed Admission Equivalence](typed-admission-equivalence.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
