[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)


# Canonical Lifting Fold

## 1. Signature

The canonical lifting fold is:

```text
fold_lift(P; F, K0) = (K, R, K1)
```

where `P` is first reduced to the desugared core grammar.

The fold is defined recursively by constructor.

**Recursive calls and prior issues.** Read each displayed recursive call at its reached position in the actual traversal. At each new Gate preparation, exclude every evaluation name already issued in the episode. Episode entry excludes names issued in earlier calls of that episode. Within this call, carry the exclusions from all earlier issues, including those in discarded probes, through each continuation. In particular, a Sequence child inherits the exclusions from issues in earlier children even when their probes restored the saved ledger. Restoration never makes an issued evaluation name available again in the episode.

The displayed signature suppresses this proof history. It adds no ledger field or result component. These requirements do not establish that the canonical fold implements lawful multi-Gate designation or determine a Parallel search schedule.

A root call `fold_lift(P; F, K0)` fixes the **call baseline** `B := K0`. Every
recursive invocation made by §§3–8 for that call inherits the same `B`. It is
consulted only by `FutureOutputRef` resolution ([Pattern Carrier Reference](pattern-carrier-reference.md)
§5.1), which accepts a producer contract only from
`ActionContracts(K) \ ActionContracts(B)`.



The recursive fold admits two **domain-indexed input classes**: `OrdIn(F,K)` for a full well-formed Core Pattern; `TxnIn_g(F_g^txn,K)` for the static Gate-flat body grammar `Body_WF(g)` of a well-formed directed Gate. Both implement `FrameIn` of Complete Admission Frame §10. A transaction input is legal only for the complete guarded-body recursion of its owning accepted Gate, never as an ordinary new episode root. All constructor clauses operate on their lawful class; a nested Gate under `TxnIn_g` is not in the domain. The inherited original call baseline `B := K0_root` remains fixed through both classes and is consulted only by the existing `FutureOutputRef` resolver. Under Pattern Carrier Reference §6 it is unread **anywhere in a Gate-containing Pattern value**, not merely in its guarded body.
## 1.1 Companion query instrumentation

The ordinary result remains exactly `(K,R,K1)`. Logical Gate query interaction
is recorded by the separate [Query-Instrumented Layer K Judgment](query-instrumented-layer-k-judgment.md).

Erasing the record gives this same derivation’s ordinary judgment. Comparing ordinary results across derivations separately requires the applicable uniqueness premises. Query
instrumentation does not alter branch selection, reservations, fresh-name
allocation, exact residuals, or the Layer R input.

For Parallel, the ordinary result remains the canonical least feasible complete
family. Exact discarded-probe query history is indexed by one valid
[Parallel Query Evaluation Schedule](parallel-query-evaluation-schedule.md) and is not part of this retained result.

## 2. Empty

```text
fold_lift(Empty; F, K0)
  =
(KEmpty, Empty, K0)
```

## 3. Atom

For:

```text
P = Atom(c)
```

at structural position `p`:

1. project the complete frame to the Atom's declared locus;
2. resolve every typed input reference through the committed output index or the
   permitted transaction-local frame, and every `FutureOutputRef` through
   [Pattern Carrier Reference](pattern-carrier-reference.md) §5.1;
3. if any reference is unresolved, return the whole Atom as residual without an
   authority query or staged side effect;
4. validate the resulting closed ActionSpec proposal;
5. validate every bound current resource occurrence and ownership fact. For a prospectively closed proposal, omit prospective slots from the committed-resource inputs. For each such slot require all of the following:

```text
the prospective locality branch of Ordinary Resource Locality §2.3;
the slot conditions of ActionSpec Semantic Contract §5.1;
no PlannedResourceClaims or ResourceClaims entry on its planned occurrence;
an explicit permission of the fixed local policy for that authority-free
  prospective Borrow.
```

   Keep every other slot, requirement, evidence predicate and policy test unchanged. At step 13 retain each prospective binding with its tag and add its planned claim to the ledger. Publication does not make the planned occurrence live.
6. reject any resource occurrence already claimed in `K0`, and any planned
   occurrence already keyed in `PlannedResourceClaims(K0)` or `ResourceClaims(K0)`;
7. construct the aggregate capability eligibility graph from the fixed local
   `Available` context; any assignment selecting a token already covered by an
   incompatible `K0` authority reservation or ownable capability transfer claim
   is staged-linearly infeasible and cannot be retained;
8. compute the canonical complete injective match;
9. for every evidence-use slot, enumerate only artifacts having explicit
   `EvidenceSupport_F(e,p,lambda,u)` in the local frame projection;
10. evaluate the slot's declared non-authority predicate over those supported
    artifacts and canonically select the recorded evidence use;
11. validate planned fresh outputs, derivation shape, authority provenance,
    projection declarations, any profile-supplied local delivery
    subdeclarations, and the static realizability typing `VDeclOK(P_K,a,w_K)`
    of [ActionSpec Semantic Contract](actionspec-semantic-contract.md) §13 under the frame's selected profile
    (§3.1);
12. allocate the fresh ActionOccurrenceId and planned typed names;
13. publish one complete occurrence contract and ledger extension.

On success:

```text
fold_lift(Atom(c); F, K0)
  =
(KAtom(p,OccContract(τ)), Empty, K0 ⊕ ΔK_τ)
```

On failure:

```text
fold_lift(Atom(c); F, K0)
  =
(KEmpty, Atom(c), K0)
```

No partial Atom ledger extension survives failure.

**Step-6 refinement for accepted Gate probes.**
`RootSeed_g` marks each exact prepared Relocate source occurrence as excluded
from independent resource claims during the guarded-body probe, including
presenting-side local comparisons. Its single exception is a first **ordinary**
`ResourceClaims(ρ_s)` entry, induced by a retained receiving-side Action
contract at `(τ,x)`, whose canonical admitted input binding is precisely
`TransactionInputRef(g,s)`, whose `ρ_s` and slot match the seed, and whose
`destination_role` permits Borrow or Advance. Tag that ordinary claim with
exact transaction-root attribution `(b,s,τ,x)`; the tag is not a new claim
family or a separate ledger field. If `ResourceClaims(K0)` already contains
`ρ_s`, including an earlier attributed claim, the new candidate is infeasible.
Every Direct, historical, other-slot or unauthorised binding to `ρ_s` is
infeasible even if the identity matches. The normal retained claim remains
visible to Sequence and Parallel disjointness, and discarded Choice probes
leave no claim. These checks run before Choice selection. All other step-6
planned resource and capability exclusions remain unchanged.



