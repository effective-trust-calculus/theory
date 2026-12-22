[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)


# Layer R Realization Contract

## 1. Place in the pipeline

Layer R is the semantic realization layer:

```text
Pattern proposal
  -> Layer K admission
  -> admitted Pattern structure and staged ledger
  -> Layer R realization
  -> FlowGraph
  -> Layer E execution
  -> committed semantic trace
```

Layer R converts finite admitted contracts into a finite typed execution object.
It does not execute those contracts.

## 2. Realization input

A realization episode receives:

```text
RInput = (K, KLedger, RFrame)
```

where:

```text
K:
  one admitted Pattern structure

KLedger:
  the corresponding staged admission ledger

RFrame:
  fixed realization profile, typed name supply, representation rules,
  and any ratified implementation-neutral encoding parameters
```

Call `RFrame` the **Layer R realization frame**. Its realization profile is one component
of that frame alongside the typed name supply and representation/encoding
parameters; `RFrame` is therefore not identical to the realization profile.

**Encoding-parameter naturality (EP-GUARD).** A ratified implementation-neutral
encoding parameter may use admitted semantic identities and realization names
only by:

```text
field access and copying;
equality tests within one sort;
finite set and map operations indexed by identities or names;
relations and orders carried as data in K, KLedger or RFrame, including the
  order of the typed name supply;
least fixed points of monotone operators built from these.
```

It may not read the raw spelling or encoding of an identity or realization name,
order identities by raw value, perform structural-path arithmetic, or consult an
identity-keyed table not carried in `K`, `KLedger` or `RFrame`. Ratifying a
parameter includes checking this condition. The reference frame of §7 makes
only its P4 and FC1 reference-encoding choices, stated per role family and key
kind, and satisfies it.

EP-GUARD constrains how one frame's parameters read identities. It does not by
itself make two frames correspond. When realizations of correspondingly related
admitted results are compared, an identity-neutral parameter is compared
literally, and an identity-bearing parameter (a map, relation or order keyed by
or valued in identities that the correspondence moves) is compared only after
transport by that correspondence.

`K` and `KLedger` must describe the same successful Layer K result.

### 2.1 Fixed selected-profile continuity and staged formation

A valid `RInput=(K,KLedger,RFrame)` retains exactly the selected visibility-profile instance of the Complete Admission Frame that produced `(K,KLedger)`:

```text
VProfileRef(P_R) = VProfileRef(P_K) = AFrame.VisibilityProfileBinding.ref
RFrame = (realization_profile, name_supply, encoding_rules, ExactAdmissionFrameRef(AFrame), VProfileRef(P_R), ...)
```

The exact `AFrame` reference in `RFrame` must be verified as the frame that yielded the particular admitted `(K,KLedger)`, not merely a frame with a matching display label. Verification is by re-admission: re-running [Canonical Lifting Fold](canonical-lifting-fold.md) on the referenced frame and Pattern, under the result and uniqueness conditions of Lifting Termination and Decidability §2 and with effective replay of all reached verdicts from retained fixed inputs without new queries or oracle calls, must reproduce `(K,KLedger)` up to Typed Admission Equivalence. The binding is therefore exact modulo that equivalence. Layer R does **not** select a fresh profile after admission. Changing this exact identity requires new admission or a separately proved admission-preserving profile transport, not offered by SQ6-T2. The upstream static signature and independently validated `VStatic(P_K,w_K)` witness are owned by [Visibility Profile Selection Contract](visibility-profile-selection-contract.md); full downstream snapshot lawfulness is neither assumed to follow from that witness nor a prerequisite for *choosing* the frame.

Formation proceeds in distinct stages:

1. **Pre-frame:** check the selected immutable profile instance and validated static witness, and confirm `RTypeOK(K,KLedger,P_K)` ([Canonical Lifting Fold](canonical-lifting-fold.md) §3.1), which every admitted result satisfies by Lemma ADM-RTYPE there; this does not examine any unconstructed graph.
2. **Construction:** use a fixed `RFrame[P_R]` to emit finite prospective structure and *source-owned* exact carriage descriptors. No Base fact, delivery success, future resource payload or observer availability is manufactured.
3. **Output validation:** on a completed `(F,RF)`, check `CarriageChecked(F,P_R)` via [Typed Semantic Carriage](typed-semantic-carriage.md), [FlowGraph Edge Semantics](flowgraph-edge-semantics.md) §3.5, F-WF13 and source-specific admitted/Boundary contracts. Failure rejects the claimed successful output; it does not silently retag the graph.
4. **R-to-E binding:** the independently checkable `RTypingCert` of [Realized Execution Problem](realized-execution-problem.md) binds that exact admission frame, realized pair, profile instance and output-check evidence. It must exist even when the carriage relation is empty.

