[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Gate Schema

## 1. Reusable schema

A **Gate schema** is a finite reusable boundary-contract template:

```text
GSchema(s) = (
  GateSchemaId(s),
  λ⁻(s),
  λ⁺(s),
  Use⁻(s),
  Use⁺(s),
  Req⁻(s),
  Req⁺(s),
  Cond(s),
  ObligationId(s),
  QuerySpec(s),
  Xfer(s),
  ObligationViewPolicySchema(s),
  RecordViewSchema⁻(s),
  RecordViewSchema⁺(s),
  PortableRecordSchema(s)
)
```

It defines what one structurally positioned Gate may require, carry, and record.

The reusable schema does not itself contain the final Pattern-position identity.

## 2. GateSchemaId

```text
GateSchemaId(s) : GateSchemaId
```

identifies the reusable contract template.

Two Pattern positions may intentionally reference the same Gate schema. They
remain distinct Gate instances because their structural positions differ.

`GateSchemaId` is not a GateKey, capability, verdict, crossing identity, or
runtime node identity.

## 3. Positioned Gate instance

When schema `s` occurs at structural Pattern position `p` in namespace `ν`, it
forms one positioned Gate instance:

```text
g = GateInstance(s,ν,p)
```

with:

```text
GateKey(g) = GateKey(ν,p,GateSchemaId(s))
```

The exact collision-free path encoding is supplied by [Pattern Structural Identity](pattern-structural-identity.md).

The positioned instance inherits the schema's endpoints, authority profiles,
conditions, obligation reference, query specification, transfer contract, and
view/record policy schemas.

## 4. Static and dynamic identities

Do not identify:

```text
GateSchemaId:
  one reusable boundary-contract template

GateKey:
  one static positioned Gate occurrence

GateEvaluationId:
  one bounded attempt to evaluate that positioned Gate

GateCrossingId:
  one successful committed crossing
```

One schema may have many GateKeys. One GateKey may have many evaluation attempts
across episodes and many successful crossings where repeated execution is
permitted.

## 5. Boundary interfaces

Every Gate schema declares:

```text
λ⁻(s): presenting locus
λ⁺(s): receiving locus
```

with:

```text
λ⁻(s) ≠ λ⁺(s)
```

The interfaces are directional. A reverse crossing requires a separately declared Gate schema whose own `λ⁻`/`λ⁺` interfaces carry the reversed direction. The transfer slot signature has no direction coordinate; no slot within a directed Gate reverses it.

## 6. Located authority profiles

A Gate schema declares separate authority-use role families and requirement
profiles for its two sides:

```text
Use⁻(s): presenting-side semantic authority-use roles
Use⁺(s): receiving-side semantic authority-use roles
Req⁻(s): authority required at λ⁻
Req⁺(s): authority required at λ⁺
```

The two use families are disjoint. For each side independently:

```text
{Roles_q | q in Req±(s)} is a partition of Use±(s).
```

The exactly-one-slot law of [Linear Requirement Profile](linear-requirement-profile.md) therefore applies per
profile. This matches the `ProfileRole` component of the Gate requirement-slot
namespace in [Pattern Structural Identity](pattern-structural-identity.md). Either profile may be empty only
when its corresponding use family is empty.

Each side is interpreted under its own derived [Local Admission Comparison View](local-admission-comparison-view.md)
from the common complete frame and staged transaction state. Each view carries
its own structurally valid candidate frame `B_A`; the two frames need not be
identical because their loci differ, but both derive from the same episode and
policy snapshot. Gate authority succeeds only when both local profiles have
complete valid operational matches, their role-discharge maps are complete, and
the two matches are transactionally compatible.

A verdict never substitutes for either profile.

## 7. Non-authority conditions

`Cond(s)` is a finite family of declared structural predicates. It may include:

```text
endpoint compatibility
payload-slot typing
source carrier availability
destination role compatibility
fresh-name availability
provenance conditions
disclosure-class conditions
query-input availability
```

It may not inspect undeclared ambient state or hidden witness internals.

**O2 term staging.** Every `Cond(g)` term must be defined before the query: static Gate/slot/record-member declarations (including declared class names and artifact-view declarations), selected static profile tables, local admission and preparation-bound references, or expressly declared query inputs. It may not name a closure-defined term such as `ClosedSource_b(s)`, `v_s`, `w_s`, `DeliveryTyping_b(s)`, `GateDeliveryPlan_b(s)` or an identity keyed by `BoundaryTxnPlanId`. An ill-staged condition is a **static schema failure**, not a runtime source-match failure. A well-staged author condition may examine static declaration values, but never discharges a post-YES G2 conjunct.

## 8. Obligation and query specification

```text
ObligationId(s)
```

is the stable opaque obligation reference.

```text
QuerySpec(s)
```

is one [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) specification fixing the allowed query
inputs, verdict classes, snapshot policy, and bounded provenance fields.

The Gate schema does not treat evaluator implementation identity as authority.

## 9. Transfer contract

```text
Xfer(s)
```

is a finite [Boundary Transfer Contract](boundary-transfer-contract.md).

It fixes the payload-slot shape before the verdict is known. In particular,
every informational boundary delivery is rooted in one exact slot whose
`transfer_mode = Deliver`; neither a record schema, a body output, nor a positive
verdict creates an additional delivery channel.

A positive verdict does not create an undeclared open channel.

## 10. Obligation-view policy schema

```text
ObligationViewPolicySchema(s)
```

is a finite static policy declaring which observer roles may receive which
bounded classes of obligation metadata.

At the Gate layer it is an abstract typed policy schema. Phase F interprets its
views under [Gate Obligation Opacity](gate-obligation-opacity.md).

The default policy may expose only:

```text
ObligationId
public classification fields expressly listed by the schema
```

It does not expose the obligation body merely because a Gate exists or crosses.

## 11. Side-record view schemas

The schema separately declares:

```text
RecordViewSchema⁻(s)
RecordViewSchema⁺(s)
```

for presenting and receiving interfaces.

Each fixes the finite field classes permitted in the side's evaluation or
crossing records.

The schemas may overlap without being identical.

### 11.1 Per-member structural Observation formation

Every retained side-record schema member that can enter
`StructuralRecordPlan_b` declares one complete generic Observation production
specification, including an exact artifact view (not merely a schema of
permitted views), payload view, classification, origin rule, availability
policy, assurance, episode scope, and a unique producing locus: `λ⁻(g)` for a
presenting-side member, `λ⁺(g)` for a receiving-side member
(Boundary Transaction Envelope §10.3). One record-plan member produces one bounded Observation
Artifact on atomic success; no additional independent record-delivery channel
arises from this declaration. Side-availability is still conditional on lawful
Base introduction or delivery.

**O1 declared class sort.** The classification declaration has a disclosure component named by a static `DName` (or `⊥`), interpreted under the admission-selected profile only when the applicable source judgment requires it ([Observation Artifact](observation-artifact.md) §6).

### 11.2 Producer-declared episode-use scope mode (first scope)

For an ordinary **non-attestation** Gate structural-record schema, the complete
production declaration fixes exactly one episode-use scope mode before
admission:

```text
GateRecordEpisodeUseMode(g,j) :=
    CurrentProducingEpisode
  | NoProducerEpisodeRestriction
```

`CurrentProducingEpisode` is interpreted during the Gate's K-time plan
formation by the current episode identity; it is the inherited nominal
formation, not an additional stored Observation field. The second constructor
is a distinct, explicitly opted-in value for the existing immutable
`episode_scope_P` coordinate. A schema that does not explicitly opt in to the
second constructor cannot acquire it from omission, a later Gate verdict,
portability metadata, implementation policy, or frame construction.

This is a **producer-side constraint**, not a recipient grant. The selected
mode cannot mutate after K-time closure; none of it makes the record
portable, available, delivered, evidence-supported or authoritative.
Gate-attestation declarations remain governed by their separate specific
production/scope vocabulary (§12.1) and receive no new interpretation here.

## 12. Portable record schema

```text
PortableRecordSchema(s)
```

fixes any boundary-record or attestation form eligible for delivery beyond the
immediate presenting and receiving interfaces.

The empty schema is permitted. A Gate need not produce a portable attestation.

Portability is source eligibility, not a delivery declaration. Delivery beyond
the immediate interfaces requires an exact `Deliver` slot in `Xfer(s)` whose
source role matches the permitted record / attestation role, followed by one
closed Gate delivery plan in the admitted Boundary Transaction.

Portability policy does not make the record a capability, prove obligation
truth, create committed support, or make the record locally available anywhere.

## 13. Bounded record fields

The record schemas may declare fields of these **record field classes**:

```text
GateSchemaId
GateKey
GateEvaluationRef              exact source-evaluation reference
GateEvaluationId               episode-local projection only, never a key
GateCrossingId
ObligationId
SnapshotId
VerdictRef
transfer-manifest designation
commit-grounding designation
bounded outcome or assurance class
```

They may not include hidden witness internals or undeclared payload contents.

**Sort ownership.** A field class names a kind of reference. This note fixes
which classes a record schema declares and their boundedness. The value sort of
each class belongs to the owner of that identity or designation: the evaluation
reference to [Gate Evaluation Occurrence](gate-evaluation-occurrence.md), the crossing identity to
[Successful Gate Crossing](successful-gate-crossing.md), the commit-grounding designation to [Commit Contract Event Schema](commit-contract-event-schema.md) §5.1, and the transfer-manifest designation to
[Bounded Boundary Record](bounded-boundary-record.md) §3.4. This note imports none of those sorts. Each
of those owners depends on this note, and the downstream owner binds the sort.
A record schema that declares exactly the eight core classes of Bounded
Boundary Record §3.3, and no other semantic core class, is the schema witness
that note's first-scope core requires.

## 14. Static immutability

Neither the reusable schema nor the positioned Gate instance mutates into:

```text
Satisfied
Open
Traversed
Failed
```

Those are dynamic evaluation, crossing, execution, or record outcomes represented
by separate occurrences and artifacts.

## 15. Scope

This definition introduces the explicit Gate boundary contract.

It does not prove:

```text
every possible cross-domain physical event is represented by Gate
verdict YES implies obligation truth
the transfer is safe for every privacy policy
the guarded Pattern body admits
the crossing has executed
any declared portable record is cryptographically authentic
```

## 12.1 Gate-attestation production schema

A Gate schema may declare a finite **AttestationProductionSchema** for successful boundary-attestation roles. The schema specifies which bounded successful crossing/record facts may be attested and the allowed Gate-specific claim scope, assurance, validity, portability metadata, generic Observation production fields/rules, and bounded policy-facing reliance-provenance representation.

It also supplies a declared functional rule:

```text
RelianceProvenanceRule_g : fixed production inputs -> reliance_provenance value.
```

For fixed admitted production inputs, the reliance value is unique. This metadata is not historical source provenance, authority, or a second source designation.

For each produced role the schema also fixes the actual scope, validity window and portability policy by typed constants or total deterministic functions of declared, fixed production inputs. Any anchor is represented in those inputs. Check agreement with the admitted plan and the allowed metadata. No choice at publication, later clock read or implicit validity order is introduced.

The schema is expressed through generic Observation/structural-record role machinery; [Gate Attestation](gate-attestation.md) is a downstream interpretation and this note does not depend on it.

### 12.1.1 Exact attestation producing-side and artifact-view fields

Each attestation-producing role declares `AttestationProducerSide` as exactly
`presenting` or `receiving`, interpreted respectively as `λ⁻(g)` or `λ⁺(g)`.
Its complete production specification also declares one exact
`ArtifactViewDecl`, one payload view and the remaining generic Observation
fields under the fixed selected profile, with declared compatibility with the
attestation's role and schema. The side choice is declared, not inferred from
the verifier or from effective availability. This does not alter the generic `producer_locus`
sort or make any attested proof transcript visible.

## 12.2 Production / portability / delivery anti-collapse

`AttestationProductionSchema` determines successful artifact production and its bounded metadata. `PortableRecordSchema` governs eligibility of a record/artifact form for portability. `Xfer(g)` `Deliver` slots are the exclusive static authorization surface for Gate informational delivery, and `GateDeliveryPlanSet_b` closes those slots to exact episode-specific prospective delivery declarations.

None substitutes for another. In particular, a produced or portable-eligible attestation has no delivery or availability merely from those facts.

---

**Declared prerequisites**

[Boundary Transfer Contract](boundary-transfer-contract.md) · [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Linear Requirement Profile](linear-requirement-profile.md) · [Local Admission Comparison View](local-admission-comparison-view.md) · [Locus](locus.md) · [Observation Artifact](observation-artifact.md)

**Used as a prerequisite by**

[Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Bounded Boundary Record](bounded-boundary-record.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Gate Adequacy](gate-adequacy.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Gate Obligation Opacity](gate-obligation-opacity.md) · [Obligation Provability Frame](obligation-provability-frame.md) · [Pattern Grammar](pattern-grammar.md) · [Pattern Structural Identity](pattern-structural-identity.md) · [Pattern Substitution Interface](pattern-substitution-interface.md) · [Successful Gate Crossing](successful-gate-crossing.md) · [Typed Attestation Requirement](typed-attestation-requirement.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