**Source reader/route-transport discipline.** Each Atom projects the lawful `FrameIn` at its declared locus and resolves its declared reference before source-locality checks. For a receiving transaction resource, only an authorized resolved `TransactionInputRef(g,s)` can take the scoped locality branch; a direct reference naming the same resource does not gain that permission. RootSeed attribution is checked at the resource claim step, not used to create an ambient source. `Γ` reads committed capability state, not the resource overlay; staged capability-use restrictions reside in the child ledger. Added Gate-local evidence support is empty. Every policy operation reads only the declared resolved arguments, and `VDeclOK` / typed local delivery and fresh Action identities preserve the §3 discipline.

**Atom-reader transport lemma (source-local; comparison boundary).** For corresponding lawful `OrdIn` inputs or corresponding Gate-flat `TxnIn_g` inputs and the same Atom structural origin, the resolved declared reads, route classifications, staged claim checks, match graph and declared semantic orders transport under the established-name map whenever the corresponding source-owned reader and predicate hypotheses hold. Evidence, profile, policy, structural constraints and dependent reference checks retain their own transport conditions. Reading only declared arguments does not imply covariance of every predicate on those arguments.

**Allocation part of the comparison.** For every corresponding reached semantic proposal, compare existence of a complete legal assignment of its distinct typed introducing origins on the two actual inputs. Include every applicable allocator, claim, exclusion and assignment-dependent predicate, or establish the latter's transport separately. Correspondence of the ambient typed supply or equal remaining capacities alone is not this test. For a successful pair, compare the actual selected lawful assignments, extending the established map by exact introducing origin, with all dependent incidences preserved. For refusal compare the reached checks and the actual unchanged retained ledger; preserve any additional state relevant to the claimed comparison under its own source rules. A failed check may mask a later shortage. This lemma neither selects a new stop class nor authorizes new allocation policies.

When a theorem continues beyond this result, its comparison hypotheses must also hold at the actual reached successor inputs. In a procedure comparison distinguish source-legal assignments from those permitted by the compared procedure, and establish the required enabledness and actual choice correspondence independently of the desired fold equivalence. This can be shown by an invariant or by a finite family of independently witnessed reached comparisons. At Parallel the strict-child comparisons are in the allocated views and the joint family test is separate. At a Gate retain its own preparation, issuance and post-body formation conditions. No new `FrameIn` field, allocation procedure, or semantic rejection test is introduced here. Atomic Admission Determinacy needs only the identical-input local result; heterogeneous fold transport and cross-procedure continuation agreement use the additional comparison premises.
## 3.1 Static realizability typing

Let `P_K` be the profile of the frame's `VisibilityProfileBinding`
([Complete Admission Frame](complete-admission-frame.md) §1.1). Admission applies two source-owned static
checks under `P_K`:

```text
Atom   VDeclOK(P_K, a, w_K)   ActionSpec Semantic Contract §13, at step 11
Gate   G1(b, P_K) and full G2(b, P_K;F) §7.5/§7.5.1, before envelope retention
```

For an admitted structure `K` with ledger `KLedger` and a profile `P`, define:

```text
RTypeOK(K, KLedger, P)
  :=  for every KAtom(p, OccContract(τ)) in K, including the contained
        Atoms of every Gate body, with schema a and locus λ:  VDeclOK(P, a, w)
      and for every KGate(p, GateEvalContract(ε̂), BTxnPlan(b), Kbody) in K:
        G1(b, P) and G2_retained(b, P).
```

`RTypeOK` is graph-free. Its `G2_retained` Gate clauses check the retained
`DeliveryTyping_b(s) = (SourceTypingRef_b(s),v_s,w_s)`, exact static slot
specification, `G1` item typing, `G2_record` formation, and that the authorized
finite transform maps `v_s` to `w_s` in the declared destination schema.
Frame-dependent committed metadata, import policy and exact source-binding
validity were checked by the actual admission derivation; Layer R retains
`ExactAdmissionFrameRef(AFrame)` and the R-to-E typing certificate rechecks
admission on that same exact frame. Re-admission binds the stored values read by `RTypeOK` under Typed Admission Equivalence §§3–6. The admitted views and attached static specification agree literally. The source typing reference is fixed for a pre-existing committed source and transported by the result isomorphism for a post-closure BoundaryRecord. Each record plan is compared at its corresponding key, with literal non-identity observation coordinates and transported identity-allocation rule and origin.
`RTypeOK` alone on an arbitrary K does not
prove the frame-dependent binding checks. It otherwise reads retained admitted
contracts and `VisSig(P)` ([Visibility Profile Selection Contract](visibility-profile-selection-contract.md) §2). It runs no `BuildVisibility`, inspects no future FlowGraph, evaluates no
execution outcome and selects no profile. The ledger argument keeps the
realizer's signature; the two checks read only the contracts and plans that
`K` retains. A failed check fails that Atom or Gate probe by the ordinary
failure rule of this fold. It cannot be repaired by Layer R selecting another
profile.

Because a failed check is an ordinary Atom or Gate failure, it takes part in
Ordered Choice branch selection and in Parallel family feasibility exactly as an
authority, evidence or binding failure does: a branch whose Atom fails `RTypeOK`
is not selected, and a later branch may be. The profile check uses the fixed profile binding and introduces no independent choice. Under a different profile the
same Pattern may select a different branch; that is a different admission frame
(Complete Admission Frame §1.1).

**Lemma ADM-RTYPE.** If `fold_lift(P; F, K0) = (K, R, K1)` and
`F.VisibilityProfileBinding = (VProfileRef(P_K), VStatic(P_K,w_K))`, then
`RTypeOK(K, K1, P_K)`.

*Proof.* Every `KAtom` in `K` was retained by §3 after step 11 succeeded, and
every `KGate` by §7.5 after both `G1` and full `G2` succeeded, hence `G2_retained`. Sequence, Parallel and Ordered
Choice retain only admitted children, and a Gate body is folded under the
transaction-local frame, which carries the same binding
([Complete Admission Frame](complete-admission-frame.md) §10). Both checks read only the retained contract
or plan and `P_K`, so retention preserves them. □

`RTypeOK` covers every carriage item that canonical realization must emit
(Canonical Realization §1, emission rule). It is strictly stronger than
typability of those items: V1 also types the commit-time fields of projection
artifacts, which Layer R does not carry. Under §7.5.1, full `G2` forms exact Gate delivery source and
receiving views and checks their transform; non-amplification follows from
SEQ-NA. This is a K-time formation/check contract, not an existence proof
of a conforming concrete schema and profile witness.

