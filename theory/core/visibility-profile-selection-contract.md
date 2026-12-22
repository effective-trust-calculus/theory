[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Visibility Profile Selection Contract

## 1. Exact profile identity, upstream of any particular run

A **selected visibility profile reference** `VProfileRef(P)` names one immutable, fully specified instance `P` of a visibility interpretation: its static visibility signature `VisSig(P)` (§2) together with the history-indexed members that [Abstract Visibility Interpretation](abstract-visibility-interpretation.md) adds (§2.4). Equality is exact instance identity, including the fixed schemas, view-language operations, authorized delivery steps, ingress tables, locus-dependent restrictions and static laws; neither a display name nor an unverified digest establishes equality. References are bound to the complete instance through its validated profile identity and must remain comparable without observing a later snapshot.

The profile is selected from *supplied static inputs*. It is not derived from a FlowGraph, committed carriage, a visibility snapshot, or an executor result. This note defines the **selection and static type-formation boundary**, not the downstream visibility semantics. It does not generate resources, capabilities, Base facts, Gate crossings or delivery commitments.

## 2. Static visibility signature

### 2.1 Components

The **static visibility signature** of `P` is:

```text
VisSig(P) = (
  View_P                finite presentation of the profile's view identifiers
  ≃_P                   semantic equivalence of view representations
  family_P, class_P, disc_P
                        typed view-family, view-class and disclosure metadata
  ≼_P                   information preorder
  Compatible_P          view/schema and schema/classification compatibility
  ResView_P             resource-input ingress table (§2.2)
  ItemView_P            declared-item ingress table (§2.2)
  DiscOf_P              finite static disclosure-name ingress (§2.2b)
  DiscInterp_P          first-scope finite disclosure-restriction interpretation (§2.2b)
  ArtifactViewDiscCompat_P
                        static artifact/view disclosure-class compatibility (§2.2b)
  DeliveryTransform_P   finite set of authorized steps, each with a typed domain
  BaseIntroduction_P    Base-introduction witness schemas (schemas only)
  ObservationSchema_P   observation schema language
  DeliverySchema_P      delivery schema language
)
```

These are exactly the components of the [Abstract Visibility Interpretation](abstract-visibility-interpretation.md) signature that can be stated and checked without an execution, a FlowGraph, a committed history or a snapshot. `ResView_P` and `ItemView_P` are the static ingress part of `CarrierPresentation_P`.

### 2.2 Ingress tables

Source vocabularies are owned by their source contracts, not here: resource types by ActionSpec input slots, destination schemas and classifications by projection and local-delivery declarations, carrier types by Gate transfer slots, record schemas by Gate record plans, delivery view roles by closed Gate delivery plans. The static signature refers to them only through **declared type-name keys**, finite identifiers that a source contract states for each item it can emit. The two **visibility ingress tables** are finite partial maps:

```text
ResView_P   : ResourceTypeKey ⇀ View_P
ItemView_P  : ItemKey         ⇀ View_P

ItemKey = (family, type-name key, declared class or ⊥)
family ∈ { LocalDeliverySupport, BoundaryTransfer, GateRecord, GateDeliverySupport }
```

`ResView_P(T)` is the view introduced by presenting a resource carrier of type `T` at an ActionSpec input interface. It is the **ActionSpec input view** of every slot of required type `T` under `P` ([ActionSpec Semantic Contract](actionspec-semantic-contract.md) §4). `ItemView_P(k)` is the one exact view of a declared support or boundary item of key `k`. The `LocalDeliverySupport` key of a local-delivery subdeclaration `(π,δ)` is `(LocalDeliverySupport, destschema_a(π,δ), classification of π)` ([ActionSpec Semantic Contract](actionspec-semantic-contract.md) §13, check V2); the Gate keys are fixed by [Canonical Lifting Fold](canonical-lifting-fold.md) §7.5. A key outside the domain of a table is **untypable** under `P`.

Keys are schema-level. The identities that distinguish one item from another (occurrence, declaration, subdeclaration index, support role, transaction) are reference fields of the item ([Typed Semantic Carriage](typed-semantic-carriage.md) §1), not parts of its view. A finite table therefore types items that carry unboundedly many fresh identities, and every carried item has exactly one view, never a family of views.

A defined entry fixes only the type of an item. It grants no availability, authority, disclosure, delivery or execution read (Abstract Visibility Interpretation §§4.4, 7).

### 2.2a Static classification-label projection for Gate records

The schema/classification arm of `Compatible_P` has **a finite static label**, not a complete artifact classification, as its classification argument. A record-production source supplies a complete immutable classification declaration `c_j` and one declared finite label `ClassLabel(c_j)` of the profile's classification-label vocabulary. The label is determined by the fixed source declaration before the Gate's `G1`/`G2_record` checks; no admission procedure may select it from an actual recipient, committed history, a later visibility result, or the eventual delivered payload. Equal declarations have equal labels, and lawful representation renaming preserves them. The label projection is total on the source declarations permitted by the selected profile.

For a record schema `S_j`, the static check is:

```text
Compatible_P(S_j, ClassLabel(c_j)).
```

This typed check is **only schema/class-label compatibility**. It does not replace validation of the complete `c_j`, including its declared disclosure constraints, exact resolved eligible recipient loci, portability, source/provenance constraints and any profile-defined restrictions, nor the record's separate origin, assurance, view, producing locus, episode scope or identity source. Those remain source-owned record-formation and Gate `G2_record` obligations, with receiving-side eligibility checked at the appropriate Gate source/slot. The view/schema arm of `Compatible_P` remains separate and unchanged. The profile's `class_P` and `disc_P` metadata of a *view* are also distinct from the declared `ClassLabel(c_j)` of an *Observation*.

This projection has no authority, permission, Base or presentation effect and does not add concrete identities or locus sets to the finite static table. For a later delivery source, stored recipient loci are checked as stored; side-relative eligibility is never re-resolved against the importing Gate (Observation Artifact §6), but this sentence does not add a dependency from this upstream signature note to the downstream artifact owner.

### 2.2b Disclosure-name ingress and finite first-scope matching

A source contract names a disclosure class by a static `DName`, or declares `⊥`. Names are independent of the later selected profile; they are not themselves `DisclosureClass_P` values. For each selected profile:

```text
DiscOf_P : DName ⇀ DisclosureClass_P
DiscInterp_P(d) = (Prod_d, Recv_d, Slots_d, Steps_d, Resid_d)
ArtifactViewDiscCompat_P ⊆ DisclosureClass_P × DisclosureClass_P
```

`DiscOf_P` is a finite partial map. Failure to interpret a required declaration fails closed. `DiscInterp_P` is total on the classes reached by `disc_P[View_P]` and `DiscOf_P[DName]`. `Prod` and `Recv` are either explicit `⊤` or finite sets of semantic loci; `Slots` is `⊤` or a finite set of static `(GateSchemaId,TransferSlotId)` pairs; `Steps` is `⊤` or a finite set of finite step-name sequences admitted by `DeliveryTransform_P`; `Resid` is either explicit `⊤` or `Unsupported`. `Unsupported` and `⊥` are not permissions. The compatibility relation takes an **interpreted artifact class** and a **view disclosure class** (`disc_P(v)`) in that order. It does not modify either arm of `Compatible_P` (§2.2a).

**Closed read surface.** Evaluating these finite tables reads only their declared arguments and the exact immutable profile identified by `VProfileRef(P)`. It cannot query an ambient registry, execution frame, mutable state, evaluator, hidden witness, history, or snapshot. An argument such as `v_s` may itself have been obtained by its separate source-typing owner; the table may not redo that computation or broaden its read set. No recursive rules, callbacks or general interpreter are part of the first-scope interface.

**No waiver.** A compatible pair or unrestricted component is a necessary compatibility fact, not permission. It discharges no independently owned source, recipient, scope, assurance, provenance, slot, transformation, authority, commitment, Base, carriage, delivery or availability obligation.

**Frame-relative vocabulary pinning (HOLD-1=1A).** At profile selection, every concrete locus named by `DiscInterp_P` must belong to the admission frame's declared `Λ`; slot pairs must designate actual static Gate schema and slot names and never positioned/fresh identities. This is a *frame-selection check*, not a call made by the frame-free `VStatic(P,w)` judgment. It permits concrete loci only in this separately typed disclosure component; §2.2a's label projection still introduces none.

### 2.3 Static laws

`VStatic(P,w)` holds exactly when `VisSig(P)` satisfies:

```text
S1  ≃_P is an equivalence and every VisSig operation respects it      (AVI §4.1)
S2  ≼_P is reflexive and transitive modulo ≃_P                        (AVI §4.2)
S3  views of unrelated families are incomparable and incompatible
    except through an explicit typed rule of P                         (AVI §4.3)
S4  step non-amplification: for every authorized step t and every
    v ∈ dom(t),  t(v) ≼_P v                                            (AVI §6, step level)
S5  schema formation: every schema of ObservationSchema_P,
    DeliverySchema_P and BaseIntroduction_P is a finite ≃_P-closed set
    of views; Compatible_P is a finite relation over views, schemas and
    declared classifications
S6  ingress well-typing: every value of ResView_P and
    ItemView_P lies in View_P, and the tables respect ≃_P
S7  family_P, class_P and disc_P are total on View_P
S8  DiscOf_P is a finite partial ingress map; DiscInterp_P is total on
    the reached disclosure classes with correctly typed explicit components;
    ArtifactViewDiscCompat_P is a finite relation on those classes; all
    steps and static slot names have the correct finite sorts
```

The witness `w` is the finite table presentation of `VisSig(P)`.

**Lemma SEQ-NA.** If `VStatic(P,w)` holds, every finite sequence `t_1,...,t_n` of authorized steps whose typed domains compose at `v` satisfies `⟦t_1;...;t_n⟧_P(v) ≼_P v`.

*Proof.* Induction on `n`. For `n = 0` use reflexivity (S2). For `n+1`, let `u = ⟦t_1;...;t_n⟧_P(v)`; then `t_(n+1)(u) ≼_P u` by S4 and `u ≼_P v` by hypothesis, so transitivity (S2) gives the claim. □

The laws mention no FlowGraph, `Realize`, `BuildVisibility_P`, committed history or snapshot. `VStatic` neither presupposes nor establishes lawfulness of the history-indexed members (§2.4).

### 2.4 History-indexed remainder

`BaseEligible_P`, `BaseInterpret_P`, `CarriageSupportPresentation_P`, `CarriageSupportTransport_P`, and the part of `CarrierPresentation_P` outside the ingress tables, form the **history-indexed remainder** of `P`. They are members of the same immutable instance and are pinned by `VProfileRef(P)`, but admission neither inspects nor checks them. Their laws (Abstract Visibility Interpretation §2.1 and §§5, 8–12, 15) are downstream instance checks owned by that note.

## 3. Finitary static profile class

A profile instance `P` is **finitary-static**, written `P ∈ FinStat`, when:

```text
View_P is finite and given by its identifiers;
≃_P, ≼_P, Compatible_P, family_P, class_P and disc_P are finite tables;
every authorized step is a finite map on its finite typed domain;
every schema is a finite set of views;
ResView_P, ItemView_P, DiscOf_P, DiscInterp_P and
ArtifactViewDiscCompat_P are finite tables.
```

For `P ∈ FinStat`, `VStatic(P,w)` is decidable by exhaustive check of S1–S8 over the tables. No external checker, solver or soundness root is involved, and `w` is the table presentation itself.

**Current-Core restriction.** A Complete Admission Frame of current Core selects `P_K ∈ FinStat`. `FinStat` is an intentionally restricted construction class for current-Core admission, not the extent of ETC visibility semantics. Its views are reusable semantic view descriptions, types that many items may share, not content-dependent or identity-dependent views; identities and declaration contents ride as reference fields of items (§2.2). A profile outside `FinStat`, for example one whose views are indexed by an unbounded family or whose steps are given as programs, is outside current-Core admission. Admitting one would require a declared checker and a declared soundness root for checker acceptance, in the checker-acceptance discipline of the CCC-Q3-F1 Research finding, where acceptance establishes the acceptance fact and not the semantic claim. No such route is provided here. The restriction keeps admission-time typing a finite table computation and excludes a general evaluator inside admission. The general permission of Abstract Visibility Interpretation §11 for profiles without a globally finite view universe is unchanged for visibility semantics; it does not extend to a profile selected for current-Core admission. Whether the implementation reference visibility profile lies in `FinStat` is not checked here.

**Profile selection check (O1-PIN; HOLD-1=1A).** Independently of `VStatic(P,w)`, selecting this fixed profile for a Complete Admission Frame checks concrete locus membership in the frame's declared `Λ` and static Gate slot name validity. Failure rejects profile selection. Neither this operation nor `VStatic` may inspect committed or ambient state.

## 4. Two static reference instances

These instances discharge the static stratum only. They are not claimed to satisfy the history-indexed laws of §2.4.

**Point profile `P_•(N)`.** Let `N` be a finite vocabulary of declared resource-type keys, boundary-item keys, schema names and classification labels. Then:

```text
View = {•};  ≃, ≼ = identity;  one family and one class;
disc(•) = c_•, one fixed disclosure class chosen with the instance;
DeliveryTransform = { id };  every schema name of N denotes {•};
Compatible relates • and every schema of N to every classification of N;
ResView and ItemView map every key of N to •.
DiscOf = ∅;
DiscInterp(c_•) = (Prod=∅, Recv=∅, Slots=∅, Steps=∅, Resid=Unsupported);
ArtifactViewDiscCompat = ∅.
```

S1–S8 hold by inspection for this completed **static** point signature. The sole reached disclosure class is `c_•`; its interpretation uses correctly typed empty locus, static-slot and step-sequence sets and the permitted `Unsupported` residual. No disclosure permission is conferred. `SEQ-NA` remains a separate static law, and O1-PIN profile/frame selection is a separate judgment; neither follows just from S1–S8. History-indexed lawfulness still requires an explicitly constructed complete visibility interpretation. An instance whose mandatory source requires a non-bottom disclosure name needs a separately formed and pinned profile, not silent permission from this default-deny variant.

**Two-view redaction profile `P_red`.** Views `{Full, Red}` of one family, with `Red ≼ Full`; steps `id` and `redact` (`Full ↦ Red`, `Red ↦ Red`); schemas `S_Full = {Full}` and `S_Red = {Red}`. This is an illustrative **S1–S7 partial static sketch**, not yet a formed S8/`VStatic` instance without disclosure-class interpretation. S1–S7 hold, and the step `unredact` (`Red ↦ Full`) would violate S4. A variant adds one resource view and a `ResView` entry for a declared resource type.

The SQ6-R3 finite witness checks both instances mechanically, including Lemma SEQ-NA on every step sequence of length at most four (S20 SQ6-R3 Research finding).

## 5. Declaration formation and continuity

The selection contract supplies the immutable profile instance and its static witness to each source-owned static check. The checks that together make up the static realizability typing `RTypeOK` ([Canonical Lifting Fold](canonical-lifting-fold.md) §3.1) are:

```text
VDeclOK(P_K,a,w_K)   ActionSpec Semantic Contract §13:
                     V1 projection schema formation,
                     V2 local-delivery subdeclaration typing, including
                        the support item's view,
                     V3 input-view ingress;
G1(b,P_K)            Canonical Lifting Fold §7.5: Gate item typing and
                     Gate record schema formation;
G2(b,P_K)            Canonical Lifting Fold §7.5.1: Gate delivery source,
                     receiving view, transform and record-artifact fields.
```

None of them is a recursive appeal to this note. `G1` types the carried
items, while the S28 Gate-owned Deliver ViewSpec and `G2` explicitly
form and check receiving views, transforms and complete record production.
This paragraph updates the historic SQ6-R3 description
of the S28 gap. The selected profile is not a Gate authorization grant.

The Complete Admission Frame selects `VProfileRef(P_K)` and retains `VStatic(P_K,w_K)` before Layer K admits any Atom or Gate. Every Layer R frame realizing that admitted result retains the **same** exact reference: `VProfileRef(P_R) = VProfileRef(P_K)`. Every episode frame of one residual-staging or frozen-episode protocol carries the same binding (Frozen Episode Protocol §2; owner choice OC-3, adopted in the scoped Option A decision). A distinct profile is not a post-admission choice. Transporting an already validated declaration to another profile would require a separate admitted and audited compatibility theorem, which is not provided here.

A profile may have an empty optional local-delivery language, and a graph may later carry no items. Neither emptiness erases the selected profile identity nor proves that a visibility snapshot exists.

### 5.1 Gate Deliver support type-name key

For `GateDeliverySupport`, the type-name key declared by the closed Gate
plan is *exactly* the slot's `destschema_s`, formed statically by the Gate
`Deliver` ViewSpec. Thus its ingress key is
`(GateDeliverySupport,destschema_s,class(s))`; this types the **support item**,
not `v_s` or `w_s`. The support-role identity is the distinct structural
`sup(b,DeliveryDeclarationId(b,s))`. No `ItemView` entry thereby supplies
source view, effective delivery, or new authority. The source/receiving views
are fixed by BTE §8.1 and statically checked by CLF §7.5.1. This statement
supersedes any reading of §2.2 under which a bare undeclared
`delivery_view_role_b(s)` may be chosen by the lifting procedure.

## 6. Used-view agreement

For a finite set `U` of view identifiers and a finite set `Keys` of ingress keys, profiles `Q` and `P` are in **used-view agreement on `(U,Keys)`**, written `UVA(Q,P;U,Keys)`, when:

```text
U ⊆ View_P and U ⊆ View_Q, as presented identifiers;
≃, ≼, family, class and disc of Q, restricted to U, coincide with those of P;
every schema of P that meets U has a schema of Q with the same name and the
  same intersection with U, with the same Compatible judgments on U;
every authorized step of P whose domain meets U is an authorized step of Q
  with the same action on U;
for every resource-type key T ∈ Keys: ResView_Q(T) = ResView_P(T);
for every item key k ∈ Keys:          ItemView_Q(k) = ItemView_P(k).
```

`UVA(P,P;U,Keys)` holds for every well-typed use: every `U ⊆ View_P` and every `Keys` in the domains of the ingress tables of `P`. `UVA(Q,P;∅,∅)` holds for every `Q`. For `FinStat` profiles `UVA` is a finite check.

**`UVA` is a necessary screen, not a bridge.** It compares two profile instances on shared presented identifiers. It does not establish that a view of `P` and the same-named view of `Q` have the same meaning, supplies no coercion from `CarriageItem_P` to `CarriageItem_Q`, and transports none of the history-indexed members. Abstract Visibility Interpretation §4.3 leaves comparison between distinct view universes to an explicit typed bridge, owned by the disclosure comparison frame of Locus-Indexed Disclosure Projection. A future bridge that identifies views across profiles by presented name must at least satisfy `UVA` on the used views and keys; a bridge with an explicit renaming witness must satisfy `UVA` after that renaming is applied. `UVA` alone permits no read of items or committed fields typed under `P_R` by a snapshot under `Q` ([Visibility Snapshot](visibility-snapshot.md) §2; owner choice OC-5, adopted in the scoped Option A decision).

---

**Declared prerequisites**

[Semantic View and Disclosure Class](semantic-view-and-disclosure-class.md)

**Used as a prerequisite by**

[Abstract Visibility Interpretation](abstract-visibility-interpretation.md) · [ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Canonical Realization](canonical-realization.md) · [Complete Admission Frame](complete-admission-frame.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Gate Transaction Determinacy](gate-transaction-determinacy.md) · [Layer R Realization Contract](layer-r-realization-contract.md) · [Lifting Termination and Decidability](lifting-termination-and-decidability.md) · [Observation Artifact](observation-artifact.md) · [Realization Soundness](realization-soundness.md) · [Realized Execution Problem](realized-execution-problem.md) · [Typed Admission Equivalence](typed-admission-equivalence.md) · [Typed Semantic Carriage](typed-semantic-carriage.md) · [Visibility Snapshot](visibility-snapshot.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
