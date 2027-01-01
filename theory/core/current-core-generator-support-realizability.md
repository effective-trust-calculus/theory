[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Current-Core Generator Support Realizability

## 1. Statement

Fix the declared [Closed ETC Primary Effect Signature](closed-etc-primary-effect-signature.md) and write:

```text
C_ord = {LS, LE, LC, DA, PO}
C_gen = C_ord union {DC}.
```

For a committed semantic object `x`, `Supp_gen(x) = { G | Pi_G(x) != empty }`
as in [Generator Coordinate and Generator Instance](generator-coordinate-and-generator-instance.md).

**Theorem.** In the bounded existential construction below all five conclusions hold. Section 5.1 specifies the previously implicit record choices.

```text
(R-ORD)
  For every S subseteq C_ord there exist a locus lambda, a Complete Admission
  Frame F_S, and a finite well-formed ordinary ActionSpec a_S such that the
  one-Atom Pattern Atom(a_S) at lambda fully admits under F_S, its
  pipeline-derived execution-closed problem has one Independent group, that
  group has a terminating run with semantic outcome Success, and the completed
  occurrence tau_S satisfies

    Supp_gen(tau_S) = S.

(R-BT)
  For every S subseteq C_ord there exist distinct loci lambda- != lambda+, a
  Gate schema g*, and a Complete Admission Frame whose declared verdict function
  answers YES to g*'s declared query, such that Gate(g*, Atom(a_S)) with a_S
  applied at lambda+ fully admits, realizes to one Atomic group with a valid
  AtomicClosure, has a terminating run with semantic outcome Success, and the
  committed transaction object satisfies

    Supp_gen(BTxnCommit(b_S, chi_S)) = S union {DC}.

(CUBE)
  Every U subseteq C_gen is the generator support of one successful Current-Core
  semantic object: an ordinary Action Occurrence when DC notin U, and a committed
  Gate-flat Boundary Transaction when DC in U.

(ND)
  For every G in C_gen, Current Core admits a valid completed pure G instance.
  Current Core, quantified over its full ordinary schema language and its
  admissible frames, is therefore coordinate-nondegenerate in the sense of
  Six-Coordinate Irredundancy section 1.

(IRR)
  Consequently, by Six-Coordinate Irredundancy, no coordinate G can be
  expressed by a finite G-free trace, even one using any combination of the
  other five coordinates, under coordinate-preserving trace equivalence.
```

See [Six-Coordinate Irredundancy](six-coordinate-irredundancy.md).

The theorem is existential. It quantifies over frames and schemas that the
construction chooses; it does not claim that every frame, profile, or Gate
schema realizes every support.

**Proof route.** Sections 2–4 give the ordinary supports. Sections 5–6 realize the remaining supports by choosing the exact receiving-side member and the same complete point interpretation throughout each run.

**Identity-source analysis.** The strict represented-source reading of [Realized Execution Problem](realized-execution-problem.md) §2.3 requires the following sources, given in the cited definitions. The table isolates that requirement alone. Its positive cells assume all other obligations, including record formation where applicable.

- `GateRecordObsIdClaim_b(j*)` for the crossing record
  ([Boundary Transaction Envelope](boundary-transaction-envelope.md) §§10.3–10.4);
- `ProjObsIdPlan_{τ_S}(π)` for the contained projection artifact when `PO ∈ S`
  ([Action Occurrence](action-occurrence.md) §5).

| Part | Declared policy suffices | Strict, neither source | Strict, record claim only | Strict, both sources |
|---|---|---|---|---|
| R-ORD (32) | source requirement met | source requirement met | source requirement met | source requirement met |
| R-BT, `PO ∉ S` (16) | source requirement met | proof-incomplete: crossing-record identity | source requirement met | source requirement met |
| R-BT, `PO ∈ S` (16) | source requirement met | proof-incomplete | proof-incomplete: contained projection `ObservationId` | source requirement met |
| CUBE, `DC ∉ U` (32) | source requirement met | source requirement met | source requirement met | source requirement met |
| CUBE, `DC ∈ U`, `PO ∉ U` (16) | source requirement met | proof-incomplete | source requirement met | source requirement met |
| CUBE, `DC ∈ U`, `PO ∈ U` (16) | source requirement met | proof-incomplete | proof-incomplete | source requirement met |
| ND, IRR | source requirement met | ordinary sources suffice; DC proof-incomplete as written, since every §5 witness carries `j*` | source requirement met, using the R-ORD singletons and the DC witness `S = ∅` | source requirement met |

The ordinary groups are outside this Atomic-closure requirement. In this table a proof-incomplete cell identifies a missing represented identity source. The last column concerns identity supply alone. Section 5.1 independently verifies the selected record member.

## 2. Coordinate gadgets

A **coordinate gadget** is one of the following schema fragments. In every
construction below, distinct gadgets use pairwise-distinct schema-local slot
identifiers, resource bindings, authority-use roles, requirement slots, and
declaration identities.

```text
g_LS  one Fresh output y_LS; no Rel incidence.

g_LE  one input x_LE with Disp = Retire; no Rel incidence.

g_LC  one input x_LC with Disp = Borrow, one Fresh output y_LC,
      and Rel = {(x_LC, y_LC)}.

g_DA  one AuthMut declaration m with TransformSrcSlots(m) = {q_m},
      |AuthOut_a(m)| = 1, dom_m the unique bijection, one authority-use role
      u_m assigned to q_m and declared Action-wide (u_m in UseAct_a), and an
      output capability envelope dominated by the selected source token under the declaration's governing frame.

g_PO  one input x_PO with Disp = Borrow and no Rel incidence, and one projection
      declaration pi with source x_PO, a fixed constant projection function, a
      declared classification, and local recipient scope at the producer locus;
      any authority-use role of pi is declared in UseProj_a(pi) and assigned to
      its own requirement slot q_pi, distinct from q_m.
```

No input or output slot of any gadget declares an authority-use role, so
`UseIn_a(x)` and `UseOut_a(y)` are empty for every slot.

For `S subseteq C_ord`, `a_S` is the schema whose static families are the
disjoint union of the gadgets indexed by `S`, with:

```text
UseAct_a = {u_m} if DA in S, and empty otherwise;
Evid_a = Aux_a = ExecIn_a = Fail_a = empty;
FailAuthRule_a the unique empty map;
Sem_a total, deterministic and constant:
  Success(output contents fixed per Out_a,
          projection payloads equal to their constant projection functions,
          ());
Sem_a declared quotient-native over Rep_a.
```

`a_S` is well-formed by [ActionSpec Semantic Contract](actionspec-semantic-contract.md) section 19: all
families are finite and typed; there is no Advance or Preserve; `Rel_a` is typed;
every authority-use role lies in exactly one requirement slot and in exactly one destination family, `u_m` in `UseAct_a` and each role of `pi` in `UseProj_a(pi)` (section 10); the
one `AuthMut` declaration is local, has a nonempty output family, allocates a
fresh output token and has no transforming-source overlap (section 12); the one
projection declaration is explicit and produces one artifact on Success (section
13); `Sem_a` is deterministic over explicit inputs and quotient-native (sections
15.1-15.4); constant projection payloads satisfy the coherence law of section
15.5. `Rel_a subseteq In_a x Out_a` is bipartite, so no schema-local cycle can
arise.

For `S = empty`, every family of `a_empty` is empty, `Req_a` is empty because
`Use_a` is empty (section 10), and `Sem_a = Success((),(),())`.

## 2a. A complete point visibility interpretation for these witnesses

The static point signature `P_•(N)` in [Visibility Profile Selection Contract](visibility-profile-selection-contract.md)
§4 is **not**, by itself, a lawful visibility interpretation. For the particular
finite witness language of this theorem we now construct the missing history-
indexed members. Denote the resulting *complete instance* by
`P_•^wit(N)`. Its `VisSig` is exactly the **completed** `P_•(N)` of Visibility Profile Selection Contract §4, including `DiscOf=∅`, `DiscInterp(c_•)=(∅,∅,∅,∅,Unsupported)` and empty `ArtifactViewDiscCompat`; its successor `VProfileRef` binds both
that static signature and every member below. We never infer this completion
from `VStatic` alone.

Choose the witness vocabulary `N` to contain exactly the resource-type keys,
projection-observation schemas and classification labels occurring in `a_S`,
the bounded Gate record keys and classification labels actually required by
`g*` in §5, and one Base-introduction witness schema `B_•`. Every view
position in those finite schemas denotes the single reusable, opaque view
`•`. In particular, view identity is **not** a payload value, observation
identity, resource identity, Gate witness, or obligation body. Required
record schemas are bounded to the explicit structural fields allowed by
[Gate Schema](gate-schema.md) §§11–13; no obligation-body or evaluator-interior field is
selected. The witness language has **no local-delivery subdeclaration and no
`Xfer` `Deliver` slot**, so we select no delivery schemas and no
`LocalDeliverySupport` or `GateDeliverySupport` ingress keys. An attempt to
admit such a declaration against this profile fails the corresponding source
check instead of relying on an undefined downstream operation. The identity
view transformation is the only authorized step.

The history-indexed members are the following **exact functions on the
compatible finite committed histories**, not callbacks allowed to inspect
unrelated state:

```text
WitnessCompletePoint(N):
  VisSig = P_•(N), with BaseIntroduction = {B_•}, DeliverySchema = ∅

  CarrierPresentation:
    on one exact, declared carrier-presentation source that is either an
    actual initial seed presentation or a committed publication, of a type
    in dom(ResView) or dom(ItemView), introduce only its assigned opaque view
    • at its declared locus; introduce no other view. Merely admitting a
    resource, owning a carrier or realizing an edge is not presentation.

  BaseEligible(s,delta):
    true exactly if delta is an exact fixed Base declaration selecting s;
    delta.introduction_schema = B_• and delta.target_view = •;
    s has one of the four allowed, disjoint BaseSourceClass tags; s is an
    existing InitialFrame seed or an actually committed source of that tag;
    its declared target locus and source-kind fields agree with delta;
    for DeclaredBaseSupport, the designated structural support publication
    is explicitly present. Otherwise false (invalid selected pairs reject).

  BaseInterpret(s,delta), for eligible pairs only:
    the *unique* finite BaseFact( source_ref=s, source_class=class(s),
      base_declaration_ref=delta, view=•, locus=delta.target_locus,
      introduction_schema=B_•, witness=(s,delta,class(s),origin(s)),
      commit_or_initial_origin=origin(s) ).

  CarriageSupportPresentation(F,a):
    for a committed *path* anchor of a graph typed by this profile, the
    canonical finite record (exact anchor a, exact CommitGround, complete
    CarrySuppCore(F,a), ordered exact incidence list Inc_F(a)); never
    fabricate a support anchor from adjacency or a mere plan.
    Compact Gate-delivery anchors are outside this witness language because
    there is no typable Gate Deliver plan. Other unsupported inputs reject.

  CarryExactDesc(F,a):
    for that path anchor, its already-realized exact ordered incidence list
    and the entire preserved CarrySuppCore(F,a).
  ExpandCarry:
    pair the canonical presentation with that exact path description;
    no extra materialized path or new semantic event is introduced.
  CarriageSupportTransport(R):
    on *already-lawful* typed correspondence arrows preserving the exact
    anchor/incidence account and protected support core, carry the canonical
    record and path description by that arrow. Identity, inverse, and
    composition are inherited from the supplied lawful arrow; an arrow
    lacking the required typed correspondence is not accepted as support
    transport. This operation never manufactures an R arrow.

  ObservationProduction:
    retain exactly the actually committed observation artifacts and bounded
    Gate records whose declared schemas are in N; fix their producer, source,
    classification, payload/artifact role and immutable content, while the
    profile-exposed view remains •. Do not create a Base fact from production.

  DeliveryValidation:
    accept no DeliveryCommitment (DeliverySchema = ∅); an actual delivery
    record in a proposed history is incompatible and must reject the
    snapshot rather than be silently ignored.

  BuildVisibility(VisSeed,D_vis,H,K_rest;W_H):
    validate the full exact committed prefix, profile-typed observations and
    canonical path-support presentations. Validate D_vis source selectors,
    classes and BASE-DECLARATION-NONALIAS; reject invalid selected pairs.
    Include *all and only* BaseInterpret(s,delta) for exact eligible selected
    source/declaration pairs. Include committed observations and the exact
    typed carriage handoff; include no delivery. Local availability is the
    least Base/Delivery relation, here precisely the Base introductions.
```

**Lawfulness check, not merely static formation.** The functions satisfy
[Abstract Visibility Interpretation](abstract-visibility-interpretation.md) §§2.1, 4–12, 15 on their declared
admission language:

- `BASE-SOURCE-DETERMINED`, `BASE-CLASS-UNIQUE` and source preservation follow
  from the exact fixed tag/source/declaration predicate. Eligibility consults
  no availability, support-presentation or partially built snapshot.
- `BASE-EXIST`, `BASE-FUNCTIONAL`, `BASE-NO-INVENT` and `BASE-NO-OMIT` follow
  from the *one canonical record per exact eligible pair* rule; the fixed
  declaration-family nonalias check rejects duplicate explanations. The
  witness tuple is finite and transports under a typed source/declaration
  correspondence; renaming cannot change eligibility or record meaning.
- All exposed views are `•`, all admitted transformations are `id`, and
  every schema/ingress comes from the finite static signature. Thus the
  equivalence, information-order, compatibility, non-amplification and
  carrier-presentation bounds hold, without identifying an item with its
  payload, authority or availability.
- Handoff validation uses only genuinely committed anchors and preserves the
  complete protected core, never a guessed path. Path descriptions are exact;
  their canonical expansion satisfies Expansion Coherence. Transport is
  defined only along the supplied lawful representation correspondence,
  preserves the complete core, and respects identity/inverse/composition as
  required by [Committed Carriage Support](committed-carriage-support.md) §§6–11. No representation choice
  can change Base facts or the observable slice.
- A valid observation is produced only at its declared semantic commit.
  There is no delivery schema, Gate Deliver plan, or asserted committed
  delivery, so delivery typing, Gate factorization and unsupported-delivery-
  cycle laws are satisfied without manufacturing a Gate-side transform. The
  exact Base-set construction is default-deny; its least availability is
  just Base. No Gate verdict, crossing, plan, carrier possession or log creates
  another availability fact.
- The bounded Gate records expose at most declared opaque structural fields,
  never hidden evaluator witness contents or the obligation body. In
  particular `Gate YES` does not imply `Base` or a richer view; this satisfies
  [Gate Obligation Opacity](gate-obligation-opacity.md) and [Witness Boundary Minimality](witness-boundary-minimality.md) for the
  declared witness schema. All facts and presentations have finite witnesses.

**Scope.** This is a full lawful *restricted reference instance*, not a new
universal ETC profile constructor and not a proof that every static `P_•(N)`
can be completed. Its immutable contract admits only the above witness
vocabulary, exact selected sources, path support, and no typed delivery.
It does not settle general Gate delivery typing, give an alternate-profile snapshot bridge, or
construct compact Gate-delivery expansion. For the 64 instances below, choose
`D_vis = ∅`; the point profile still supplies its complete Base operations,
but those runs contain no declared Base introduction. This is allowed because
admission and successful semantic commitment do not require a locally
available visibility view.

## 3. Ordinary witness construction

Choose one locus `lambda` and a Complete Admission Frame `F_S` such that:

```text
for each of x_LE, x_LC, x_PO present in a_S: one distinct resource occurrence
  of the declared type, current and owned at lambda;
for each of q_m, q_pi present: one distinct Available capability token at lambda
  from declared initial provisioning (Authority Conservation), eligible for
  that slot's structural demand and, for q_m, envelope-dominating the declared
  output capability;
an empty incoming ledger K0;
a policy snapshot under which these slot demands are the declared comparison
  vocabulary and authority-free execution is permitted where Use_a is empty;
a typed fresh-name supply covering the occurrence, the Fresh outputs, the
  projection artifact, and the fresh output capability;
the visibility-profile binding (VProfileRef(P_•^wit(N_S)),
  VStatic(P_•^wit(N_S),w_•)), where the **complete** selected instance (including its S8 declaration) is the
  explicit §2a completion of the static point profile for N_S. N_S contains
  resource types, projection and bounded Gate record schema/class keys where
  used, and B_•; the selected D_vis is empty.
```

See [Authority Conservation](authority-conservation.md).

Admission of `Atom(a_S[beta_ref, ()])` at `lambda` follows [Canonical Lifting Fold](canonical-lifting-fold.md) section 3:

```text
steps 1-3  every input reference resolves to its provisioned occurrence;
step 4     the closed proposal is a valid instance of the well-formed schema;
step 5     every bound occurrence satisfies the committed branch of
           Ordinary Resource Locality section 2.1;
step 6     K0 is empty, so no bound occurrence is already claimed;
steps 7-8  the eligibility graph has the intended injective match
           q_m -> its token, q_pi -> its token, and
           Gamma^avail |=adm Req(a_S) holds (Generic Capability-Grounded Admission); bindings and tokens are pairwise distinct;
steps 9-10 Evid_a is empty;
step 11    Fresh outputs, the single Rel edge, the AuthMut provenance and
           envelope dominance, and the projection declaration validate;
           VDeclOK(P_•^wit(N_S),a_S) holds: V1 because the projection schema
           denotes {•} and its classification is compatible, V2 vacuously
           (no local delivery subdeclaration), V3 because ResView is total
           on the resource types of N_S;
steps 12-13 one occurrence contract tau_S and its ledger extension publish.
```

See [Ordinary Resource Locality](ordinary-resource-locality.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md).

The residual is `Empty`.

**Realization of the witness.** Realize under the reference realization frame
`RFrame_ref[P_•^wit(N_S)]` (Layer R Realization Contract §7). `RTypeOK` holds, so no
typing rejection occurs and every carried item is typed `•` and source-licensed
([Realization Soundness](realization-soundness.md) §1(T)). The construction is one occurrence footprint
([Action Occurrence Realization](action-occurrence-realization.md) §§2–7). Under the reference-node
discipline every footprint edge runs strictly upward in the local order

```text
0  capability-interface, evidence-use and source-reference roles
1  input-interface roles
2  the Action-plan role
3  output, failure-support, auxiliary-plan, mutation-plan and projection-plan roles
4  local-delivery-support roles
```

(every edge of §§3–7 of that note joins two ranks in increasing order), so
`F_dep` is acyclic (F-WF11). There is one commit group, so F-WF11a and F-WF11b
hold trivially. F-WF8a–8f and the remaining clauses hold by the occurrence
constructor, which emits exactly one keyed incidence per admitted source key.
This is a direct construction for these finitely many witness schemas, not an
appeal to a general existence theorem; an earlier finite computation also
built these 32 graphs and checked them at interface level. The realization-typing certificate naming `P_•^wit(N_S)` makes
the assembled problem pipeline-derived ([Realized Execution Problem](realized-execution-problem.md) §2.5).
The occurrence forms one Independent group `q_tau`; it is ready at `Sigma_0` because it has no
predecessor. `Sem_a` is defined on the exact capsule and returns Success, so
[Semantic Commit Step](semantic-commit-step.md) section 2 supplies a terminating Success transition.
By [Local Commit Determinacy](local-commit-determinacy.md), no ETC-valid executor obtains a different
semantic outcome for this ready group and fixed contract.

### 3.1 Independent F-WF ledger for the bounded witnesses

For these 32 ordinary and 32 Gate-flat schemas, the following finite
constructor check is separate from, and not used by, the general reference-frame
theorem Reference Realization Existence.
The Gate-flat case has `Xfer=∅`, no boundary capability/resource relocation,
no Gate delivery plan, and one body Atom. All nodes belong to **one**
executable group: Independent for ordinary, Atomic for Gate-flat. Every
semantic edge is either a listed ordinary Action incidence (§§3–7 of
[Action Occurrence Realization](action-occurrence-realization.md)), a Gate evaluation/boundary/record edge
(§§2–7.3 of [Boundary Transaction Realization](boundary-transaction-realization.md)), or a constructor edge.
There is no Sequence attachment, prospective supply edge or extra
CommitDependency in these one-Atom witnesses.

| Clause | Ordinary witness | Gate-flat witness |
|---|---|---|
| F-WF1–3 | Finite fresh typed nodes/edges; total endpoints and recognized classifiers | Same, plus finite boundary/evaluation/record roles |
| F-WF4–5 | Every element keyed to sole admitted `τ_S` and its Pattern position | Boundary elements keyed to admitted `b_S`/Gate position; contained elements keep `τ_S` |
| F-WF6 | All ordinary nodes at `λ` | Contained nodes at `λ+`; evaluation nodes respectively at `λ−`,`λ+`; boundary/record nodes have declared two-locus footprint |
| F-WF7–8 | Exactly one Independent group and the full ordinary occurrence footprint | Exactly one Atomic group, containing the complete ordinary footprint |
| F-WF8a | Vacuous: no local-delivery declarations | Same |
| F-WF8b | Exact separate capability assignment/use keys from the admitted slots and `UseAct`/`UseProj` partition | Same contained Action keys; Gate-side use families empty |
| F-WF8c | `Evid`, `Fail`, `Aux` empty, so no associated incidence or unmatched role | Same |
| F-WF8d | Distinct reference-node hosts for the selected mutation and projection | Same inside the Atomic group |
| F-WF8e | Unique direct CPP for each actual `(m,j,q)` and unique CMP for `m`; no refinement | Same contained contract |
| F-WF8f | Exactly one direct PSP from the declared `x_PO` input role to `proj_R(τ,π)` when PO present; otherwise none | Same contained contract |
| F-WF9 | No boundary plan | One complete `b_S` footprint; exactly one record incidence per *actually retained* plan member, no Gate delivery factor |
| F-WF10 | Each edge justified by admitted Action contract, exact source/key and orientation | Same plus exact Gate transaction plan and evaluation/record roles |
| F-WF11 | Strict local order: capability/source 0, inputs 1, Action 2, outputs/mutation/projection 3; edges increase | Gate evaluation sources precede `bnd`; `bnd` precedes record/receiving roles; contained ordinary incidence follows its local order; there is no edge from a contained role back to `bnd` |
| F-WF11a–b | One executable group, no quotient edge | One indivisible Atomic group, no external group to intervene; body, Gate, records within it |
| F-WF12–13 | All nodes/edges remain planned until Success; noncarrying dependency does not grant information | Gate verdict does not commit; the atomic successful crossing and records commit only on Success |
| F-WF14 | Resource ingress item uses exact `ResView(typename)` and exact slot; licensed optional items only | Same; bounded record items use exact `ItemView`/schema/class |
| F-WF15 | All Internal edges have singleton `λ` endpoints | Internal ordinary and side-local evaluation edges remain same-locus; boundary/record edges classified Boundary |
| F-WF16 | No crossing needed | Boundary node mediates the complete transaction, no `Xfer` bypass or unlicensed transfer |
| F-WF17–18 | Resource/version and authority plans fixed by admitted bindings, Fresh and mutation declaration | Same, with no boundary relocation |
| F-WF19 | PO source is exact admitted input, observation and local-delivery declarations as specified | Same; no Gate delivery/transfer source |
| F-WF20 | Structural/journal projections grant no authority or publication | Same for evaluation/crossing records |
| F-WF21–22 | No extra edge class, carrier, runtime log or inferred role | Same; no hidden Gate bridge or runtime-derived record |

The row F-WF11 is a proof *for these bounded incidence orientations*, not
an all-Pattern order argument. In particular, the general prospective-supply
orientation is proved separately, for the reference frame only, by Reference
Realization Existence, and nested Gates are outside the Gate-flat Core. Each witness has
no cross-group prerequisite; no use of `Planned Supply Order Redundancy` is
made. For the fixed admitted inputs, the emitted graph is valid and the
result-conditional `(P)` applies. These tables supplement, rather than replace,
the exact per-kind constructor definitions cited above.

## 4. Ordinary support calculation

On Success, [Semantic Commit Step](semantic-commit-step.md) section 2 commits exactly the admitted
successful envelope. With [ActionSpec Semantic Contract](actionspec-semantic-contract.md) sections 7 and 9,
[Lineage Contribution Exhaustion](lineage-contribution-exhaustion.md), and [Primary Effect Projection](primary-effect-projection.md) sections
5-10:

```text
LS  y_LS has Pred = empty; y_LC has Pred = {beta_in(x_LC)};
    hence LS != empty iff g_LS is present.

LE  x_LE is Retire with Succ = empty; x_LC and x_PO are Borrow;
    hence LE != empty iff g_LE is present.

LC  D_tau = { (beta_in(x_LC), tau, beta_out(y_LC)) } or empty;
    hence LC != empty iff g_LC is present.

DA  by Successful Primary Declaration Nonvoidness,
    |DAFiber_tau(m)| = |AuthOut^plan_tau(m)| = 1 when g_DA is present;
    reservation and discharge of q_m and q_pi are excluded from DA by
    Primary Effect Projection section 8; hence DA != empty iff g_DA is
    present.

PO  |POFiber_tau(pi)| = 1 when g_PO is present; a Borrow input without Rel
    successor contributes no lineage coordinate (Lineage Contribution Exhaustion section 5); hence PO != empty iff g_PO is present.

DC  empty for every ordinary Action Occurrence (Primary Effect Projection
    section 10).
```

See [Successful Primary Declaration Nonvoidness](successful-primary-declaration-nonvoidness.md) · [Primary Effect Projection](primary-effect-projection.md) · [Lineage Contribution Exhaustion](lineage-contribution-exhaustion.md).

Therefore `Supp_gen(tau_S) = S`. For `S = empty`, `Pi_primary(tau_empty)` is
the all-empty tuple: no clause of [ActionSpec Semantic Contract](actionspec-semantic-contract.md), [Action Occurrence](action-occurrence.md) section 12, or [Primary Effect Projection](primary-effect-projection.md) requires a successful
ordinary occurrence to publish a primary contribution. Success does not imply
nonempty generator support.

## 5. Boundary witness construction

Fix distinct loci `lambda-` and `lambda+` and one Gate schema `g*` with:

```text
lambda-(g*) != lambda+(g*)                 Gate Schema section 5;
Use-(g*) = Use+(g*) = empty, hence Req-(g*) = Req+(g*) = empty
                                           Gate Schema section 6;
Cond(g*) trivially satisfied;
one bounded declared query, answered YES by the frame's declared verdict
  function                                 Bounded Gate Verdict Interface;
Xfer(g*) = empty                           Boundary Transfer Contract;
no Deliver slot and an empty PortableRecordSchema;
no optional Gate-attestation production or portable StructuralRecordPlan member.
The selected bounded crossing-record member j* is formed by the Gate's successful
record-production declaration, with globally exact RecordPlanRef(b,j*) under
Boundary Transaction Envelope §10.0. The declaration fixes: one Observation
artifact with ArtifactViewDecl(j*) = payload_view(j*) = •, classification
c_j* with static label L (§5.1), producer_locus(j*) = λ⁺(g*)
(the receiving-side local record), initial_availability_policy(j*) = no Base,
DName(c_j*) = ⊥ (no disclosure-name ingress for this selected record);
assurance_class(j*) = a_•, the named bounded record assurance class
fixed in g* and N_S,
episode_scope(j*) = EpisodeId_F, and origin(j*) = the reserved crossing source
of the same successful transaction, resolved at the atomic commit. Its
ObservationId is the value of its admission-formed `GateRecordObsIdClaim_b(j*)`
(Boundary Transaction Envelope §§10.3–10.4), written `CrossingRecordObsId(g*,j*)`
here as witness-local notation (it owns no new constructor),
under the record success key; `schema_P` is the named bounded crossing-record
schema `S_cross^•` (with the singleton admissible artifact view {•}), and
`role_P` is the static `GateCrossingRecord` role of this member. These symbols
are fixed by the witness Gate schema and added to N_S; the corresponding
production template has no optional, content-dependent field selection. There is
no optional attestation artifact. The independent source check is given in §5.1.
The bounded crossing-record meaning is the exact structural record of
Bounded Boundary Record §3, retaining the source GateEvaluationRef,
crossing/manifest provenance and episode scope. The selected Gate record
view schemas expose only expressly declared opaque structural fields; the
point profile validates the explicitly declared artifact/payload view • and
selects no Base declaration for the record. This is a *particular Gate witness policy*, not an all-Gate
artifact-typing rule or a general Gate delivery result.
```

See [Gate Schema](gate-schema.md) · [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Boundary Transfer Contract](boundary-transfer-contract.md) · [Bounded Boundary Record](bounded-boundary-record.md).

Choose a Complete Admission Frame `F` whose committed projection at the receiving locus
`lambda+` contains exactly the resources and tokens required by `a_S` as in
section 3, with the **complete** point-profile binding of §§2a–3
over N_S as specified in §5.1, and apply the Atom at λ⁺. With those choices Canonical Lifting Fold §7 gives:

```text
7.1  both Gate profiles are empty; Xfer(g*) binds no source; one Gate
     Evaluation Occurrence is prepared;
7.2  the declared query returns YES;
7.3  F_g^txn = BuildTxnFrame(F,GateEvalContract(ε̂)) is built on the full
     frame F (Complete Admission Frame §10); its receiving resource-role
     overlay is empty because Xfer(g*) is empty, so it adds no carrier;
7.4  the body Atom(a_S) folds exactly as in section 3, with locality supplied
     by the committed branch of Ordinary Resource Locality section 2.1;
     the Gate probe holds no reservation the body could collide with;
7.5  there is no Deliver slot to close; the envelope has an empty manifest,
     empty ResourcePlacementPlan_b, empty CapabilityPlan_b, empty
     GateDeliveryPlanSet_b, LocalOccurrencePlanSet_b = {tau_S}, and the bounded
     structural records permitted by g*; G1 holds because Xfer(g*) and
     GateDeliveryPlanSet_b are empty and ItemView of P_•^wit(N_S) is total
     on those keys with compatible labels. Section 5.1 verifies G2_record and the remaining G2 clauses.
```

See [Complete Admission Frame](complete-admission-frame.md) · [Ordinary Resource Locality](ordinary-resource-locality.md).

`CapabilityPlan_b` is empty because every entry is grounded in a bound ownable
capability transfer carrier declared by `Xfer(g*)` ([Boundary Transaction Envelope](boundary-transaction-envelope.md) sections 4.1 and 7; [Canonical Lifting Fold](canonical-lifting-fold.md) section 7.5), and there
is none. Hence `DA^boundary_b = empty`.

Bind one [Atomic Boundary Semantic Contract](atomic-boundary-semantic-contract.md):

```text
BExecRef_b     empty;
BFail_b        empty;
BSuccRole_b    the contained occurrence's declared result roles plus the
               success roles of the crossing and the permitted records;
Check_b        empty;
EvalSkel_b     evaluate Sem_{a_S} on its exact capsule restriction, then assemble
               the complete success envelope;
FailResolve_b  vacuous: Fail_{a_S}, Check_b and BExecRef_b are empty, so every
               candidate failure family is empty;
BSem_b         total, deterministic, constant BoundarySuccess;
ABRep_b        Rep_{a_S} together with the identity system on the remaining
               finite roles;
ABRepClosure_b QuotientNativeBoundary.
```

The closure satisfies every clause of [Atomic Boundary Semantic Contract](atomic-boundary-semantic-contract.md)
section 14 and [Realized Execution Problem](realized-execution-problem.md) section 2.3: its semantic origins
are exactly `b` and `tau_S`; it reads only declared capsule fields; it uses the
fixed verdict without re-query; it is deterministic with Success as its only
inhabited outcome; the failure-source, finalization, and failure-class clauses
hold vacuously; Success publishes the complete envelope and no proper prefix;
it is quotient-native; it introduces no undeclared authority, dependency,
carrier, identity, or publication. Under the strict reading of
[Realized Execution Problem](realized-execution-problem.md) §2.3 every identity the group publishes has a
represented source: `χ` is the supplied value of `χ^plan`; the crossing record's
`ObservationId` is that of `GateRecordObsIdClaim_b(j*)`; the contained
occurrence's Fresh outputs, reserved output capabilities and, when `PO ∈ S`, its
projection artifact's `ObservationId` are the values of `β_out^plan`,
`AuthOut^plan_{τ_S}(m)` and `ProjObsIdPlan_{τ_S}(π)` ([Action Occurrence](action-occurrence.md)
§§5–6); revisions are structural. The gadget has no `CapabilityPlan_b` entry,
no Gate delivery and no local delivery, so neither open family of that section
arises. Realization under `RFrame_ref[P_•^wit(N_S)]`
succeeds as in section 3: the boundary roles take ranks below the contained
footprint (Gate-side capability interfaces, then the two evaluation roles, then
`bnd_R(b)`, then the record-plan roles), the contained footprint keeps its local
order above them, every boundary edge runs upward, and all nodes form the one
Atomic group, so F-WF9, F-WF11, F-WF11a, F-WF11b and F-WF16 hold; an
earlier finite computation also built these 32 graphs and checked them at
interface level. The one Atomic group is
ready at `Sigma_0`,
and [Semantic Commit Step](semantic-commit-step.md) section 3 supplies a terminating Success
transition.



**Bounded Gate witness frame choice.** Choose a Complete Admission Frame whose committed state at `λ⁺` contains exactly the resources and tokens required by `a_S` as in §3, and whose `FreshNameState` offers at least one eligible `BoundaryTxnPlanId` against the incoming staged ledger, with the selected complete profile binding and all other required declared snapshots. The Gate's `b` is prepared before query and the body uses the same two-locus `BuildTxnFrame`; this remains a bounded single-Gate witness, not a general multiple-Gate existence proof.
### 5.1 Uniform record and profile construction

Here is the source formation argument for every S, including the empty S. The local choices below specialize the declarations above. They introduce no global record constructor.

**Before admission.** Fix the two semantic loci, episode η, namespace, one positioned Gate, and one resolvable obligation. Use a constant satisfied condition and a bounded query with no witness payload or blueprint read. The chosen service deterministically returns YES with a fixed typed snapshot and verdict reference for this issue. Take the incoming and prior-issue histories empty. Choose disjoint, sort-correct eligible supplies with a designated candidate for every actual demand, including the evaluation e, transaction b, occurrence, crossing, record and any projection and output claims. Take no reserved incoming names. Use distinct Observation names even when both artifacts have view •. The resource and capability choices of §3 are receiving-local. Give each required token a separate matching demand, and permit exactly the needed local operations. No transfer, Gate evidence or side claim competes with them.

Use an empty presenting record schema and exactly one receiving member keyed k. Its side schema admits exactly the eight field classes listed below, all within Gate Schema §13. No evaluation-only, portable or attestation member is selected. The pre-query blueprint is the singleton static declaration indexed by k, with the side, role, views, label, classification rule, origin rule, episode mode and all remaining template fields fixed below. There is exactly one such declaration to copy and no slot to bind. Neither the condition nor the query inspects it. The blueprint contains no post-YES witness. Prepare e and b separately, once. After YES retain the exact accepted evaluation ε̂. Its snapshot and verdict are K provenance. No frame fact or reservation changes across the issue, so the prepared names remain reserved at entry. Use the prepared b, never a substitute. The isolated child ledger has that root and no competing resource or capability claims. Closing the unique declaration at (b,k) gives j* and its exact RecordPlanRef. The successful Atom adds no Gate schema member. Neither a second issue nor a retrospective choice of b is needed. This proves the preparation-to-member census for this instance.

**Separated sorts.** Choose one static record label L in N_S, distinct in sort from the view disclosure class c_•. In the source declaration set

```text
c_j* = (ClassLabel = L, DName = ⊥, recipients = {receiving},
        portability = NoPortableRecordSchema, other restrictions = ∅).
```

Resolve receiving once at the producing Gate to {λ⁺}. Store that set. The producer is the receiving side, the permitted-use mode is CurrentProducingEpisode, and the exact origin rule is this transaction's crossing only. These constraints are fixed independently of any future use. The finite schema checks that precise declaration, including its side resolution, with no additional recipient, portability or assurance test left implicit. No other classification is admitted for this member. Recipient eligibility confers no access. The label is constant under typed renaming. Resolution commutes with transport of the producing loci.

Choose S_cross^• with exactly the following eleven Observation coordinates, read as prospective declarations until publication:

```text
ObservationId                 supplied value ζ of GateRecordObsIdClaim_b(j*)
schema                        S_cross^•
role                          GateCrossingRecord (BoundaryRecord)
payload view                  •
artifact view                 •
classification                resolved c_j*
origin                        supplied χ^plan of this b, resolved on Success
producer locus                λ⁺
initial availability policy   NoBase
assurance class               fixed a_•
episode scope                 η from CurrentProducingEpisode
```

Thus the schema's payload, classification, origin, assurance and availability constraints (Observation Artifact §3) are explicit. The exact view is the payload view by reflexivity. The source is the selected non-attestation member, with its own unique prospective claim in the producing episode (Boundary Transaction Envelope §§10.3–10.4). Key this claim by (b,RecordPlanRef(b,j*),ObservationId), once. The template has eleven generic fields plus the separate member reference in the retained plan. No attestation alternative applies.

**Static and source checks.** Add the label, schema and key (GateRecord,S_cross^•,⊥) to the finite §2a vocabulary before choosing the frame. The third key component is the GateRecord key convention, independent of the classification's disclosure name. The singleton view has one family, one view class and disc(•)=c_•. Identity equivalence, order and step give S1–S4. The finite singleton schemas and point compatibility relation give S5, including Compatible(S_cross^•,L). Every declared ingress returns • and the metadata are total (S6–S7). The empty DiscOf has no image. The only reached class comes from the view. Its four typed empty sets and Unsupported residual together with empty ArtifactViewDiscCompat give S8. No concrete locus or slot occurs in that interpretation, so the separate profile selection check has no such entry to reject. This does not erase the producer's two declared loci or the resolved classification.

G1 now holds for the unique record, including its static label. The complete eleven coordinates above, the source declaration, legal scope and injective claim give G2_record by Canonical Lifting Fold §7.5.1. In particular Gate Schema §11.1 and Visibility Profile Selection Contract §2.2b permit ⊥ at production. Observation Artifact §6 leaves dc(c_j*) undefined. No equality with disc(•) is asserted. RecordDisclosureOK would fail on this record as a Deliver source. Its quantifier ranges over relevant delivery slots, of which there are none. There is no historical import. Hence the remaining slot conjunctions hold and G2 follows. No available artifact is required as an input to its own production.

Let ρ_S be the exact immutable reference to this entire §2a instance, including the stated schema constraints and history functions. Select ρ_S in F, use the same binding in the transaction frame and reference realization, and supply ρ_S with the same static witness and the checks just proved in the realization typing certificate and execution assembly. This is one choice propagated by identity. Empty D_vis selects no Base pair. The §2a history functions retain the record on Success with no delivery and no automatic availability. This argument constructs mathematical parameters, not a native validation receipt.

**Content and publication.** Even Atom(a_empty) has an occurrence. Thus WS-1 of Commit Contract Event Schema §3.3 fails. Neither its restricted role enumeration nor its empty local order nor the first-scope GR-CORE theorem applies. Instead choose the following exact value template for this particular member directly under Bounded Boundary Record §§3–3.2 and 3.4:

```text
(χ^plan, ε̂, GateKey(g*), ObligationId(g*), SnapshotId_ε, VerdictRef_ε,
 ManifestOf(χ^plan), StructuralRecordRoleKey(b,j*)).
```

The positions are crossing identity, exact accepted evaluation reference, positioned Gate key, obligation, snapshot, verdict, transfer-manifest designation and role-only grounding. Carry the tuple by value in the corresponding BSuccRole_b template. All entries are projections of fixed declarations, accepted evaluation data or supplied plan values. On Atomic Success the first field equals the published crossing identity χ because GX-USE in Commit Contract Event Schema §3.2 gives χ = χ^plan for every Atomic Boundary Transaction group. The seventh field designates the exact copied empty Manifest_χ by Bounded Boundary Record §3.4. Both facts apply outside W1Scope. These retained typed sources meet Boundary Transaction Envelope §10.3 without using any alternative source excluded by Atomic Boundary Semantic Contract §5.1. Grounding is a role, never the event address. The representation on these fields transports exact typed references componentwise, so closing the contract preserves the tuple. No precommit state contains or reads the result it will publish.

Use the general event schema with the full contained-Atom family. GX consumes the crossing supply once. The unique event (q_b,StructuralRecordRoleKey(b,j*)) consumes ζ once and publishes the specified record on that same Success. Its origin refers to GX's value. Record-core citations consume no second name and create no reverse dependency. Retain all ordinary body dependencies and the boundary-to-record incidence. For this instance choose the permitted fixed local order with GX before REC, preserving the contained contract's internal order. This respects the boundary-to-record orientation in this theorem’s §3.1 (Boundary Transaction Realization §7.3). All consumed current carriers and tokens are initial, and the fresh outputs feed no later operation. Hence no reverse production dependency arises. This is a choice under Semantic Execution Trace §5, not an application of §5.1 or an inference of event order from a citation. There is no support or delivery slot and no reference from the body to this new record. On noncommit neither successful publication occurs. Thus the complete Success bundle interprets the citations and realizes the exact record without any same-step lookup.

Changing S changes only the contained gadget and its declared vocabulary, supplies and incidence. In particular a projection adds its own claim and publication, never a second structural member. The argument is uniform over the 32 choices.

## 6. Boundary support calculation

Apply the preceding construction to the successful commit just obtained.

By [Primary Effect Projection](primary-effect-projection.md) sections 11 and 12:

```text
Pi_primary(BTxnCommit(b_S, chi_S))
  = Pi_primary(chi_S)
    disjoint-union Pi_primary(tau_S)
    disjoint-union (empty, empty, empty, DA^boundary_b, empty, empty).
```

`Pi_primary(chi_S)` contributes exactly `{Disc(chi_S)}` in `DC`.
`DA^boundary_b` is empty. The contained occurrence `tau_S` commits the same
declaration-lifecycle envelope as an Independent success ([Semantic Commit Step](semantic-commit-step.md) section 3; [Successful Primary Declaration Nonvoidness](successful-primary-declaration-nonvoidness.md) covers
contained occurrences), so section 4 gives `Supp_gen(tau_S) = S`. Hence:

```text
Supp_gen(BTxnCommit(b_S, chi_S)) = S union {DC}.
```

## 7. Nondegeneracy and irredundancy

For `G` in `C_ord`, `tau_{G}` from section 3 is a valid completed object with
support exactly `{G}`. By [Pure-Role Generator Adequacy](pure-role-generator-adequacy.md) it is a Create,
Consume, Transform, Delegate, or Observe instance respectively.

For `DC`, every successful witness of section 5 commits one Successful Gate
Crossing `chi`. By [Gate Adequacy](gate-adequacy.md), `Pi_primary(chi)` is
`(empty, empty, empty, empty, empty, {Disc(chi)})`, a pure Gate instance.

Taking S empty gives the required pure crossing in the same model as the five ordinary singletons. Hence ND holds and Six-Coordinate Irredundancy §1 yields IRR under its stated trace comparison.

## 8. Precise strength

Sections 3–6 give 32 supports without DC and 32 with DC. These disjoint families exhaust the cube.

It remains relative to the declared primary signature, the explicitly
constructed complete restricted point visibility interpretation of §2a, and
coordinate-preserving trace equivalence. It establishes no general realization existence,
no general Gate delivery typing, and no all-profile realization existence.

It does not prove:

```text
that every restricted profile or deployment is coordinate-nondegenerate;
that every frame, policy, Gate schema or visibility profile realizes every support;
  in particular a profile without a view for a gadget's resource type admits
  no witness using that gadget;
ontology closure from roots;
algebraic-basis uniqueness or uniqueness against mixed primitives;
minimal instruction count;
executable decomposition of an arbitrary mixed occurrence;
F3 independent executable factorization;
F4 Pattern expansion;
that support determines any finer semantic field.
```

**Identity-source dependency (status in §1).** Under the strict
reading of Realized Execution Problem §2.3 the 32 Gate-flat witnesses depend on
`GateRecordObsIdClaim_b(j*)`, and the 16 with `PO ∈ S` also on
`ProjObsIdPlan_{τ_S}(π)`. The 32 ordinary witnesses are not under the
Atomic-closure clause. Neither open family recorded there (output `CapId`s of
`CapabilityPlan_b` derivation and attenuation entries; identities of contained
local deliveries) occurs in any witness, so their open status does not affect this
theorem.

---

**Declared prerequisites**

[Abstract Visibility Interpretation](abstract-visibility-interpretation.md) · [Action Occurrence](action-occurrence.md) · [Action Occurrence Realization](action-occurrence-realization.md) · [ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Atomic Boundary Semantic Contract](atomic-boundary-semantic-contract.md) · [Authority Conservation](authority-conservation.md) · [Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Boundary Transfer Contract](boundary-transfer-contract.md) · [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Classified Projection Observation](classified-projection-observation.md) · [Closed ETC Primary Effect Signature](closed-etc-primary-effect-signature.md) · [Committed Carriage Support](committed-carriage-support.md) · [Complete Admission Frame](complete-admission-frame.md) · [Gate Adequacy](gate-adequacy.md) · [Gate Schema](gate-schema.md) · [Generator Coordinate and Generator Instance](generator-coordinate-and-generator-instance.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Lineage Contribution Exhaustion](lineage-contribution-exhaustion.md) · [Linear Requirement Profile](linear-requirement-profile.md) · [Local Commit Determinacy](local-commit-determinacy.md) · [Ordinary Resource Locality](ordinary-resource-locality.md) · [Primary Effect Projection](primary-effect-projection.md) · [Pure-Role Generator Adequacy](pure-role-generator-adequacy.md) · [Realization Soundness](realization-soundness.md) · [Realized Execution Problem](realized-execution-problem.md) · [Semantic Commit Step](semantic-commit-step.md) · [Six-Coordinate Irredundancy](six-coordinate-irredundancy.md) · [Successful Primary Declaration Nonvoidness](successful-primary-declaration-nonvoidness.md) · [Visibility Profile Selection Contract](visibility-profile-selection-contract.md) · [Visibility Snapshot](visibility-snapshot.md)

**Used as a prerequisite by**

[Generator Theory Boundary](generator-theory-boundary.md) · [Root Commitments Do Not Entail Ontology Closure](root-commitments-do-not-entail-ontology-closure.md) · [Routing Reification](routing-reification.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