## 4. Sequence

For:

```text
Sequence(P1,...,Pn)
```

initialize:

```text
Kcur = K0
AdmittedChildren = []
```

For `i = 1,...,n`, compute:

```text
fold_lift(Pi; F, Kcur) = (Ki,Ri,Knext)
```

If `Ri = Empty`, append `Ki`, set `Kcur = Knext`, and continue.

At the first `Ri ≠ Empty`, stop without inspecting later children and return:

```text
K = KSequence(AdmittedChildren, Ki)
R = Sequence(Ri, Pi+1, ..., Pn)
K1 = Knext
```

where an empty `Ki` may be omitted from presentation without changing source
coverage.

If every child fully admits:

```text
K = KSequence(K1,...,Kn)
R = Empty
K1 = final ledger
```

The staged ledger threads reservations and contracts, not committed primary
outputs.

## 5. Parallel

For:

```text
Parallel(P1,...,Pn)
```

create isolated branch probes from the same pre-Parallel snapshot `(F,K0)`.

The canonical solver first ranges over globally compatible allocations of the
available capability tokens and fixed resource-use claims to branch-local views.
Each branch then uses its canonical local match inside its allocated view. Branches
do not greedily choose from the full context independently.

The solver searches the finite family of complete branch-admission plans and
associated actual-use footprints.

A family is feasible only if:

```text
every branch residual is Empty
the union of capability authority reservations and ownable capability transfer
  claims is pairwise compatible, with no live token claimed twice across forms
resource-use claims are pairwise disjoint (including every transaction-root-
  attributed ordinary ResourceClaims entry; root attribution gives no exception)
planned resource claims are pairwise disjoint
fresh-name namespaces are pairwise compatible
Gate transaction plans do not conflict
all ownership and provenance obligations can coexist
```

If at least one feasible family exists, select the canonical least family under
`CanonicalOrders`, merge its ledgers, and return:

```text
(KParallel(K1,...,Kn), Empty, Kmerged)
```

If no feasible family exists:

```text
(KEmpty, Parallel(P1,...,Pn), K0)
```

All branch probes are discarded.

No partial Parallel result is published under [Pattern Grammar](pattern-grammar.md)'s current core admission profile.



For restricted Gate-free compatibility (XCOMP_GF), fix a complete Gate-free branch family whose fresh claims are freely re-spellable. Assess fresh-name compatibility on the structural origins of its surviving claims. Count one origin for a claim and all references to that claim. Distinguish separate introducing occurrences, including occurrences in different branch positions, even when their probe-local spellings agree.

A witness assigns every such origin one eligible name of its declared sort. Origins requiring distinct fresh identities receive distinct names. The assignment respects the incoming frame and ledger, fixes prior identities, and preserves every equality, key and incidence required by the branch plans. The same assignment interprets all dependent references throughout the family. The family satisfies the fresh-name predicate exactly when such a witness exists. Apply all other feasibility predicates independently. Capability and resource allocation to branch views continues to use the existing §5 rule.

For the selected family, realize its surviving claims with one coherent witness across the admitted term and merged ledger. Compare the full retained result under the applicable typed fresh-name equivalence. Selection by CanonicalOrders ranges over semantic families. After semantic selection, concrete allocation follows FreshNameState. A literal representative is determined only to the extent specified by its declared allocation rule.
**Scope of the restricted re-spelling witness.** The preceding XCOMP_GF witness realizes a lawfully formed semantic branch family. In particular its actual realization must preserve the source-owned selection and continuation checks of each constituent branch in its allocated view, not merely the final claim incidences. A consistent assignment that changes an earlier retained choice so that the claimed later branch is not lawfully selected is not a witness for that family. Use the existing source rules to establish that re-realization is permitted; this clause neither changes branch selection nor licenses retrospective rebinding of a formed contract. Compare selected, coherently realized results, not maps of discarded probe-local spellings.

## 6. Ordered Choice

For:

```text
OrderedChoice(P1,...,Pn)
```

Probe branches in declared order against the saved `(F,K0)` until the first full admission or exhaustion. Restore `K0` after each nonempty residual. Keep the inherited call baseline and exclude every evaluation name already issued in this episode. The displayed child call denotes the reached probe with those exclusions.

For the least index `i` with:

```text
fold_lift(Pi; F,K0) = (Ki,Empty,KiLedger)
```

return:

```text
(KChoice(position,selected=i,Ki), Empty, KiLedger)
```

Earlier probes contribute no retained contracts or staged claims, including planned resource claims. Their issues remain actual. Later arms are unvisited.

If no branch fully admits:

```text
(KEmpty, OrderedChoice(P1,...,Pn), K0)
```

## 7. Gate

For:

```text
Gate(g,Pbody)
```

at Gate position `p`:

### 7.1 Pre-query admission

Against isolated Gate probe ledger `Kg`:

```text
match Req⁻(g) at λ⁻
match Req⁺(g) at λ⁺
validate Cond(g)
validate `Xfer(g)` transfer-source bindings against `Kg` and the two selected
Gate authority footprints, requiring exact ownable `Relocate` / `Derive` sources
pre-query while permitting a `Deliver` slot to retain only its structurally exact
planned transaction source role where the dynamic source does not yet exist
for each current live-resource Relocate slot s with exact source ρ_s,
  validate committed presenting-side ResourceLocal(ρ_s, λ⁻(g)) and
  ρ_s ∉ dom(ResourceClaims(Kg))
validate the induced ownable capability transfer claims
validate that every proposed capability output-entry kind/position is formed
  by a typed static CapOutputEntrySpec_g(s,k) in Xfer(g)'s binding_constraints,
  with at most one output-producing specification per Derive slot and every
  index of image(m_e) designating that slot's own bound carrier (Boundary
  Transfer Contract §11 source containment); the recorded source-index role
  and output record shape must not be authored from a verdict or from a later
  private result
prepare one Gate Evaluation Occurrence ε under Gate Evaluation Occurrence
§§2,5: form ε̂=(η,e), including the evaluation's own e and its unique planned
BoundaryTxnPlanId b as the singleton prepared fresh-name family {b}; check
both typed supplies, collision-freedom and the other declared preparation
conditions before publication of GateEvalContract(ε̂)
```

If preparation fails, do not query and return the unchanged whole Gate residual.

**Declared decision read set.** The pre-query decisions consult only their individually declared typed inputs, including ownable `Relocate`/`Derive` provenance and authorized `Cond(g)` and `QuerySpec(g)` reads. Static metadata carried into `GateEvalContract` without being consulted by a decision is not automatically an input to that decision. Source-specific `Deliver` compatibility, closure, G1 and G2 remain post-YES.