A successful Layer R result supplies the completed object for the third check; an unvalidated raw candidate must not be called a sound realized output. No validly admitted result is rejected on typing grounds: canonical realization rejects for typing exactly when `RTypeOK` fails (Canonical Realization §1), and stage 3 then succeeds by Lemma CR-TYPE. [Reference Realization Existence](reference-realization-existence.md) supplies successful construction with a well-formed graph for every admitted result under the selected `RFrame_ref[P_K]` of §7. For another well-formed frame, construction satisfiability remains the open all-frame obligation of S30 (formerly S20 SQ5, SQ12); arguments over arbitrary frames still require a successful-realization premise. The raw graph's `FlowGraph[P_R]` notation is a typing judgment under a retained certificate; it does not encode the profile into an edge or infer it from graph contents.

Nonempty actual carriage must have both a lawful kind upper bound and its source-owned exact item/contract license. Empty-permitted kinds remain empty-permitted. A typed *prospective* `PlannedResourceSupply` descriptor is not future content. Complete profile laws involving actual snapshot construction are checked at their downstream owner; Layer R does not compute them.

## 3. Realization output

A successful realization returns:

```text
Realize(RInput) = (F, RF)
```

where:

```text
F:
  one finite typed FlowGraph

RF:
  the realization-footprint index connecting admitted origins to
  their complete Layer R representations
```

The output is potential semantic execution structure. It is not proof that any
planned action, transfer, or Gate crossing completed.

## 4. Semantic preservation

Layer R must preserve every admitted semantic commitment relevant to later
execution or privacy reasoning, including:

```text
source Pattern positions
ActionOccurrence and Gate-evaluation origins
local loci and boundary interface loci
capability authority-reservation and terminal-disposition obligations, including
  the failure-class Spend/Release profile fixed by each ordinary occurrence
ownable capability transfer-claim obligations and their exact inducing transfer slots
resource input and planned-output bindings
planned version succession and resource derivation
primary authority and projection plans
Boundary Transaction atomicity
constructor control dependencies
typed information-carriage declarations
```

Representation may change. Meaning may not.

## 5. Non-invention

A realizer may not invent:

```text
an unadmitted ActionOccurrence
an unadmitted Boundary Transaction
new authority
new resource ancestry
new classified projection
new Gate boundary
new carrier movement
new semantic dependency not licensed by admitted Pattern-constructor
attachment, one admitted Action Occurrence contract, or one admitted Boundary
Transaction plan
```

A dependency's semantic prerequisite meaning includes its **same-group**
causal order, not merely its quotient commit-group prerequisite. In particular,
node co-location may not be defended solely by observing that the resulting
operation still has one commit-group event: it must not silently add an
unlicensed strict `F_dep` prerequisite. For the fixed P4 reference-node discipline,
the declaration-node privacy discipline in [Action Occurrence Realization](action-occurrence-realization.md) §7
is a sufficient guard on the three P4 plan families.

The **intended all-frame criterion** for "licensed" is that a strict `F_dep`
precedence between the hosts of two semantic roles be the transitive composition
of dependencies licensed, role to role, by the three sources listed above. This
is an open obligation (S30, formerly S20/SQ5), not yet a checked well-formedness clause: its
source-role prerequisite graph (including the non-SQ1 edge families), role-host
readout, F-WF check and order-reflection theorem are not established here.

Fresh `NodeId`, `EdgeId`, `CommitGroupId`, and representation-only names are
permitted under the typed name discipline.

## 6. No premature commitment

Realization does not publish:

```text
live planned resource outputs
committed V or D_res facts
spent capabilities
primary authority mutations
projection artifacts
Successful Gate Crossings
```

It represents the conditions and operations under which those effects may later
commit.

## 7. Representation freedom

