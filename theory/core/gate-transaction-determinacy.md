[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Gate Transaction Determinacy

## 1. Statement

Assume an ETC-valid procedure `L` agrees with the canonical fold on the strict guarded body of `Gate(g,Pbody)` **at `L`'s own Gate-body input** `TxnIn_g(BuildTxnFrame(F, GateEvalContract_L(ε̂_L)), K_child^L)`, as defined by [Complete Admission Frame](complete-admission-frame.md) §10.

For one fixed complete frame `F` (including its `VisibilityProfileBinding` with `P_K`) and incoming staged ledger, `L` and the canonical fold produce typed-admission-equivalent Gate results and assign the same Gate outcome role in [Query-Instrumented Layer K Judgment](query-instrumented-layer-k-judgment.md), subject to the explicit preparation/history and source hypotheses below. The guarded body is Gate-flat under [Pattern Grammar](pattern-grammar.md).

**Two-locus prepared-name bridge.** For every reached Gate with an accepted prepared evaluation, each procedure constructs its own `BuildTxnFrame(F,GateEvalContract(ε̂))`. This frame presents the unchanged committed projection at `λ⁻(g)`, exact prepared resource-role Relocate presentation at `λ⁺(g)`, and forwards other lawful `FrameIn` projections without creating capability authority, evidence support or a second fresh supply. The two procedures need not choose literally equal `(e,b)` names. §2 specifies their pairing and relates the two body inputs under [Typed Admission Equivalence](typed-admission-equivalence.md) §1a.

The theorem is relative to the **proof-only issued-history** comparison of §2, the directed Gate-schema contract of [Gate Schema](gate-schema.md) §5 and [Boundary Transfer Contract](boundary-transfer-contract.md) §2, and the effective feasibility decider of [Lifting Termination and Decidability](lifting-termination-and-decidability.md). It does **not** establish canonical-fold episode-wide non-reuse across several reached Gate positions; that obligation remains open.

The globally injective typed `RecordPlanRef(b,j)` constructor is defined in [Boundary Transaction Envelope](boundary-transaction-envelope.md) §10.0.

## 2. Determinate pre-query surface

The fixed input determines:

```text
GateKey
the presenting and receiving local profiles
the canonical local matches
pre-query structural predicates
transfer-slot source bindings, including any structurally planned Deliver source roles,
  and, for an ExactCarrierRef of a non-ownable artifact, its admission-visible
  typing (the committed Observation fields of an admission-visible structural
  record of Σ_committed) and the PolicySnapshot binding-support declaration
  subsequently checked post-YES at G2
the static Xfer(g) slot family, including every Deliver slot's view specification
the selected profile binding VProfileRef(P_K), VStatic(P_K,w_K)
QueryInput and SnapshotId
```

No procedure may issue the query before the authority and structural conditions
succeed.

**Decision-read separation.** The present section lists data *determined* by the fixed input, including Deliver ViewSpecs and imported source typing later used by G2. It does not assert that a pre-query **decision** reads all those data. The strictly smaller decision-read projection `PreGate` is owned by [Query-Instrumented Layer K Judgment](query-instrumented-layer-k-judgment.md) §6.1; its authorized read set is what controls query issuance.



**Prepared identities, issued history and fresh-name pairing.**

*Prepared names.* Each procedure prepares, under [Canonical Lifting Fold](canonical-lifting-fold.md) §7.1 and [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) §§2, 5, its own evaluation identifier `e : GateEvaluationId[η]` and its own singleton planned name `b : BoundaryTxnPlanId`. The two procedures' names need not be literally equal. Neither name occurs in the query value (QI-No-Fresh, [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md); [Logical Gate Query Occurrence](logical-gate-query-occurrence.md) §2). The preparation is judged against **this Gate's own incoming probe ledger**. It says nothing about joint compatibility with concurrently probed siblings.

*Notation.* For a sort `σ`:
- `Avail_F(σ) := Supply_F(σ) ∖ Unavailable_F(σ)` is the set of available members of the frame's declared typed supply ([Complete Admission Frame](complete-admission-frame.md) §7);
- `Claims_σ(K)` is the set of sort-`σ` fresh claims of `K` ([Staged Admission Ledger](staged-admission-ledger.md) §4).

If the supply is presented as an enumeration, `Supply_F(σ)` is its range. Effectiveness of membership tests is a separate premise of [Lifting Termination and Decidability](lifting-termination-and-decidability.md).

*Issued-history side condition.* The fixed input `(F,K)` does not determine which evaluation names a preparation may designate. [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) §9 (issued-name exclusion) also excludes every name issued earlier in the same episode, including issues of discarded probes ([Gate Non-Success and Non-Commitment](gate-non-success-and-non-commitment.md) §1).
- The comparison therefore carries, as a **proof-only parameter**, the finite sets `H_L` and `H_fold` of evaluation names each procedure has issued earlier in this root call.
- These sets are related by an origin-preserving bijection `π : H_L → H_fold` that pairs each issued name with the name issued at the same Gate position and visit, discarded issues included.
- `H` is not an admission-input coordinate, a ledger field, or part of either result. It is a constraint the proof describes. A procedure that enforces issued-name exclusion must actually track earlier issues in its instrumented history or episode protocol. They cannot be reconstructed from the retained result after an Ordered Choice discard.
- Nothing in this note asserts that the `fold_lift(P;F,K₀)` signature implements that tracking. **For the canonical fold**, conformance with issued-name exclusion at this preparation is an explicit premise. It is vacuous when this is the only Gate position the call can reach, and is otherwise an open designation obligation.

*History–ledger coherence.* The procedure's configuration at this preparation must be reachable in the sense of [Sortwise Fresh-Name Eligibility](sortwise-fresh-name-eligibility.md). A **configuration** consists of:
- the incoming probe ledger `K`;
- the actual issued history `H`;
- the traversal position;
- where Parallel occurs, a valid query-evaluation schedule.

Reachable configurations start from a lawful root input `OrdIn(F,K₀)` and follow lawful constructor steps. Those steps record every issue, including issues in aborted or discarded probes. The incoming ledger is never an unissued preparation snapshot. On reachable configurations each history is coherent with `K` (Lemma HLC): every available evaluation-name claim of `K` was issued earlier in this root call. Because `K` is fixed here:

```text
Claims_e(K) ∩ Avail_F(GateEvaluationId[η])  ⊆  H_L ∩ H_fold
H_L, H_fold  ⊆  Avail_F(GateEvaluationId[η])
```

Claims that originate in earlier calls of the episode lie outside `Avail_F`, by episode entry ([Complete Admission Frame](complete-admission-frame.md) §13).

*Preparation decision.* By [Sortwise Fresh-Name Eligibility](sortwise-fresh-name-eligibility.md) (eligibility form) together with history–ledger coherence, the names each procedure may designate are exactly:

```text
E_L    = Avail_F(GateEvaluationId[η]) ∖ H_L
E_fold = Avail_F(GateEvaluationId[η]) ∖ H_fold
B      = Avail_F(BoundaryTxnPlanId)   ∖ Claims_b(K)
```

- These sets are independent of the Gate's structural position, `GateKey`, transfer family and body.
- `B` is common to both procedures because `(F,K)` is fixed.
- `|H_L| = |H_fold|` (by `π`) and both histories lie inside the same available set. So `E_L` and `E_fold` are equinumerous: equal finite size if the available set is finite, both infinite otherwise.

Both procedures can therefore prepare names or neither can. The decision is made by the effective feasibility decider of [Lifting Termination and Decidability](lifting-termination-and-decidability.md); the cardinality argument only shows that the two decisions agree.

A failed preparation issues no query and returns the unchanged whole Gate residual. Its stop class is the source-specific class of [Layer K Failure and Residual Projection](layer-k-failure-and-residual-projection.md) §4 (`PreQueryStructuralRefusal` with query stage `NotPrepared` for name infeasibility).

*Pairing.* If both prepare, let `ι` be the established-name input map. It is the identity here, since both procedures read the same `(F,K)`. Define:

```text
ι_g := ι ⊔ { e_L ↦ e_fold , b_L ↦ b_fold }
```

- Each new name is fresh for its own procedure and disjoint from the established identities on both sides.
- The two names of each pair have the same sort and the same Gate structural origin and preparation role.
- So `ι_g` is a sort-preserving bijection extending `ι` on represented identities (Typed Admission Equivalence §1b, available-count correspondence).
- After preparation, per-sort eligible remaining capacity is equal on both sides for every sort.
- On issue, `π` is extended by `(e_L, e_fold)`.

*Not required.* The pairing requires none of the following:
- an order-isomorphism of the residual unused supplies;
- a frozen correspondence of unused names;
- a rule forcing either procedure to take a particular eligible name.

The order-preserving supply witness of Typed Admission Equivalence §1 compares **complete frames** only.

*Body inputs.* Each procedure applies the one `BuildTxnFrame` constructor to its own prepared contract ([ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) §9). Given `ι_g`, the two `TxnIn_g` inputs correspond under Typed Admission Equivalence §1a:
- the base input pairs are identical;
- `ε̂` and `b` are mapped componentwise;
- `R_g` is literally identical;
- `Scope_g` maps to `Scope_g'`, and `RootSeed_g` follows;
- each child ledger begins from its own accepted contract root, and the two roots are paired by `ι_g`.

*Scope.* This clause gives local preparation agreement and name pairing for **one** Gate at one fixed input. Continuation inputs reached after earlier, differently spelled choices are isomorphic, not identical. Comparison at such inputs is obtained by applying this fixed-input statement at `L`'s own input and transporting the canonical continuation with domain-indexed [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md), not by treating related inputs as identical.

The clause does not establish:
- episode-wide non-reuse of issued names by the canonical fold;
- the cross-call episode-entry producer;
- joint plan-name feasibility for Parallel siblings (the Gate-bearing Parallel compatibility and Parallel candidate-set questions);
- any rewriting of an issued contract's `b` ([ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) §16).

**Single-position specialization.** When this Gate is the only Gate position the root call can reach, `H_L = H_fold = ∅`, `Claims_e(K) ∩ Avail_F = ∅` by history–ledger coherence, and both procedures read the same `(F,K)`. The designatable sets are then literally equal, and the preparation-agreement step needs neither the eligibility lemma nor `π`.
## 3. Every retained Gate delivery plan field is formed

For a retained Boundary Transaction plan `b` and Deliver slot `s` with
`d = DeliveryDeclarationId(b,s)`, the table lists the **12 tuple fields** of
[Boundary Transaction Envelope](boundary-transaction-envelope.md) §8, then **1 attached slot declaration**, then
**2 derived views** and **1 prospective identity supply claim**. These four non-tuple entries are not Boundary Transaction Envelope §8 tuple members unless
Boundary Transaction Envelope §8 is separately amended to add them. "Static" means fixed by `(g,s)` alone. "Iso" means it
corresponds under the typed admission isomorphism `ρ` already established by
the guarded-body and closure steps of §4.

| Field | Formation | Correspondence |
|---|---|---|
| `DeliveryDeclarationId(b,s)` | `(BoundaryTxnPlanId b, TransferSlotId(s))` | iso on `b`, static on `s` |
| `TransferSlotId(s)` | slot | static |
| `GateKey(g)` | positioned instance | static |
| `GateEvaluationRef ε̂` | accepted evaluation | iso |
| `ClosedSource_b(s)` | unique closure (Boundary Transaction Envelope §8) | iso |
| `source_locus_b(s)` | `λ⁻(g)` | static |
| `receiving_locus_b(s)` | `λ⁺(g)` | static |
| `destination_role(s)` | slot | static |
| `disclosure_class(s)` | slot; `class(s)` with the `⊥` convention | static |
| `provenance_policy(s)` | slot | static |
| `delivery_view_role_b(s)` | `destschema_s` of the slot's view specification | static |
| `support_role_b(s)` | structural role key `sup(b,d)` | iso on `b` |
| *attached:* view specification | `(selector_s, destschema_s, steps_s)` of the slot | static |
| *derived:* source view `v_s` | `Den_{P_K}(selector_s, ClosedSource_b(s))` from admission-visible source typing | invariant under `ρ` (no clause reads a fresh name) |
| *derived:* receiving view `w_s` | `⟦steps_s⟧_{P_K}(v_s)` | determined by `v_s` |
| *prospective name claim outside the 12-field tuple:* `GateDeliveryIdClaim_b(s)` | one typed fresh-name supply indexed by `(b,TransferSlotId(s),DeliveryId)` under Boundary Transaction Envelope §8.2 | iso on b; typed name supply transported |

Each delivery plan additionally retains the derived
`DeliveryTyping_b(s) = (SourceTypingRef_b(s),v_s,w_s)` subrecord. The
frame-dependent metadata and permission checks are witnessed by **re-running
admission on the exact `AFrame`** through the existing R-to-E typing
certificate, not by a second K-admission certificate. `RTypeOK` checks the
frame-free consequences of the stored values. The typed source reference,
its metadata, and the policy declaration correspond under the admission
isomorphism because they are fixed by the same frame and stable identities.

No field is left to procedure choice. In particular, the `GateDeliverySupport`
item key `(GateDeliverySupport, destschema_s, class(s))` read by `G1` is
static.

## 4. Proof

> **Proof**
> By generic admission and Admission Determinism, both procedures agree on
> whether the two local authority profiles admit, and on the selected
> pre-existing capability footprints. The non-authority pre-query predicates
> (`Cond(g)`, transfer-source binding validation, ownable transfer claims) are
> defined by [Canonical Lifting Fold](canonical-lifting-fold.md) §7.1 as functions of the fixed frame and
> the probe ledger, so both agree on them; Admission Determinism is not used as
> a Pattern-level theorem.
>
> By §2, each procedure can prepare its exact `(e,b)` names if and only if the other can, relative to the matched lawful histories and eligible remainders. If preparation fails, neither issues a query. Both return the unchanged whole Gate residual with the same source-specific `NotPrepared` structural refusal for name infeasibility; authority refusals retain their distinct classes.
>
> If preparation succeeds, the [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) fixes one
> declared query input and snapshot-stable verdict result. Both procedures
> therefore obtain the same verdict class.
>
> `NO` and `UNKNOWN` are non-success. By
> [Gate Non-Success and Non-Commitment](gate-non-success-and-non-commitment.md), both discard every provisional Gate
> object and return the original Gate residual.
>
> On `YES`, both enter provisional `Accepted` ([Gate Evaluation Occurrence](gate-evaluation-occurrence.md) §11), each forming `BuildTxnFrame` on its **own** prepared contract. QI-No-Fresh makes their query values equal independently of raw `e`/`b`. The pairing `ι_g` from §2 relates their exact `TxnIn_g` body inputs. The guarded-body hypothesis gives agreement at `L`'s own body input, and domain-indexed [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) transports the canonical body result to the fold's body input. Typed composition ([Typed Admission Equivalence](typed-admission-equivalence.md) §10) yields complete body agreement, including agreement on emptiness of the body residual.
>
> **Closure.** Body agreement closes the same fixed `Deliver` slot family. Each
> planned source role resolves against corresponding admitted contracts and
> record plans, so closure succeeds on one side iff on the other. The closed
> sources correspond under `ρ`.
>
> **Plan fields.** Every remaining field, including the per-slot
prospective `DeliveryId` name-supply claim, is fixed by §3 and Boundary Transaction Envelope §8.2.
The claim key is formed from `b` and the static slot identity. The actual supplied value and feasibility transport under `ρ` only by the post-body formation premises of §4.1; corresponding failures to supply it are G2 rejections. No
committed `DeliveryId` is allocated at Layer K. Every other field is fixed by §3: static fields are equal;
> iso fields correspond under `ρ`; `v_s` and `w_s` are equal because the
> source-typing record read by `Den` is located by an identity that `ρ` maps to
> its correspondent with equal non-identity fields. Each `GateRecordObsPlan_b(j)`
> is fixed by admitted Gate Schema declarations and by functions of
> corresponding typed sources ([Boundary Transaction Envelope](boundary-transaction-envelope.md) §10.3), so its
> non-identity coordinates are equal and its identity coordinates correspond
> under `ρ`. These are exactly the fields Typed Admission Equivalence §6
> preserves.
>
> **G1.** Each clause tests definedness of `ItemView_{P_K}` on a static
> schema-level key (§3), so both procedures obtain the same verdict.
>
> **G2.** Each clause of [Canonical Lifting Fold](canonical-lifting-fold.md) §7.5.1 is a predicate on
> static slot data, on `P_K`, on `v_s` and `w_s`, on the closed source's
> classification, provenance and episode scope, on `λ⁺(g)`, and, for a
> `BoundArtifact`, on the frame's `TransferSourceSupport_F` entry for that
> pre-existing source identity, which `ρ` fixes; all are equal on both sides.
> Record-member clauses are indexed by `RecordPlanRef(b,j)`, which `ρ` maps
> injectively ([Boundary Transaction Envelope](boundary-transaction-envelope.md) §10.0). So both obtain the
> same verdict.
>
> **Envelope.** Envelope validation reads the corresponding retained families,
> so both obtain the same verdict.
>
> If any of closure, G1, G2 or envelope validation fails, both abort the probe
> and return the whole Gate with the same outcome role (§5). If all succeed,
> both retain one equivalent Gate evaluation contract, one equivalent Boundary
> Transaction plan with field-by-field corresponding `GateDeliveryPlanSet`
> families in static slot order, and one equivalent completely admitted body.
> The `BoundaryTxnPlanId`, prospective crossing-name claim, occurrence-qualified
> closed-source identities, support role keys and other fresh plan-local names
> may differ only under the typed isomorphism.
>
> No `GateCrossingId`, `Disc` or payload effect is committed by either result.
> Therefore the complete Gate results are typed admission equivalent. □

### 4.1 Strict dependencies and limits of the proof skeleton

The §4 argument is a **conditional proof**, not a completed unconditional
establishment: it requires actual source-owner successors for every newly
formed value; the immutable admission-visible record metadata and explicit
PolicySnapshot transfer permission; declared one-view record formation;
record-member injectivity; the source-owned two-locus `BuildTxnFrame` and §2 history/ACC pairing; and the canonical fold’s general issued-name designation obligation; and an established
fresh-name transport preserving the metadata lookup. The proof does not
establish a novel frame projection or turn a validly typed committed delivery
into an effective delivery.

The Gate `Deliver` source's `producer_locus` is not automatically its
`source_locus`; in particular prior committed artifacts may have been produced
at another locus. Nothing here imposes a general availability
precondition on G2 or proves the receiving locus has only the delivered view.

All QI outcomes are evaluated under the strengthened fold. Pass-case
conservativity against the predecessor holds when every newly reached G2 check
passes; full old/new equivalence upon new rejection is *not* asserted.

**Allocation boundary within the conditional proof.** The §2 pre-query result concerns only preparation of `e,b` on its corresponding lawful inputs; it neither proves both procedures reach the Gate nor transports ordinary body allocations. The body comparison invokes the actual reached-input conditions of [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) §2. After a fully admitted body, compare the complete legal prospective-name formation required by Boundary Transaction Envelope §§8.2, 10.3–10.4 and Canonical Lifting Fold §§7.5–7.5.1 at the actual retained state, including the exact crossing, record/observation, attestation, delivery and direct capability-output claims wherever declared. Equality of non-identity fields or structural claim keys is not itself a proof that the corresponding supplied values exist. Require two-sided legal formation and transport of actual chosen name claims; use the resulting comparison in G1/G2 and envelope checks. A Gate that cannot form a required claim does not retain a partial envelope. Preserve exact source-defined rejection and issued history; no retrospective reallocation of prepared `e,b`, and no new outcome role.

## 5. Outcome roles

| Failure after `YES` | Outcome role in [Query-Instrumented Layer K Judgment](query-instrumented-layer-k-judgment.md) §6 |
|---|---|
| guarded-body residual nonempty | `GuardedBodyResidual` |
| post-verdict reservation invalidation | `PostVerdictReservationInvalidation` |
| Deliver source closure failure, `G1` failure, `G2` failure, envelope validation failure | `BoundaryEnvelopeValidationFailure` |

In each case the query occurrence is `Resolved(YES)` with disposition
`Discarded([])`. The Gate-flat body contributes no nested Gate query occurrence.

This table gives the general labels. In the canonical path of Canonical Lifting Fold §§7.2–7.5 the reservation-invalidation row is unreachable under the unchanged pre-query checks. Failure to form required post-body plan claims routes to `BoundaryEnvelopeValidationFailure`.
The closure, G1 and G2 rows use the existing envelope failure role.

## 6. Independence from oracle truth

The lemma uses only the fixed bounded verdict result.

It does not require or prove:

```text
YES implies obligation truth
evaluator soundness
witness visibility
opaque-interior correctness
```

## 7. Non-claims

This lemma does not prove:

- that a retained delivery plan's source view is available;
- that a delivery commits;
- that a delivery is effective;
- that the receiving locus learns no other view of the source through another
  route;
- realization or execution of the plan;
- completion of the transaction-local frame definition or of record
  member identity.


- that `fold_lift(P;F,K₀)` tracks issued history, or episode-wide non-reuse of issued `GateEvaluationId`s by the canonical fold, or a producer carrying issued history across root calls;
- joint plan-name feasibility or canonical family selection for Parallel siblings;
- any order-isomorphism of residual fresh supplies, or a forced allocation order;
- rebasing of an already issued contract's prepared `b`.

---

**Declared prerequisites**

[Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Boundary Transfer Contract](boundary-transfer-contract.md) · [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Complete Admission Frame](complete-admission-frame.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Gate Non-Success and Non-Commitment](gate-non-success-and-non-commitment.md) · [Layer K Failure and Residual Projection](layer-k-failure-and-residual-projection.md) · [Lifting Termination and Decidability](lifting-termination-and-decidability.md) · [Pattern Grammar](pattern-grammar.md) · [Query-Instrumented Layer K Judgment](query-instrumented-layer-k-judgment.md) · [Sortwise Fresh-Name Eligibility](sortwise-fresh-name-eligibility.md) · [Typed Admission Equivalence](typed-admission-equivalence.md) · [Visibility Profile Selection Contract](visibility-profile-selection-contract.md)

**Used as a prerequisite by**

[Fold Canonicity](fold-canonicity.md) · [Verdict Interface Necessity](verdict-interface-necessity.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