**Pre-query timing and boundary.** The exact presenting-side source-locality and incoming-claim checks, and feasible preparation of both `e` and `b` for this individual Gate, precede query issuance. When they fail, return the unchanged whole Gate residual without query, preserving the applicable source-specific stop class (`PreQueryStructuralRefusal`/`NotPrepared` for structural and name-formation refusal, not for authority refusal). A sibling Parallel probe may still issue independently from the same incoming ledger; later joint family conflict is not retroactive `NotPrepared`. The issued name `e` must additionally respect the episode-history exclusion, whether or not its Gate probe eventually survives.
### 7.2 Bounded query

Issue exactly the declared query for `ε`.

A completed current Core fold requires a bounded verdict. A pre-verdict abort yields no completed step or default residual. In the canonical fold, §7.1 fixes the matches, evidence, transfer bindings, exclusive claims, conservation checks and prepared names. Issue changes the proof history by recording e. It leaves the frame, ledger and these reservations unchanged. Test the same reserved names under their pre-query rules, without asking whether e is available for another issue. Hence on YES the unchanged checks of Gate Evaluation Occurrence §11 hold and provisional acceptance follows. Only then enter the body.

`NO` or `UNKNOWN` discards the probe and returns the unchanged whole Gate
residual.

### 7.3 Provisional Accepted evaluation and two-locus transaction frame

On `YES`, validate that `ε` may enter **provisional** `Accepted` under
[Gate Evaluation Occurrence](gate-evaluation-occurrence.md) §§10–11 and construct the exact
two-locus Gate transaction frame. Full Gate retention still awaits
successful body admission, source closure, G1/G2 and envelope validation;
a subsequent failure takes the post-acceptance `Aborted` route of Gate Evaluation Occurrence §12.
Construct `F_g^txn = BuildTxnFrame(F,GateEvalContract(ε̂))` from the fixed frame and the accepted **prepared** Gate contract (Complete Admission Frame §10): unchanged committed presenting projection, exact scoped receiving resource-role overlay and `Scope_g=(ε̂,b)`. The current Core adds no body-scoped evidence-support family, no committed owner or authority and no second fresh-name supply. It is independent of successful body completion and Deliver closure.



Upon YES and satisfaction of Gate Evaluation Occurrence §11, invoke the unique `BuildTxnFrame(F,GateEvalContract(ε̂))` of Complete Admission Frame §10. It forwards the complete frame, presents only the exact prepared live-resource Relocate roles at `λ⁺`, preserves the committed view at `λ⁻`, and installs `Scope_g=(ε̂,b)`; it creates no new committed owner, authority, resource, evidence-support constructor, or fresh supply. The constructor depends on the prepared accepted evaluation, never on body completion or later Deliver closure.
### 7.4 Guarded body

Fold the complete guarded body in an isolated child ledger under `F_g^txn`,
seeded with the accepted Gate probe's retained authority reservations, ownable
capability transfer claims, fresh claims, evidence bindings, and structural
bindings. The guarded body therefore cannot independently reuse a capability
already claimed by the enclosing Gate transaction.

If the body residual is nonempty, abort and discard the entire Gate probe.

No Gate crossing, body contract, reservation, or fresh name is retained.

**Resource-root seed.** Alongside the existing seed families, install the
prepared Gate's finite `RootSeed_g` into the guarded body's provisional
resource-claim comparison view. It blocks independent claims by *either*
presenting-side or receiving-side contained occurrences; the single route-keyed
first use of §3 is the only exception. This is a provisional exclusion derived
from the accepted Gate evaluation's exact transfer bindings, not a retained
`BoundaryTxnPlan`, a changed `AFrame`, or a committed owner/availability fact.
Discarded Choice branches release their tentative **ordinary resource claims**
with root attribution. The Gate probe publishes no root if its body fails or
its transaction plan cannot close. The provisional seed itself is not an
orphan retained `ResourceClaims` entry; all child-ledger projections are
induced by their admitted contracts.



The isolated child ledger contains **the accepted GateEvalContract(ε̂) as its exact origin root**, including its prepared name claim on `b`. The `RootSeed_g` view is derived from `BuildTxnFrame` and is not an orphan `ResourceClaims` entry. The child ledger evolves under Sequence while the transaction frame remains fixed. Both presenting and receiving contained Atoms use the same typed frame with their own locus projection. The root-call baseline `B` remains inherited and unchanged.
### 7.5 Boundary transaction plan

If the body fully admits, first close the Gate's entire static `Deliver` slot
subfamily. Every `PlannedBoundarySourceRole(s)` retained by the prepared
evaluation must resolve uniquely against the now-complete guarded-body contracts
and bounded structural-record plans. Construct exactly one
`GateDeliveryPlan_b(s)` for each `Deliver` slot, keyed structurally by
`(b,TransferSlotId(s))`. If any source is absent, ambiguous, of the wrong source form or type,
or fails its exact slot `provenance_policy` identity obligation, abort and discard the
entire Gate probe. Source-classification and disclosure compatibility are owned
by G2 (§7.5.1) and are not duplicated in closure.

After exact Deliver-source closure and formation of the record-member
references, form the finite **proposed** bound `ManifestPlan_b` from the
prepared manifest shape and those exact closed sources, under [Boundary Transaction Envelope](boundary-transaction-envelope.md) §4.3. This is K-side contract construction, not a
committed manifest or a pre-query Deliver permission check. If the required
slot/member/source agreement fails, abort the isolated Gate probe with
`BoundaryEnvelopeValidationFailure`. The proposed manifest is retained
only when all subsequent G1/G2 and envelope checks succeed.

Next, apply the Gate item check under the frame's selected profile `P_K`:

```text
G1(b, P_K)  :=
  for every transfer slot s ∈ Xfer(g) whose presenting or receiving interface
  carries an item (Boundary Transaction Realization §§3-4):
      ItemView_{P_K}(BoundaryTransfer, carriertype(s), class(s)) is defined;
  for every retained member j ∈ StructuralRecordPlan_b:
      ItemView_{P_K}(GateRecord, recordschema(j), ⊥) is defined,
      recordschema(j) names a schema of ObservationSchema_{P_K}, and a
      Compatible_{P_K}(recordschema(j), ClassLabel(c_j)) holds, where
      c_j is the complete fixed classification of GateRecordObsPlan_b(j);
      the *complete* c_j remains separately checked by G2_record;
  for every closed plan GateDeliveryPlan_b(s) ∈ GateDeliveryPlanSet_b:
      ItemView_{P_K}(GateDeliverySupport, destschema_s, class(s)) is defined,
      where delivery_view_role_b(s) := destschema_s by
      Boundary Transaction Envelope §8.1.
```