A valid representation may use:

```text
one origin node plus typed annotations
one origin node plus satellite nodes
explicit carrier-interface nodes
explicit structural branch or join nodes
indexed side tables faithfully projected into the graph interface
```

provided it satisfies the current realization profile and preserves the complete
[Realization Footprint](realization-footprint.md).

The **P4 reference-node discipline** is a representation rule that an `RFrame`
may select (S20-P4). Under it, every declaration-indexed mutation-plan,
projection-plan and local-delivery-support role is hosted alone on its own
`SemanticSupport` node; every projection with an admitted non-input source has
its own occurrence-owned source-reference interface `srcproj_R(τ,π)`; and no
node hosts roles of two owners ([Action Occurrence Realization](action-occurrence-realization.md) §7,
[FlowGraph Node Families](flowgraph-node-families.md) §§4–5, [Realization Commit Groups](realization-commit-groups.md) §2.1,
F-WF8d). The current reference realization profile selects it (S20 decision
D-P4-5). A frame that does not select it remains bound by the non-invention
clauses of §5.

Write `RFrame_ref[P]` for the **reference realization frame** over a selected
visibility profile `P`: the current reference realization profile with the P4
reference-node discipline, the canonical typed name supply and encoding
parameters, the exact admission-frame reference and `VProfileRef(P)`. [Reference Realization Existence](reference-realization-existence.md) proves that canonical realization of
every validly admitted result succeeds with a well-formed graph under this
selected `RFrame_ref[P_K]`, at its exact current-Core scope. For another well-formed frame, existence of a successful
realization is not asserted.

The exact Gate-to-authorized-Relocate-resource-consumer semantic prerequisite is required by Boundary Transaction Realization §5 and FlowGraph Well-Formedness F-WF9 **in every lawful realization frame**. The single direct keyed `BoundaryOutput` realizing that prerequisite is only the reference-frame encoding selected here. This statement does not assert existence for arbitrary other frames or grant any new refinement kind.

**Selected discrete reference encoding (FC1; RS-(E) successor).**
`RFrame_ref[P_K]` fixes an injective host assignment over *distinct required
semantic roles* by exact `(origin owner, role family, declaration key)`.
Repeated references to an identical role are one role before allocation (for
example a projection source that is literally an admitted input role). Every
required incidence receives one direct edge per exact semantic key; the
reference introduces no optional path refinements, co-hostings across distinct
roles, or optional structural grouping nodes. In particular it chooses one
`PlannedResourceOutput` edge per output slot, meeting the general constructor's
`at least one` rule. Other lawful realization frames retain their separately
validated representation freedom. This fixes the reference *witness*, not a
universal node-bijection mandate for all realizations.

## 8. Determinacy

For fixed well-formed `RInput`, including its `P_R` typing index, valid canonical realizers return
the same outcome and, on `Success`, agree up to [Typed FlowGraph Isomorphism](typed-flowgraph-isomorphism.md)
(Canonical Realization Uniqueness).

Fresh graph names and harmless packaging may differ. Origin, locus, dependency,
carriage, boundary, and commit-group semantics may not.

## 9. Scope boundary

Layer R decides:

```text
how admitted semantic structure is represented for execution
```

It does not decide:

```text
which ready node executes first
which planned operation ultimately succeeds
what semantic trace is committed
what a particular locus may observe
whether physical side channels exist
```

---

**Declared prerequisites**

[Admission Determinism](admission-determinism.md) · [Admitted Pattern Structure](admitted-pattern-structure.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Lifting Termination and Decidability](lifting-termination-and-decidability.md) · [Staged Admission Ledger](staged-admission-ledger.md) · [Typed Admission Equivalence](typed-admission-equivalence.md) · [Typed Semantic Carriage](typed-semantic-carriage.md) · [Visibility Profile Selection Contract](visibility-profile-selection-contract.md)

**Used as a prerequisite by**

[Canonical Realization](canonical-realization.md) · [FlowGraph](flowgraph.md) · [Realization Footprint](realization-footprint.md) · [Realization Soundness](realization-soundness.md) · [Realized Execution Problem](realized-execution-problem.md) · [Reference Realization Existence](reference-realization-existence.md) · [Within-Episode Attestation Independence](within-episode-attestation-independence.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
