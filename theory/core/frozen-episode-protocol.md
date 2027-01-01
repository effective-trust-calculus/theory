[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Frozen Episode Protocol

> **Protocol scope.** §2.2 and §4 declare the structural-namespace
> derivation for the next episode and the residual-staging continuation.
> Historical committed Observation Artifacts
> are addressable to a later episode's explicit evidence-import construction through
> previous committed state, without becoming carried resources/capabilities, Base
> views, presented carriers, EvidenceSupport, scope extensions, or authority.

## 1. Definition

A **frozen episode protocol** is a finite represented sequence of concrete admission/execution episodes:

```text
E_1, ..., E_N.
```

Each concrete episode `E_i` has one nominal identity supplied by [Episode Scope](episode-scope.md):

```text
EpisodeId(E_i) = η_i.
```

The protocol does not redefine `EpisodeId`; it requires its concrete episodes to be distinct represented episodes and therefore to carry distinct episode identities.

## 2. Episode independence

Every episode receives a new frame derived only from:

```text
its declared Pattern
the previous committed state
the declared carry manifest
explicit represented external inputs
fixed policy and verdict snapshots
the protocol's one fixed VisibilityProfileBinding
```

Reservations and failed plans from an earlier episode do not silently survive.

For a consecutive manifest-authorized initial-source introduction under [Declared Episode Carry](declared-episode-carry.md) §3, the explicitly represented boundary inputs supply the exact source and origin evidence, source conformance, exact declared authorization basis and introduction description required by that formation judgment. This is a declared source of the next episode's fixed visibility seed/declaration input, not a new Complete Admission Frame coordinate. It neither supplies `TransferSourceSupport_F` nor implies historical admission import. The authorization basis and exact introduction are fixed before admission of the next episode, and the source history must be authentic and accessible for this route independently of §2.5's historical import constructor. If later visibility construction uses the historical reference-validation route of Visibility Snapshot §§10–11, its independently supplied historical evidence operands remain explicit, not ambient. The actual reference-validation evidence is established against the actual committed delivery, not inferred at the boundary from a prospective delivery. It is not an additional complete-frame coordinate or a pre-admission condition. Nonconsecutive historical structural import does not itself authorize a nonconsecutive initial-source introduction.

A target-formed historical reference or its preparation-bound interface is not a persisted concrete presentable carrier from the earlier episode. Actual inter-episode carrier movement and persistence remain governed by the declared carry and lifecycle rules.

The `VisibilityProfileBinding` is not derived per episode. Every episode frame
of one protocol carries the identical binding `(VProfileRef(P_K), VStatic(P_K,w_K))`
([Complete Admission Frame](complete-admission-frame.md) §1.1). Committed Observation Artifacts and carried
items of earlier episodes are typed under that same `P_K`, so their reuse as
later-episode sources needs no cross-profile interpretation. A protocol that
changed profile between episodes would need an explicit cross-episode profile
import, which Current Theory does not provide.

### 2.2 Structural namespace of the next episode

`PatternNamespace` is a component of the next episode's
[Complete Admission Frame](complete-admission-frame.md), so its derivation must be declared rather than
inherited by default from host retention.

The next episode is supplied under the previous episode's namespace exactly when
the protocol declares its Pattern value to be a **position-preserving
continuation** in the sense of [Pattern Structural Identity](pattern-structural-identity.md) §1.1. Otherwise
the next Pattern value carries a fresh namespace with a position set disjoint
from the previous one, even when its syntax is identical.

Namespace continuation is a structural-identity declaration and nothing more. By
[Pattern Structural Identity](pattern-structural-identity.md) §1.2 it carries no resource, capability, view,
evidence, dynamic identity, authority, or admitted plan across the boundary, and
it does not by itself make an earlier committed output resolvable. It is
therefore not a third carry rule alongside §2.1 and [Declared Episode Carry](declared-episode-carry.md).

### 2.1 Historical committed evidence addressability

For construction of a later episode's evidence snapshot, the **previous committed
state** source category includes immutable historical references to prior committed
[Observation Artifact](observation-artifact.md) objects and their committed semantic origins when an
explicit evidence import witness is permitted by [Declared Admission Evidence Support](declared-admission-evidence-support.md).

This is **historical addressability**, not a third carry rule. In particular,
historical addressability alone does not:

```text
move or persist a resource or capability across loci;
introduce any Semantic View into the next episode's Base family;
present an ObservationCarrier;
make artifact_view_P(o) locally available;
create EvidenceSupport_F(o,p,lambda,u);
extend episode_scope_P(o);
or grant authority.
```

Actual resource, capability, carrier, and semantic-view persistence remains
governed by [Declared Episode Carry](declared-episode-carry.md) and the relevant lifecycle, Gate, and
visibility rules. A later Layer K candidate may cite the historically addressed
artifact only when the new frame independently supplies the exact evidence import
witness and candidate-and-slot support required by [Declared Admission Evidence Support](declared-admission-evidence-support.md), and only within the artifact's already-declared scope.

Thus the protocol distinguishes:

```text
committed historical existence / addressability
  != cross-episode carriage
  != semantic-view availability
  != admission evidence support.
```

## 3. Finite protocol claim

The protocol represents the finite sequence of episode boundaries and carries.
It does not by itself prove that the mechanism choosing `P_(i+1)` is internalized
or correct.

## 4. Relationship to residual staging

Progressive residual staging is the special case where:

```text
P_1 = the original Pattern
P_(i+1) = exact residual of P_i
```

and no external planner creates new structure.

In that case the protocol supplies `P_(i+1)` as a position-preserving
continuation of `P_i`, and by [Exact Pattern Residual](exact-pattern-residual.md) §11 every episode of the
staging sequence is supplied under `P_1`'s namespace `ν`. Positions covered by
earlier episodes remain members of `Positions(ν)` while ceasing to be nodes of
the supplied value, which is what allows a surviving producer-role reference to
name a producer that an earlier episode already committed.

When the protocol instead selects a different [Pattern Family](pattern-family.md) member or
supplies an externally generated Pattern, `CONT-1` and `CONT-2` do not hold, the
new value carries a fresh namespace, and producer roles of the earlier namespace
are not nameable from it.

## 2.3 Protocol-local order

The protocol owns its finite position map:

```text
ProtocolIndex_E(E_i) = i.
```

This function is defined on the concrete protocol episode objects `E_i`, not on bare `EpisodeId` spellings. There is no global `<` on `EpisodeId` and no function `ProtocolIndex_E(η)` that resolves an episode by name.

Write `E_i ≺_E E_j` exactly when `i<j`. This order is available to protocol-local well-foundedness proofs such as [Staged Attestation Groundedness](staged-attestation-groundedness.md).

## 2.4 Historical evidence import witness

Every same-protocol route that places a prior-episode Gate-attestation-role Observation Artifact into a later episode's fixed evidence snapshot must preserve an exact witness of the concrete source episode `E_i`. This includes [Declared Episode Carry](declared-episode-carry.md) and any other explicitly declared same-protocol historical-addressability/import mechanism admitted by the frame.

The witness is carried by the import construction; it is never reconstructed from `EpisodeId` spelling. Cross-protocol recursive attestation groundedness is not claimed by the R0 staged-groundedness theorem.

## 2.5 Committed crossing-record import constructor (first route)

This is a downstream construction of the abstract entry permitted by
[Complete Admission Frame](complete-admission-frame.md) §2.1a; it does not redefine that frame's
coordinates or add an upstream frame dependency on this protocol.

Fix one finite Frozen Episode Protocol `E`, concrete source `E_s` and target
`E_t`, with `E_s ≺_E E_t`; the target preliminary seed contains the exact
episode identity and the protocol's fixed visibility profile. Supply
commit-closed prefix history `H` under three **separate** external
conformance/retrievability premises:

```text
HIST-FAITH   H authentically represents earlier committed semantic history,
             including the committed output family Out(e) of every event it
             exposes; an output family asserted by a record core field or
             recreated from a role label is not authentic history.
HIST-ACCESS  H exposes the particular committed events and artifact cited
             by the proposed import, with Out(e_rec) and Out(e_cross);
             where either family is missing or ambiguous the import is
             unavailable; authenticity alone gives no access.
HIST-LAW     the source history is independently established to obey the
             crossing-record producer law GR-ROLE of Bounded Boundary Record
             §3.2 and the Commit Contract Event Schema §5.1 success publication and unique-role laws
             for each crossing record within the import's domain. This
             conformance is not implied by authenticity, access, record
             content, profile equality, or a global schema-version lookup.
```

A candidate import is formed from the selected committed structural-record
production event `e_rec`, the corresponding successful crossing event
`e_cross`, committed crossing record `o`, and crossing `χ`. Before the
complete target frame exists, the constructor checks:

```text
C1  E_s, E_t are concrete episodes of E, with E_s ≺_E E_t;
    e_rec and e_cross occur in E_s's commit-closed history.
C2  id(e_rec)=(q,StructuralRecordRoleKey(b,j)), under the
    publication-role law (Commit Contract Event Schema §5.1);
    role_P(o)=GateCrossingRecord (not GateAttestation).
    Structural-record plan membership follows from the committed role
    existence law, not a read of the old admitted Layer K plan.
C3  e_rec, e_cross and Crossing(χ) share the same committed Atomic group q,
    exact Boundary Transaction b and the same source crossing χ;
    id(e_cross)=(q,GXRoleKey(b)) and Publishes(e_cross,Crossing(χ))
    (Commit Contract Event Schema §§2.3, 3.2).
C4  core(o).GateEvaluationRef = Crossing(χ).GateEvaluationRef
    and episode(core(o).GateEvaluationRef)=EpisodeId(E_s).
C5  histref resolves to this exact o;
    desig=(EpisodeId(E_s),ObservationId(o));
    meta=Projection_CAF§2.1(o), with no field swaps or rebasing.
C5″ grounding(core(o)) = role(id(e_rec))
      = StructuralRecordRoleKey(b,j), where
      id(e_rec)=(q,StructuralRecordRoleKey(b,j)) is fixed by C2/C3;
      publication of the exact selected o by e_rec must be established
      independently from H's committed event/output relation, not from
      this grounding equation alone.
C6  o's immutable profile reference equals the one fixed for E, and
    E_s is independently supplied as the producing protocol episode.
C7  desig is unique in the target imported subfamily; duplicate or
    ambiguous declarations are rejected.
```

The selected record/trace roles are the normative committed families of
[Semantic Execution Trace](semantic-execution-trace.md), [Commit Contract Event Schema](commit-contract-event-schema.md),
[Successful Gate Crossing](successful-gate-crossing.md) and [Bounded Boundary Record](bounded-boundary-record.md). C2 and C5″
must be discharged from **committed data**; admission plans, uncommitted
Layer K state, payload reads during a later admission, and local-identifier
spellings are not lawful substitutes.

Under HIST-FAITH/HIST-ACCESS/HIST-LAW, C1–C7 and C5″ discharge the four guarantees of
`EstablishedStructuralImport(TargetFrameSeed)` **before** constructing the
target `Σ_committed` projection. The exact `desig` is functional in `o`
and `E_s`; its uniqueness plus episode-scoped `ObservationId` uniqueness
excludes key aliasing. The judgment transports under typed episode and
fresh-name renamings preserving the committed role/event equalities and
protocol incidence. Inconsistent, inaccessible, unproven or unauthorised
imports are rejected without an entry.


**Role projection and imported grounding.** For an
actual committed event identity `id(e)=(q,r)`, define `role(id(e)):=r`.
`GroundedAt(H,e,o)` is the finite verified relation that (i) the selected
`e` is a committed event of the supplied `H`, (ii) the committed publication
relation of [Commit Contract Event Schema](commit-contract-event-schema.md) §2.3 (PUB-REL) gives
`Publishes(e,o)`, that is `o ∈ Out(e)` as recorded with `e` in `H`, and
(iii) `role(id(e))=grounding(core(o))`. The equation alone is not sufficient:
if an unauthenticated artifact forges the right role-only grounding, the
constructor must still reject it absent the exact committed publisher–output
link. This is a read of *already committed, explicitly accessible history*,
not a lookup in an uncommitted plan, a new evidence authority, an import
permission, or a publication by the target episode.

**FEP-PUB (conditional).** HIST-FAITH, HIST-ACCESS, HIST-LAW and C1–C7 with
C5″ together with the independently verified committed publisher/output link
establish that the selected `e_rec` published the exact selected `o` in its
own source episode. Commit Contract Event Schema's injective role key and one-success-role-per-member
make the publisher unique; the record's self-reported grounding value does not.
The check identifies historical content under the already supplied history;
it neither guarantees a host can retrieve that history nor authorizes its
presentation in the target episode.

**PO-F1-E2 (source-native import fidelity).** In C5,
`meta` is the exact source-native typed readout
`Projection_CAF§2.1(o)` of the *selected committed* `o`, under the
source's actual contract and the protocol's fixed matching profile
(Complete Admission Frame §§2.1, 2.1a PO-F1-SRC/I2), including its exact immutable generic Observation typing. The typed readout preserves the declared reduced-view key family and exact source-scoped designation. It is not a
proxy normalized from `grounding(core(o))`. Its publisher designation
(Complete Admission Frame §2.1 PO-F1-SRC) is the source-scoped identity
of `e_rec`, independently proven by `o ∈ Out(e_rec)` under HIST-FAITH
and HIST-ACCESS. A disagreement or undefined source
projection makes C5 fail even when C5″'s role equation agrees. The
record-core representation does not independently authenticate the
source, authorize its metadata readout, or grant a legacy history import.

**FEP-EQ (only a translated equation).** Under corresponding compliant source
histories, mapping the role-only grounding `r` to the full address `(q,r)`
using the independently established `q` of C2/C3 makes C5″ equivalent to the
older C5′ *equation* `grounding(core(o))=id(e_rec)`. It does **not** prove that
two entire historical import judgments are equivalent. In particular,
`meta=Projection_CAF§2.1(o)` in C5 still depends on the actual source
contract and its typed field projection. Under corresponding independently
verified publisher events, the publisher designation component agrees by
`Out(e_rec)` regardless of the core grounding representation. This does not establish equality of every
metadata field, admissibility under the other source producer law, or
whole-import equivalence (PO-F1-S policy). No automatic acceptance of
arbitrary old producer schemas, schema migration, or metadata dropping is
licensed. A source history that does not satisfy HIST-LAW cannot enter this
route merely because it was accessible or authentic.

**Full-address groundings (D-HIST-LEGACY).** A source history whose crossing
records carry the full event address `(q,RoleKey)` as their grounding cannot use
this route, even when it is authentic and accessible. It needs a separately
licensed route.

Every crossing record produced under [Bounded Boundary Record](bounded-boundary-record.md) §3.2
(GR-ROLE) already satisfies this role-only grounding requirement. The remaining
import conditions still apply. No corresponding assurance is made for histories
produced under other grounding laws or for arbitrary implementation archives.

This is **a conformance-conditional construction**, not a proof that any
arbitrary host supplies faithful or accessible history. No archive,
cross-protocol lookup, new carriage, `TransferSourceSupport_F`,
recipient permission, authority, or delivery is introduced. The
`episode_scope_P(o)` producer-use restriction is not rebased and must
still be checked independently at the consuming Gate. Historical
attestation/evidence import remains under §2.4 and its existing owners.

---

**Declared prerequisites**

[Bounded Boundary Record](bounded-boundary-record.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Canonical Realization](canonical-realization.md) · [Commit Contract Event Schema](commit-contract-event-schema.md) · [Complete Admission Frame](complete-admission-frame.md) · [Declared Admission Evidence Support](declared-admission-evidence-support.md) · [Declared Episode Carry](declared-episode-carry.md) · [Episode Scope](episode-scope.md) · [Exact Pattern Residual](exact-pattern-residual.md) · [Execution Confluence](execution-confluence.md) · [Observation Artifact](observation-artifact.md) · [Pattern Family](pattern-family.md) · [Pattern Structural Identity](pattern-structural-identity.md) · [Semantic Execution Trace](semantic-execution-trace.md) · [Successful Gate Crossing](successful-gate-crossing.md)

**Used as a prerequisite by**

[Cross-Episode Structural-Freeze Discipline](cross-episode-structural-freeze-discipline.md) · [Frozen-Episode Staged Protocol Soundness](frozen-episode-staged-protocol-soundness.md) · [Staged Attestation Groundedness](staged-attestation-groundedness.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