See [Boundary Transaction Envelope](boundary-transaction-envelope.md).

Here `class(s)` is the slot's declared disclosure class, or `⊥` when it declares
none. An undefined entry or unformed record schema is an incorrectly typed
source in the sense of the preceding paragraph: abort and discard the entire
Gate probe. `G1` types the items that canonical boundary realization carries
and forms the schemas of the records the transaction may commit; The `G1` check is deliberately item-only; `G2` in §7.5.1
separately completes the Gate record fields, source/receiving views and
transform typing. Neither check grants Gate delivery authority beyond the
existing `Xfer` `Deliver` slot.

**Division between closure, G1 and G2.** Closure owns exact source existence, uniqueness, form, identity and the applicable declared slot-policy identity obligation. For `ExactHistoricalCrossingLineage`, require a closed `BoundArtifact` whose exact CarrierRef resolves to one established Complete Admission Frame §2.1a non-attestation historical crossing-record entry; conversely, a historical source of this first supported class must select this tag, not the same-b tag or an omitted/unsupported policy; do not require derived SourceTypingRef at closure. The full G-H chain is checked in G2. For same-b `ExactSourceLineage`, retain the exact same-b RecordPlanRef requirement; G1 owns item typing; G2 owns the full record class equality, finite compatibility, source/receiver restriction interpretation, stored-recipient check, source typing and transform validity. All failures after YES take `BoundaryEnvelopeValidationFailure`; no implicit pre-query compatibility check is retained. Typed Delivery §8 checks actual committed-field agreement rather than re-evaluating K permission. A separately declared pre-query `Cond(g)` does not waive G2.



All post-body source closure, G1/G2 and envelope checks refer to the exact **already prepared** `b` of `Scope_g`; there is no new or second allocation of `BoundaryTxnPlanId` after the body. Once these checks pass, form the one retained `BoundaryTxnPlan(b)`, identify any attributed ordinary Action source claim with the plan's projection (one semantic claim), and perform the coherent atomic transaction-root merge. Failure releases the ordinary staged plan claim without revoking a query occurrence already issued under `ε̂`.
### 7.5.1 Gate delivery and full record typing `G2`

For an admitted `KGate`, the full K-time `G2` check has already succeeded.
The separate `G2_retained(b,P)` predicate names **only** the retained,
frame-free consequences of `G2`, not a fresh permission lookup. Its frame-dependent clauses are validated
instead by re-admission against the exact `AFrame` retained by Layer R.
The two predicates are therefore not definitionally identified:
`G2(b,P_K;F)` is the complete admission-time check; `G2_retained(b,P_K)`
is the projection preserving the formed slot name, complete record fields,
source typing reference, `v_s,w_s`, destination schema and well-typed
transform. For an admitted K, full `G2` entails `G2_retained`; an arbitrary
K satisfying only `G2_retained` need not have admissible source permission.

```text
G2_retained(b,P_K) := G2_record(b,P_K) and
  for every Deliver slot s of retained b:
    GateDeliverViewSpec_g(s) is statically formed;
    SourceTypingRef_b(s) is an exact retained typed source identifier;
    GateDeliveryIdClaim_b(s) is the unique retained typed fresh-name claim
      for DeliveryDeclarationId(b,s), with no committed identity yet;
    v_s,w_s are the two stored values of DeliveryTyping_b(s);
    v_s ∈ View_{P_K};
    destschema_s ∈ DeliverySchema_{P_K};
    ⟦steps_s⟧_{P_K}(v_s) = w_s ∈ destschema_s.
```

This formula neither queries `PolicySnapshot` nor asserts that the source
has become locally available. Its sound use on a pipeline-derived execution
relies on the separately re-checked `AFrame` admission certificate.

After exact source closure and `G1`, and **before** retaining the Gate probe,
apply one finite static typed check `G2(b,P_K;F)` to each closed Gate delivery
plan and each retained structural-record member:

```text
G2(b,P_K;F) := G2_record(b,P_K) and
  for every s ∈ DeliverSlots(g):
    G2_non_scope(s,b,P_K;F) and the source episode-scope conjunct.

G2_non_scope(s,b,P_K;F) :=
    (selector_s,destschema_s,steps_s) is a formed fixed ViewSpec of s;
    the one GateDeliveryIdClaim_b(s) is valid and compatible with
      the retained transaction fresh-claim namespace (Boundary Transaction Envelope §8.2);
    v_s := Den_{P_K}(selector_s, ClosedSource_b(s)) is defined uniquely;
    w_s := ⟦steps_s⟧_{P_K}(v_s) is defined and in destschema_s;
    for an imported `BoundArtifact`, PolicySnapshot.TransferSourceSupport
      names the exact Gate slot (checked here, not before query);
    for a first-scope same-b non-attestation BoundaryRecord(RecordPlanRef(b,j)):
      RecordDisclosureOK(c_j,s,v_s,w_s);
    for an established historical non-attestation Gate crossing record
        under ExactHistoricalCrossingLineage:
      selector_s = ArtifactView;
      the exact imported immutable classification c_h has
        positive producer-declared portability;
      λ⁻(g) = stored producer_locus of that same source;
      RecordDisclosureOK(c_h,s,v_s,w_s);
    for other supported source forms:
      preserve the source owner's separately existing classification/disclosure
        checks; no new first-scope permission is conferred;
    any intentional witness material has its own separately authorized
      production contract satisfying Witness Boundary Minimality §4.

RecordDisclosureOK(c,s,v_s,w_s) :=
    class(s) ≠ ⊥ and DName(c) ≠ ⊥;
    DiscOf_{P_K}(class(s)) and dc(c) are both defined, and equal;
    (dc(c), disc_{P_K}(v_s)) ∈ ArtifactViewDiscCompat_{P_K};
    with D := DiscInterp_{P_K}(disc_{P_K}(v_s)):
      λ⁻(g) ∈ Prod_D, (GateSchemaId(g),TransferSlotId(s)) ∈ Slots_D,
      steps_s ∈ Steps_D, Resid_D = ⊤;
    with D' := DiscInterp_{P_K}(disc_{P_K}(w_s)):
      λ⁺(g) ∈ Recv_D', Resid_D' = ⊤;
    λ⁺(g) belongs to the immutable stored recipient set of c, and
      every additional c restriction is formed and independently satisfied;

G2_record(b,P_K) :=
  every j ∈ StructuralRecordPlan_b has a complete and compatible
  GateRecordObsPlan_b(j) under P_K, including one exact artifact view,
  one producing locus, all generic Obs fields, and any required
  attestation-specific provenance/scope/producer-side rule;
  its complete immutable classification c_j (including the fixed
  ClassLabel, producing-side resolution, recipient-locus set,
  portability and other declared restrictions) is checked as a
  source-formed record field independently of G1's label check; and
  its one prospective ObservationId (GateRecordObsIdClaim_b(j), or
  GateAttestationObsIdPlan(b,j) for an attestation member) is formed, unique
  and compatible with the retained fresh-claim namespace (Boundary Transaction Envelope §§10.3–10.4).
```

