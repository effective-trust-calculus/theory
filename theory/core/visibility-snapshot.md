[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Visibility Snapshot

## 1. Purpose

Layer R represents possible execution structure. Layer E determines which
semantic effects commit.

Visibility must not treat every planned node, carrier path, trace entry, or
implementation event as already available to an observer.

For lawful visibility interpretation `P`, a **Visibility Snapshot** supplies the
minimal commit-closed semantic interface needed to derive local availability.

## 2. Snapshot

A profile-relative Visibility Snapshot is:

```text
VS_P = (
  F,
  C,
  X,
  BaseFacts,
  ProducedObs,
  DeliveryCommitments
)
```

where:

```text
F:
  one well-formed FlowGraph or typed-realization-equivalent representation;

C:
  the committed semantic origin and role support selected from one Layer E
  commit-closed prefix;

X:
  the committed typed carriage instances over F;

BaseFacts:
  finite witnessed Base availability facts validated by P;

ProducedObs:
  finite Observation Artifacts produced by committed semantic effects;

DeliveryCommitments:
  finite committed typed delivery records validated by P.
```

`VS_P` is interpreted under `P`. The same committed history **may**
induce different lawful snapshots under different declared profiles, and
each result is judged by the laws of its selected profile. This is a
permissive statement, not a theorem that every `Q` may reinterpret one fixed
`F : FlowGraph[P_R]`, its `Carries_F`, support cores or committed delivery
records. For a pipeline-derived history whose realization-typing certificate
names `P_R`, let `U` be the finite set of views, and `Keys` the finite set of
ingress keys, of the carried items of `X` and of the `_P_R` fields of committed
Observation Artifacts and delivery records. A snapshot under `Q ≠ P_R` over that
history is defined only when `U` and `Keys` are empty; it then validates all
applicable `Q`-specific declarations. When they are nonempty, no snapshot under
`Q ≠ P_R` reads that history: no typed bridge from `P_R` to `Q` is provided, and
used-view agreement `UVA(Q,P_R;U,Keys)` ([Visibility Profile Selection Contract](visibility-profile-selection-contract.md)
§6) is only a necessary screen for a future one. Differing realized
execution problems instead require an explicit surrounding typed
comparison/transport witness. Support-presentation invariance under one
fixed `P` does not itself prove cross-profile reuse.

## 3. Commit closure

`C` and `X` respect [Realization Commit Groups](realization-commit-groups.md).

For an Atomic group, every successful semantic role required by the group is
included together or none is included.

A BoundaryCommit role is crossing-positive only when the corresponding
[Successful Gate Crossing](successful-gate-crossing.md) exists.

## 4. Outcome discipline

A successful commit contributes only the semantic facts, carriage support,
observations, profile-neutral Base-support source roles, and delivery commitments
declared by its contract. Profile-relative Base facts are constructed only downstream
from fixed seed/committed sources and fixed visibility declarations.

A declared failure may contribute only its declared failure fact and any bounded
failure observations or deliveries explicitly included by the failure contract.
It contributes no successful output or successful boundary delivery.

An operational abort that publishes no semantic event contributes no semantic
Observation Artifact, delivery commitment, or successful carriage support.
Reservation release and executor bookkeeping are not Visibility facts.

Derived blockage and implementation logs create no availability unless a
separate committed semantic observation schema explicitly represents them.

## 5. Committed information projection

Define:

```text
F_info^VS
```

as the committed-information subgraph of `F_info` containing only committed carriage
instances in `X` and their committed endpoints.

An unexecuted planned carriage edge is absent from `F_info^VS`.

Presence in `F_info^VS` is necessary support for path-based delivery. It is not
sufficient to create delivery or availability without a declared commitment.

## 6. Source-indexed Base facts

Base availability is generated from exact **Base sources**, not selected after a
snapshot has otherwise been constructed.

Fix before snapshot construction:

```text
VisSeed
```

as one finite **Visibility Seed** of pre-episode semantic source roles, and let:

```text
D_vis
```

be the fixed finite family of application and deployment visibility
declarations. Its Base subfamily consists of exact **visibility Base
declarations**:

```text
BaseDecl(delta) = (
  delta,
  source_selector(delta),
  expected_source_class(delta),
  target_view_role(delta),
  target_locus(delta),
  introduction_schema(delta)
).
```

`source_selector(delta)` names exactly one source role. It is either one exact
seed role in `VisSeed` or one exact structural semantic role of the fixed
execution problem whose committed publication may serve as Base support. It is
not a wildcard, post-hoc query, or search over terminal history.

The current closed **Base source-class** family is:

```text
BaseSourceClass ::= InitialFrame
                  | ObservationProduction
                  | CarrierPresentation
                  | DeclaredBaseSupport
```

The four classes are a disjoint tagged family. Every Base-eligible source role
has exactly one `BaseSourceClass`. `DeclaredBaseSupport` excludes roles already
classified as `ObservationProduction` or `CarrierPresentation` and excludes every
delivery/availability role.

For this classification, a pre-existing Observation Artifact present in the
episode seed is `InitialFrame`: source class records the current episode's Base
introduction route, not the referent's object kind.

where:

```text
InitialFrame:
  one exact pre-episode source in VisSeed;

ObservationProduction:
  one exact committed Observation Artifact production role;

CarrierPresentation:
  one exact committed carrier-presentation role;

DeclaredBaseSupport:
  one other exact committed profile-neutral Base-support publication role
  explicitly named by D_vis.
```

The last class is not an escape hatch for arbitrary committed facts. Its source
must already be an explicit semantic Base-support role of the fixed problem and
must satisfy the selected profile's Base-source eligibility law.

The following are **not** Base-source classes:

```text
DeliveryCommitment
effective delivery / DeliverOcc
an availability derivation or availability witness
planned or uncommitted semantic support
a fact created only by the partially constructed Visibility Snapshot
an implementation log, cache, renderer fact, or executor-local observation
```

In particular, a receiving view first made available by effective delivery does
not thereby become a Base source in the same snapshot. Onward same-episode
delivery uses its derived local availability directly. Re-rooting requires a
distinct Base-eligible semantic source or a separately declared later-episode
initial source.

For one actual seed or committed source `s` selected by declaration `delta`,
Visibility Snapshot owns the typing of two profile-indexed Base-source
operations:

```text
BaseEligible_P(s,delta) : Bool

BaseInterpret_P(s,delta) : BaseFact_P / equivalent finite witness encoding
```

`BaseEligible_P` is the profile-indexed eligibility judgment for the exact pair.
`BaseInterpret_P` is defined only on eligible pairs and must preserve the exact
source/declaration semantic fields below. [Abstract Visibility Interpretation](abstract-visibility-interpretation.md)
does not create a second operation; it requires each profile instance of these
operations to satisfy the interface's representation-compatibility laws.

The eligibility judgment is a pure judgment on the exact pair and the fixed
profile/declarations. It may not read:

```text
some unrelated part of K_rest;
W_H or support-presentation choice;
Avail_P,VS;
a partially constructed BaseFacts family;
a partially constructed snapshot;
implementation or renderer state.
```

The fixed `D_vis` does not obtain a second omission policy. If the selected
source exists and `BaseEligible_P(s,delta)` holds, its Base fact is mandatory. If
the source exists but `BaseEligible_P(s,delta)` fails, snapshot construction
rejects the malformed declaration rather than silently omitting the source.

Every Base fact is therefore one finite source-indexed record:

```text
BaseFact_P(b) = (
  source_ref(b),
  source_class(b),
  base_declaration_ref(b),
  view(b),
  locus(b),
  introduction_schema(b),
  witness(b),
  commit_or_initial_origin(b)
).
```

and contributes:

```text
Base_VS(view(b), locus(b)).
```

The semantic fields of this record are fixed by the exact source/declaration
pair. Only the finite witness encoding may vary under the profile's permitted
representation equivalence.

Same-locus graph adjacency, semantic existence, ownership, authority, causal
ancestry, trace visibility, or a delivery result does not create a Base source
automatically.

## 7. Produced observations

Every `o ∈ ProducedObs` has:

```text
one committed semantic or declared initial origin
one producer locus
one observation schema selected by `ObservationSchema_P`
one immutable artifact view and payload view
```

Production contributes Base availability only when one fixed Base declaration selects the exact committed observation-production source and the selected profile validates that source/declaration pair. The observation schema constrains the interpretation; it does not itself publish a Base fact.

## 8. Delivery commitments

Every `d ∈ DeliveryCommitments` records the complete typed commitment from
[Typed Delivery](typed-delivery.md).

For the selected profile and this snapshot, its delivery-support witness:

```text
support_ref_P,VS(d) : CarrySuppPres_P(F,a_d)
```

is one finite presentation of the exact committed support anchor `a_d` named by
the delivery record. The same commit-closed prefix supplies the snapshot's
committed support-anchor family. The presentation is validated downstream; it is
not part of the Layer E commit record.

A carrier-exact support presentation cites actual committed path incidences in
`X`. A compact support presentation cites the actual committed compact factor of
the realized representation. Snapshot construction does not add an unrepresented
ordinary path merely because the compact factor carries a semantic expansion
witness.

The commitment does not require its source view to be Base-available at snapshot
construction time. Source availability is checked by the least availability
derivation.

## 9. Represented view support

Define `Views_P(VS)` as the least finite set containing every view named by:

```text
BaseFacts
ProducedObs artifact and payload views
committed carriage items in X
DeliveryCommitment source and receiving endpoints
committed boundary records and presentation facts interpreted by P
```

No unrelated view from the profile's global schema universe is inserted merely
because it is less informative under `≼_P`.

This represented support bounds the snapshot's finite availability problem and
the relative private complement in [Observable Slice](observable-slice.md).

## 10. Snapshot construction

Let:

```text
BuildVisibility_P(VisSeed,D_vis,H,K_rest;W_H,R_hist)
```

be the profile interpretation of:

```text
one fixed Visibility Seed VisSeed;
one fixed finite application/deployment declaration family D_vis;
one committed carriage handoff H = (F,A_H) satisfying Layer E Carriage-Support Handoff;
one finite profile-relative support-presentation assignment W_H;
one remaining finite committed semantic handoff K_rest;
one finite, separately supplied historical-reference validation evidence family R_hist (empty when unused).
```

See [Layer E Carriage-Support Handoff](layer-e-carriage-support-handoff.md).

`K_rest` contains committed origins, Observation Artifact publications,
profile-neutral carrier-presentation and Base-support source roles,
DeliveryCommitments, Gate outcomes, and other profile-relevant committed
records. It contains semantic sources, not already-interpreted observer
availability. A selected `InitialFrame` source must already satisfy its applicable source-specific formation contract; `BaseEligible_P` and `BaseInterpret_P` do not authenticate such formation. For a historical delivered-subject reference of §11 that is not resolved by a current origin, `R_hist` supplies the independently established exact reference/origin correspondence required there. It is separate from `K_rest`: it is validation evidence, not current committed semantic handoff data. The construction validates the correspondence for each such actual citation and its committed support, including occurrences of the same closed source in the crossing manifest and support core. Missing or inconsistent required evidence rejects snapshot construction, not the previously committed execution. The evidence family may be encoded or justified by any mechanism establishing the required proposition. It is not a new profile operation, source role, Base source class or snapshot coordinate. It does not add views, permit payload or arbitrary certificate reads, select new references, or supply a new `BaseEligible_P` operand. A successful historical snapshot retains the validated correspondence as associated well-formedness evidence; no particular evidence encoding is required. The five-argument notation `BuildVisibility_P(VisSeed,D_vis,H,K_rest;W_H)` abbreviates the case `R_hist=∅`, and is sufficient when no such historical reference requires this evidence.

For every committed anchor whose presentation is required by the snapshot:

```text
W_H(a) : CarrySuppPres_P(F,a).
```

The construction sets:

```text
X = union { Inc_F(a) | a in A_H }.
```

It does **not** expand compact support presentations into additional FlowGraph
edges. A compact Gate delivery factor remains the committed factor that was
actually represented and committed. Its `ExpandCarry_P` witness belongs to the
support-representation semantics of [Committed Carriage Support](committed-carriage-support.md), not to graph
construction.

**SQ6-T2 fixed-history nonclaim.** For a pipeline-derived handoff, the original carriage and committed support were formed under the exact `P_K=P_R` named in `RTypingCert`. `BuildVisibility_(P_R)` still performs its own Base, source/declaration, schema, delivery, Gate and support validations; identity of `P` is not sufficient for success. The permissive same-history/different-profile language of §2 is bounded: with no carried item and no committed `P_R`-typed field, every `Q` qualifies; otherwise only `Q = P_R` reads the history. This is a recorded loss of expressiveness relative to the pre-SQ6 wording, accepted in place of a carrier-translation interface `κ` and in place of treating used-view agreement as a bridge. It bounds the snapshot operation of current Core; it is not a claim that every future cross-profile interpretation or separately framed comparison is impossible. SQ6 adds no carrier-translation predicate or compatibility theorem. Any asserted lawfulness for a particular `Q` must be independently justified against the unmodified committed core by applicable existing rules. A selected existing Base source that fails `BaseEligible_Q` rejects the input rather than being omitted. Comparison of separately realized executions remains with its own comparison frame.
## 11. Well-formedness

A Visibility Snapshot is well-formed only when:

```text
all referenced origins and carrier roles exist;
all committed carriage incidences are supplied by `H` satisfying Layer E Carriage-Support Handoff;
all delivery support anchors are grounded in H and every required `support_ref_P,VS` is supplied by a profile-relative carriage-support presentation satisfying `CarrySuppPres_P`;
all compact support presentations have semantic expansion evidence satisfying Committed Carriage Support Expansion Coherence without requiring an additional ordinary path in F;
all view and schema judgments satisfy the selected profile's typed relations and declared schema conditions;
a snapshot under `Q ≠ P_R` of a pipeline-derived history uses a history with no carried item and no committed `P_R`-typed field;
all Observation Artifacts have committed or declared initial origins;
all cross-domain delivery support cites committed Gate factors;
all Base facts retain one exact source_ref, BaseSourceClass, Base declaration, and initial-or-committed origin;
every Base fact is the mandatory interpretation of one exact source/declaration pair satisfying `BaseEligible_P`;
every Base-eligible source role has exactly one BaseSourceClass and the source classes are disjoint;
no two Base declarations provide duplicate semantic explanations of the same source/view/locus/schema fact;
no DeliveryCommitment, effective delivery, or availability derivation is used as a Base source;
all Base and delivery facts have finite witnesses;
the represented view support is finite.
```

See [Layer E Carriage-Support Handoff](layer-e-carriage-support-handoff.md) · [Committed Carriage Support](committed-carriage-support.md).

For a delivery that cites an earlier committed non-attestation crossing-record subject through a `BoundArtifact`, the origin/reference-existence requirement may be discharged by independently established evidence supplied in `R_hist` under §10. The evidence must establish the exact correspondence of the actual committed delivery and its support to the cited historical subject, that subject's actual committed origin and publisher, its source-scoped identity and its preserved immutable source typing. In a pipeline-derived handoff the evidence must be consistent with the exact retained admission and realization; it cannot substitute an equal-view subject or a different admission result. This is a condition on the evidence's semantic proposition, not a mandated evidence representation or history-retrieval algorithm. This route does not add earlier events to `C` or earlier publications to `ProducedObs`, grant availability, license ambient history lookup, or permit arbitrary certificate dereferencing by the profile. It does not depend on whether a target seed designates the delivered subject. For all other references retain their applicable existing origin rules. An independently formed initial source has its declared initial origin, not an inferred current production origin. Where that source description names an earlier committed referent, its applicable source-formation evidence establishes that referent and its immutable original origin; this does not create a current committed origin or a second Base fact.

## 12. Scope

A Visibility Snapshot does not:

```text
choose execution order
schedule work
prove execution confluence
grant authority or ownership
create observations from trace display
disclose undeclared payloads
model physical side channels
```

It is an abstract committed semantic prefix against which observer-relative
availability is derived.

---

**Declared prerequisites**

[Committed Carriage Support](committed-carriage-support.md) · [FlowGraph](flowgraph.md) · [Observation Artifact](observation-artifact.md) · [Realization Commit Groups](realization-commit-groups.md) · [Successful Gate Crossing](successful-gate-crossing.md) · [Typed Delivery](typed-delivery.md) · [Typed Semantic Carriage](typed-semantic-carriage.md) · [Visibility Profile Selection Contract](visibility-profile-selection-contract.md)

**Used as a prerequisite by**

[Abstract Visibility Interpretation](abstract-visibility-interpretation.md) · [Aggregate Generator Projection](aggregate-generator-projection.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Declared Episode Carry](declared-episode-carry.md) · [Dynamic Visibility by Typed Reachability](dynamic-visibility-by-typed-reachability.md) · [Execution Theory Boundary](execution-theory-boundary.md) · [Local View Availability](local-view-availability.md) · [Observable Slice](observable-slice.md) · [Visibility Base Source Exactness and Transport](visibility-base-source-exactness-and-transport.md) · [Visibility Snapshot Equivalence](visibility-snapshot-equivalence.md) · [Visibility Snapshot Invariance](visibility-snapshot-invariance.md) · [Visibility Snapshot Support-Presentation Invariance](visibility-snapshot-support-presentation-invariance.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