`G2_non_scope` and `RecordDisclosureOK` are local names for the displayed conjuncts, not new source-selection or authority judgments. Evaluate the independent slot checks and the applicable source-identity/scope rule together before retaining the plan. In the historical case §7.5.3 checks G-H1–G-H3 and G-H5 against the derived exact source, and G-H4 cites the already evaluated non-scope conjunction. Neither the latter nor its disclosure subexpression invokes the source episode-scope rule.

**D-W0-2 exact compatibility reading.** In `G1`, `Compatible_{P_K}` is tested
on the record schema and `ClassLabel(c_j)` of the complete K-declared
record classification `c_j`, not on the entire locus-bearing immutable
classification object. `G2_record` continues to check all eleven fields of
the source-formed record and the complete `c_j` (including resolution of
side-relative recipient labels against the *producing* Gate). For a `Deliver`
source, `G2` additionally checks the importing Gate's receiving locus
against the source's *stored* recipient set, together with provenance,
source-to-slot match, fixed view, scope and other already-required checks.
Neither this label projection nor `NOM_rec` changes how a record is made
available, how its payload is presented, or which source types are
Gate-deliverable.

For the supported current-Core source branch, `Den` is the exact source-typing lookup of
[Boundary Transaction Envelope](boundary-transaction-envelope.md) §8.1. A source with no lawful typed lookup
fails closed, including `ContainedProjection` pending its independent
producer-side repair. `BoundArtifact` keeps its existing pre-query binding
type and identity validation; its `TransferSourceSupport_F` permission
([Complete Admission Frame](complete-admission-frame.md) §4.1) is checked only here, post-YES, together
with its immutable selected view and exact profile identity. No check reads
history-indexed carrier presentation, payload, or later visibility.

`w_s ≼_{P_K} v_s` is a theorem from the finite well-typed step sequence and
SEQ-NA, not an emergency runtime check. `G2` does not require the source view
to be locally *available* and does not imply any `DeliveryCommitment` or
`EffectiveDelivery`. A Gate may admit a delivery that later commits without
being effective. An invalid `G2` result discards the complete Gate probe via
the existing post-YES envelope-validation-failure route. Ordered Choice may
then query a later branch; this is not equivalence with the older fold on
rejected probes. The guarded body remains Gate-flat in current Core.

Then construct one complete [Boundary Transaction Envelope](boundary-transaction-envelope.md) containing:

```text
the provisionally Accepted evaluation, with final Gate retention now verified
the prospective crossing-name claim and crossing-record plan
the exact post-YES bound ManifestPlan_b, placement changes, and exact staged capability transfer
claims induced by ownable capability carriers
the complete guarded-body Action contracts
the exact GateDeliveryPlanSet_b closed from the static Deliver slots
all required local authority / projection plans owned by the contained Actions
all bounded structural records
```

**Boundary output identity closure (before retention).** Form the
statically grounded `CapabilityPlan_b` output-entry positions of
[Boundary Transaction Envelope](boundary-transaction-envelope.md) §7. Each uses a typed
`CapOutputEntrySpec_g(s,k)` and the exact Boundary Transfer Contract §11 bound source witness.
Reject a missing, duplicated, wrong-kind, unsupported, verdict-generated or
post-evaluation-invented entry/position. `Attenuate` is an output-entry kind,
not a transfer mode. Form exactly one
`GateCapOutClaim_b(s,k,i) : FreshClaim[CapId]` per position from the
`FreshNameState` of [Complete Admission Frame](complete-admission-frame.md) §7.

Enumerate claims in the **canonical structural order** of `Xfer(g)` slots,
then `CapOutputEntryKind` (`Derive` before `Attenuate`), then integer output
index. Do not sort by supplied `CapId` spelling, run-time output data, or a
serialization order. Preserve the same position-to-supplied-value assignment
under typed re-admission equivalence. Each claimed output has its K-fixed
record shape and exact source, but is not a live precommit capability. Under
source containment each output-producing slot has one position, so in current
Core the kind and index tiers are degenerate and the order is the slot order;
the tiers fix the order for any later extension.

**Explicit BGSI check.** For all direct output positions in the *complete*
proposed envelope, resolve the fixed §11 injections to exact source `CapId`s
and require (i) pairwise distinct source tokens across all entries, (ii)
disjointness from every same-envelope Relocate carrier, and (iii)
disjointness from every contained `AuthMut` transforming source. Verify each
root's successful terminal disposition. Any missing, duplicated or unclaimed
source, bad disposition or ill-typed claim aborts the isolated Gate probe;
no output claim or capability survives the aborted probe.

*Lemma (BGSI is derived).* Every envelope that passes §7.1 and the body
admission of §7.4 satisfies (i)–(iii). *Proof.* By §7.1 and
[Boundary Transaction Envelope](boundary-transaction-envelope.md) §7, each output position's source is its
own slot's bound carrier, and each slot has at most one output-producing
entry, with one position. Distinct slots bind distinct ownable carriers
(Boundary Transfer Contract §7), giving (i); a Relocate slot forms no output
entry, giving (ii). The bound carrier holds its slot's transfer claim, which
[Staged Admission Ledger](staged-admission-ledger.md) §2 makes exclusive of every authority
reservation in the same ledger; §7.4 seeds that claim into the body ledger,
and a contained `AuthMut` transforming source is such a reservation, giving
(iii). □

The check is therefore the constructive confirmation of existing Authority
Conservation §3, Linear Use Discipline §2 and Staged Admission Ledger §2
law, not a new permission or an independent axiom. Clauses (i) and (ii) are
decided before the query by §7.1.

Validate atomicity, ownership, linearity, conservation, Gate-delivery source
closure, semantic-effect channel exhaustiveness, and the boundary output-claim
and BGSI conditions above.

On success, merge the Gate probe into the outer ledger and return the
following result with the same prepared contract used to build the
transaction frame:

```text
(KGate(p,GateEvalContract(ε̂),BTxnPlan,Kbody), Empty, Kmerged)
```

On failure, including post-acceptance body, G1/G2, manifest or envelope
validation failure, perform the Gate-local abort/discard and provisional-claim
cleanup of [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) §12, then return:

```text
(KEmpty, Gate(g,Pbody), K0)
```

The query/evaluation occurrence may remain in K instrumentation with its
`Discarded` disposition; no Gate contract or successful boundary effect is
retained. The crossing remains prospective until the boundary transaction
actually commits.

**Root/Action claim identification before merge.** For every prepared Relocate
source `(b,s,ρ_s)`, inspect the retained ordinary `ResourceClaims` projection.
If it contains a consumer claim on `ρ_s`, require its exact `(b,s,τ,x)`
attribution, receiving-side `TransactionInputRef(g,s)` binding and permitted
Borrow/Advance destination role. Because retained Action resource claims
already participate in Atom, Sequence and Parallel feasibility, there can be
at most one such claim; an independent or second consumer cannot survive to
Gate closure. At the merge, identify this attributed Action claim with the
boundary plan's projection as **one** semantic resource claim under
Staged Admission Ledger §1.1, retaining both origin contracts. If no
contained consumer exists, the boundary plan induces the one root claim.
Invalid attribution aborts the Gate; closing the ledger commits no effect.

### 7.5.2 Nominal Gate-record scope reading and same-transaction scope lemma

This section gives one owned reading of the `G2` conjunct "source episode
scope permits the current episode" (§7.5.1). It covers one source case only.

**Reading `NOM_rec`.** It applies when all three of the following hold:

- the closed source is `ClosedSource_b(s) = BoundaryRecord(RecordPlanRef(b,j))`;
- `j ∈ StructuralRecordPlan_b \ GateAttestationPlanSet_b`, for the same retained
  `b` ([Boundary Transaction Envelope](boundary-transaction-envelope.md) §§8, 10.1, 10.3);
- the member's `episode_scope_P` was formed under Boundary Transaction Envelope §10.3 as a nominal
  episode identity `η`.

In that case the conjunct holds exactly when:

```text
NOM_rec(η, F)  :=  η = EpisodeId_F                 (§13; Complete Admission Frame §13)
```

See [Complete Admission Frame](complete-admission-frame.md).

The reading has these limits:

- **No retyping.** The stored value is not retyped or rewritten.
- **No order or import.** It induces no episode order ([Episode Scope](episode-scope.md) §6) and
  imports nothing.
- **No grants.** It grants no availability, authority, Base fact or delivery
  ([Episode Scope](episode-scope.md) §4).
- **Renaming.** Under a lawful episode renaming, `η` was formed from
  `EpisodeId_F`, so both sides rename together and the equality is preserved
  (§13; [Complete Admission Frame](complete-admission-frame.md) §13).

**Cases left open.** This section neither establishes nor refutes the
conjunct for:

- a `BoundArtifact` source;
- a `ContainedProjection` source;
- any Gate-attestation member;
- any non-nominal scope value.

Their readings remain open. No general denial rule is
stated here.

**Lemma W1-SCOPE-NOM.** Fix a well-formed `F`, a retained `b` and a
`Deliver` slot `s` of it, with:

```text
W1N1  ClosedSource_b(s) = BoundaryRecord(RecordPlanRef(b,j)),
      j ∈ StructuralRecordPlan_b \ GateAttestationPlanSet_b of the same b;
W1N2  GateRecordObsPlan_b(j) is complete and G2_record holds for it;
W1N3  episode_scope_P(j) is the nominal value EpisodeId_F, fixed at K-time.
```

Then the conjunct "source episode scope permits the current episode" of
`G2(b,P_K;F)` holds for `s`.

*Proof.*

- **Source form.** W1N1 is fixed by K-time source closure (§7.5;
  [Boundary Transaction Envelope](boundary-transaction-envelope.md) §8). A `BoundArtifact` is a distinct
  constructor, so this case is never reached by relabelling an imported source.
- **Current episode.** The current episode of the `G2` evaluation is the one
  `EpisodeId_F` of this lifting call (§13).
- **Conclusion.** W1N3 and `NOM_rec` give `EpisodeId_F = EpisodeId_F`. □

**Non-claims.** The lemma establishes one conjunct. It does not establish any
other `G2` clause:

- ViewSpec formation;
- the `GateDeliveryIdClaim`;
- `Den`;
- the transform;
- classification, disclosure or provenance match with the slot;
- receiving-locus eligibility;
- Witness Boundary Minimality.

Nor does it establish Atomic closure, Success, Base introduction, availability
or effective delivery.

### 7.5.3 Non-attestation historical source-scope validation (first route)

This clause extends only the source-episode-scope conjunct of `G2` for
a **non-attestation** Gate structural record. The stored `episode_scope_P`
is never edited or inferred from a target frame.

For a `BoundaryRecord(RecordPlanRef(b,j))` of the same transaction with
`j ∈ StructuralRecordPlan_b \ GateAttestationPlanSet_b`, use the existing
nominal `NOM_rec` rule of §7.5.2 when the stored value is nominal.
If its producing schema explicitly formed
`NoProducerEpisodeRestriction` under [Boundary Transaction Envelope](boundary-transaction-envelope.md)
§10.3.1, the episode-scope conjunct holds, but nothing else follows.

For a `BoundArtifact` naming an imported **non-attestation Gate crossing record** in this first supported historical Deliver route, require the `ExactHistoricalCrossingLineage` policy. Validate the exact source-identity chain before using its scope. The policy does not authorize other source classes or impose its first-scope restrictions on a separately defined future policy:

```text
G-H1  the bound CarrierRef has the lawful pre-query type/identity binding;
G-H2  Boundary Transaction Envelope §8.1 Den resolves uniquely to one established Complete Admission Frame §2.1a entry h;
      SourceTypingRef_b(s), h.desig, h.meta and the same committed o agree;
G-H3  h's E2 construction judgment is valid, not a mere asserted token;
G-H4  the exact independently evaluated G2_non_scope(s,b,P_K;F) of
      §7.5.1 holds, including TransferSourceSupport_F for (o,GateKey(g),s)
      and the applicable slot/disclosure/recipient/transform checks; it
      does not invoke this §7.5.3 source-scope judgment;
G-H5  the stored source scope is one valid K-formed value of its producer
      schema, with source production episode preserved by h.desig.
```

If G-H1–G-H5 are established, evaluate the episode-scope conjunct by:

```text
source.scope is nominal η
    -> (η = EpisodeId_F)             -- hence false for distinct prior E_s
source.scope is NoProducerEpisodeRestriction
    -> true                           -- only this conjunct
anything unformed or ambiguous
    -> false
```

Missing or ambiguous history import, source identity, scope formation or
transfer-source support fails the whole Gate probe by the existing G2
post-YES route. The result does not supply `Den`, `TransferSourceSupport_F`,
recipient eligibility, a legal transform, Base, presentation, committed
delivery or effective delivery. It creates no pre-query permission lookup.

Attestation members, attestation evidence import and `ContainedProjection`
are **not** given a new scope reading here. Nor is any protocol-index,
carry-count, temporal or lineage-relative scope constructor introduced.
Lemma W1-SCOPE-NOM is only a
same-transaction, non-attestation single-conjunct result.

## 8. Repeat

Apply [Bounded Repeat Desugaring](bounded-repeat-desugaring.md) and fold the resulting finite Sequence.

Each copy has distinct static positions and slot instances. Dynamic identifiers
are allocated only when the corresponding copied constructor admits.

## 9. Canonical matching and search

The fold may use matching, backtracking, constraint solving, or exhaustive finite
search.

Its semantic choice is fixed by the complete frame's canonical orders.

An implementation may not substitute a greedy first-found result unless that
algorithm is proved extensionally equivalent.

## 10. No committed effect during lift

At return, `K1` may contain outstanding reservations and complete plans.

It does not yet contain successful:

```text
resource creation, advancement, or retirement
resource derivation
primary capability mutation
classified projection creation
DeliveryCommitment publication
Gate crossing
```

The canonical fold decides and stages what may happen. It does not claim that it
has happened.

## 11. Query-history scope

This definition determines retained admission semantics. It does not by itself
compare query histories of distinct valid Parallel schedules or transport
realizations. Those histories are outside the retained triple. Their issue exclusions can affect later preparation. Agreement of ordinary results across schedules requires the applicable comparison premises.

## 12. Admission evidence boundary

The fold consumes `EvidenceSupport_F` from the fixed Complete Admission Frame.
It does not call a post-commit visibility relation and does not construct one.

A committed artifact from an earlier episode may influence admission only after
a frame constructor imports it and declares exact support for the candidate and
slot. An artifact produced, realized, or committed by the current lifting
continuation cannot feed back into the same fold invocation.

## 13. Episode scope and exact evidence transport

One canonical lifting call uses the single `EpisodeId_F` fixed by `F`. Every Gate Evaluation Occurrence created by that call receives that same episode scope before its local `GateEvaluationId` is allocated.

The fold passes the exact `GateEvaluationRef` and exact evidence-artifact bindings into every retained Gate contract, ledger projection, and Boundary Transaction plan. It never reconstructs episode scope from a local identifier and never re-resolves an evidence artifact after the fixed-frame binding has been made.

Under a lawful typed admission-input correspondence, renaming the frame episode scope transports all scoped Gate evaluation references componentwise and leaves the ordinary fold result otherwise unchanged at the strength stated by [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md).

## Ordinary local-delivery identity formation

The Atom occurrence construction forms each LocalDeliveryIdClaim specified by
[Action Occurrence](action-occurrence.md) in the canonical declaration order using the frame's
existing typed fresh-name supply. Formation is part of the transactionally
staged occurrence construction. Failure and discarded Choice, Parallel or Gate
probes discard their tentative local-delivery claims. Issued evaluation names remain excluded even after restoration of the ledger (§§6–7). Only retained
occurrences contribute these claims to the output ledger.

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Admission Determinism](admission-determinism.md) · [Admitted Pattern Structure](admitted-pattern-structure.md) · [Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Bounded Repeat Desugaring](bounded-repeat-desugaring.md) · [Complete Admission Frame](complete-admission-frame.md) · [Declared Admission Evidence Support](declared-admission-evidence-support.md) · [Episode Scope](episode-scope.md) · [Exact Pattern Residual](exact-pattern-residual.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Gate Non-Success and Non-Commitment](gate-non-success-and-non-commitment.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Pattern Carrier Reference](pattern-carrier-reference.md) · [Pattern Grammar](pattern-grammar.md) · [Pattern Structural Identity](pattern-structural-identity.md) · [Staged Admission Ledger](staged-admission-ledger.md) · [Typed Admission Equivalence](typed-admission-equivalence.md) · [Visibility Profile Selection Contract](visibility-profile-selection-contract.md) · [Witness Boundary Minimality](witness-boundary-minimality.md)

**Used as a prerequisite by**

[Atomic Admission Determinacy](atomic-admission-determinacy.md) · [Canonical Fold Conformance](canonical-fold-conformance.md) · [Canonical Realization](canonical-realization.md) · [Canonical Realization Uniqueness](canonical-realization-uniqueness.md) · [Complete-Candidate Potential Query Envelope](complete-candidate-potential-query-envelope.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Evaluator Erasure at Layer K](evaluator-erasure-at-layer-k.md) · [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) · [Frozen Episode Protocol](frozen-episode-protocol.md) · [Gate Transaction Determinacy](gate-transaction-determinacy.md) · [Gate Transaction-Local Resource Locality](gate-transaction-local-resource-locality.md) · [Layer K Contextual Admission Semantics](layer-k-contextual-admission-semantics.md) · [Layer K Failure and Residual Projection](layer-k-failure-and-residual-projection.md) · [Layer R Realization Contract](layer-r-realization-contract.md) · [Lifting Termination and Decidability](lifting-termination-and-decidability.md) · [Ordered Choice Determinacy](ordered-choice-determinacy.md) · [Parallel Bundle Determinacy](parallel-bundle-determinacy.md) · [Parallel Query Evaluation Schedule](parallel-query-evaluation-schedule.md) · [Prospective Atom Admission Determinacy](prospective-atom-admission-determinacy.md) · [Prospective Fold Canonicity](prospective-fold-canonicity.md) · [Query-Instrumented Layer K Judgment](query-instrumented-layer-k-judgment.md) · [Realization Soundness](realization-soundness.md) · [Reference Realization Existence](reference-realization-existence.md) · [Routing Reification](routing-reification.md) · [Runtime Structure Generation Obstruction](runtime-structure-generation-obstruction.md) · [Sequential Prefix Determinacy](sequential-prefix-determinacy.md) · [Sortwise Fresh-Name Eligibility](sortwise-fresh-name-eligibility.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
