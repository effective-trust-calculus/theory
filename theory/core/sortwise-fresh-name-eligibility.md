[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Sortwise Fresh-Name Eligibility

## 1. Scope and definitions

This lemma concerns the lawful Gate-preparation identities `e : GateEvaluationId[η]` and `b : BoundaryTxnPlanId`, and separately a *conditional* Gate-free fresh-name compatibility result. It does not prescribe canonical spelling or add issued history as a fold result field.

For sort `σ` write `Avail_F(σ) := Supply_F(σ) ∖ Unavailable_F(σ)`, from the declared typed supply. Write `Claims_σ(K)` for the exact sort-`σ` staged fresh claims. `H` is the proof-only finite set of **actually issued** evaluation names from the current root call. The exact `GateEvaluationId` claim has exclusive origin in an issued and retained Gate contract (RED-Seq/E-ORIGIN). Episode ENTRY excludes earlier-call issues from `Avail_F`; root-input ENTRY-PROV states that incoming retained Gate contracts truly came from earlier issues. Both are formation obligations owed by the caller; neither is reconstructed from ledger coherence.

## 2. Reachable configurations and HLC

**Reachable configurations.** For a root call, a **configuration** is

```text
c = (K, H, p [, SQ])
```

- `K` is the incoming probe ledger at traversal position `p`.
- `H` is the actual issued history so far.
- `SQ` is a valid query-evaluation schedule (under the separately declared lawful Parallel scheduling contract). It is carried only when the root contains Parallel.

`Reach_F` is the least set of configurations derivable by the rules below. It is a **proof-indexed** relation: neither a fold input coordinate nor a result field. `RL_F`, its projection to ledgers, is kept only as a name for reference.

| Rule | From | To |
|---|---|---|
| **C0 (root)** | — | `(K₀, ∅, root)`, provided `(F,K₀)` satisfies ENTRY-PROV |
| **C1 (Atom)** | `(K, H, p)` at an Atom | success: `(K ⊕ ΔK_τ, H, next)`; refusal: `(K, H, next)` |
| **C2 (Sequence)** | | thread the current configuration through the children in order; the first nonempty residual stops at `(K_current, H_current, next)` |
| **C3 (Ordered Choice)** | `(K_in, H_in, p)` | Branch `i` is probed from `(K_in, H_i, pᵢ)`, where `H₁ = H_in` and `H_{i+1}` is the history after probe `i`, **including issues of discarded probes**. If branch `j` is the least fully admitting branch: `(K_in ⊕ ΔK_j, H_after_j, next)`. If none admits: `(K_in, H_after_last, next)`. |
| **C4 (Parallel, under `SQ`)** | `(K_in, H_in, p)` | Every branch or candidate probe starts from the pre-Parallel ledger `K_in`, with the history accumulated in `SQ`'s order. The output is the selected complete family's merged ledger with the history of every issue made under `SQ`. With no feasible family: `(K_in, H_after, next)`. **No merge of incompatible candidate contracts is licensed.** |
| **C5 (Gate)** | `(K, H, p)` | Pre-query failure: `(K, H, next)`. Issue of `e`: `H′ := H ∪ {e}`. Then: NO, UNKNOWN, or any post-YES failure gives `(K, H′, next)`; successful retention gives `(K ⊕ merge, H′, next)`. The accepted body is probed from `(K_child, H′, body root)`, where `K_child` is seeded under BODY-SEED from `K` and the **issued, provisional Accepted** contract. |
| **C6 (Repeat)** | | apply the rules to the desugared finite Sequence |

**Excluded.** The **unissued preparation snapshot** — the current Gate's own prepared contract before issue — is never the incoming `K` of any configuration. The Gate's fresh `e` and `b` belong to its preparation step. A raw partial allocation view inside a solver is not a recursive fold input either. No current [Canonical Lifting Fold](canonical-lifting-fold.md) §5 rule passes one as `K`, and any future rule that does so would need its own source clause.

**Lemma HLC (history–ledger coherence).**

Let `F` satisfy ENTRY, and let `(K, H, p [,SQ]) ∈ Reach_F`. Then:

```text
(a)  H ⊆ Avail_F(GateEvaluationId[η])
(b)  Claims_e(K) ∩ Avail_F(GateEvaluationId[η]) ⊆ H
```

*Proof.* By induction on the derivation of the configuration.

- **(a)** Every name in `H` was designated at its preparation, so by EXCL and SORT it lay in `Avail_F`, and `F` is fixed for the call. No rule adds a name to `H` except an actual issue (C5).
- **(b)** No rule removes a name from `H` (C3–C5 carry discarded issues forward), so an inclusion established at a premise configuration persists.
  - **C0.** By ENTRY-PROV every `GateEvalContract` in `K₀` was issued in an earlier call. By E-ORIGIN each `e` claim of `K₀` is induced by such a contract, on that contract's own `e`. ENTRY marks those names unavailable, so `Claims_e(K₀) ∩ Avail_F = ∅`.
  - **C1, C2, C6.** By E-ORIGIN an Action contract induces no `GateEvaluationId` claim, so no `e` claim is added.
  - **C3, C4.** The output ledger adds only the selected branch's or family's claims (MERGE). Each was added in a configuration whose history is contained in the output history. Discarded probes add no claims but keep their issues in `H`.
  - **C5.**
    - On retention, the only new `e` claim is the Gate's own, by E-ORIGIN, and it is in `H′`.
    - Body-child seeding adds the issued parent contract's claim, also in `H′`.
    - The body is Gate-flat, so the configurations reached inside it add no `e` claim.
    - Every other branch of the rule leaves `K` unchanged.

  This proves both clauses, including origin coverage for retained and body-seeded evaluation claims. □

**Example.** `OrderedChoice(Gate(g,…)[NO], Empty)` reaches both `(K₀, ∅, before g)` and `(K₀, {e_g}, after g)`. HLC holds at each, since `Claims_e(K₀) ∩ Avail_F = ∅`, and the two configurations are distinct derivations. This is exactly why the induction is over configurations rather than ledgers.

**Scope.** HLC describes configurations a lawful traversal can reach, and the proof-only history of that traversal. It does not assert that an arbitrary `LedgerCoherent_F(K)` has this provenance, and it does not assert that `fold_lift` records `H`. For Parallel it is relative to the chosen valid `SQ`. It does not claim that different losing-candidate schedules yield equal histories.

## 3. Parallel-free two-sided history pairing

**HLC-π (two-sided invariant of AV; Parallel-free).** Let two procedures be aligned at corresponding reachable configurations `(K_L, H_L, p)` and `(K_fold, H_fold, p)` of a **Parallel-free** root. Their ledgers are related by AV's map `κ` (invariant (ii)) and their histories by `π` (invariant (iii)). Define:

```text
D := H_L ∩ Claims_e(K_L)
```

The invariant is:

```text
(π1)  π|_D = κ|_D
(π2)  κ(D) = H_fold ∩ Claims_e(K_fold)
```

- Both maps are restricted to the same domain `D`, the current-call issues that are still claimed.
- Claims in `K_L` outside `H_L` are earlier-call claims. By HLC(b) they lie outside `Avail_F`, and they remain governed by `κ` alone.
- Issues in `H_L` outside `Claims_e(K_L)` (discarded probes, or issues whose ledger was not retained) are governed by `π` alone.

*Preservation along AV's aligned traversal.*

| Step | Effect on the invariant |
|---|---|
| Root | `H = ∅`, so `D = ∅`. Trivial. Both roots satisfy ENTRY-PROV (C0). |
| Atom; Sequence | No `e` claim and no issue is added, so `D`, `π` and `κ` on `D` are unchanged. |
| Gate, preparation fails | Nothing issued and nothing claimed. Unchanged. |
| Gate issued, then discarded | `π` gains the pair `(e_L, e_fold)`. Neither ledger gains the claim (GATE-RETAIN), so `D` is unchanged and (π1)–(π2) still hold. |
| Gate issued and retained | `π` gains `(e_L, e_fold)`. By RED-Seq both ledgers gain the claim. AV's ledger correspondence pairs the two retained contract roots by structural origin, so `κ` gains the same pair. `D` grows by `e_L`, (π1) holds by construction, and (π2) holds because `e_fold` is now in both `H_fold` and `Claims_e(K_fold)`. |
| Ordered Choice | The two procedures visit the same branches (invariant (i)), from corresponding incoming ledgers. **Map update:** `κ_out = κ_in ⊔ Δκ_selected`. The incoming map is kept, and only the selected branch's compatible new claims are added; each losing branch's *candidate* map is discarded, never `κ_in`. **History update:** `π_out` extends `π_in` by the pairs of **every** actual issue in **every** visited probe, discarded ones included. **Recompute** `D_out := H_L,out ∩ Claims_e(K_L,out)`. (π1) holds on `D_out`: on `D_in` by hypothesis; on selected-branch retained issues because `Δκ_selected` and the extension of `π` pair the same retained contract roots by structural origin. Discarded issues are in `H` but not in `K_out`, so they lie outside `D_out`. (π2) follows symmetrically. |

AV is Parallel-free, so its HLC-π proof has **no Parallel case**. A two-sided Parallel version would also need comparison of valid query-evaluation schedules, issue maps and selected-family merges. That remains held under the Gate-bearing Parallel and query-schedule obligations, which remain open. Unary HLC applies to Parallel under one chosen valid `SQ`.

HLC-π is therefore a maintained part of AV's induction invariant, not a consequence of ACC alone.

## 4. Local Gate-name eligibility (SNE-G-ELIG)

**Lemma SNE-G-ELIG (local name eligibility; source-relative proof).**

Fix `F` satisfying ENTRY, its episode `η`, and a reachable configuration `(K, H, p [,SQ]) ∈ Reach_F` whose position `p` is a Gate preparation of the current Core. So `K` is that Gate's incoming probe ledger and not an unissued preparation snapshot, and `H` is the actual issued history there. Under the source and root-entry premises stated in §1:

1. The evaluation names the preparation may designate are exactly `Avail_F(GateEvaluationId[η]) ∖ (Claims_e(K) ∪ H)`, which by HLC equals `Avail_F(GateEvaluationId[η]) ∖ H`.
2. The plan names it may designate are exactly `Avail_F(BoundaryTxnPlanId) ∖ Claims_b(K)`.
3. Neither set depends on the Gate's structural position, `GateKey`, `Xfer(g)`, authority profiles, verdict, body, record blueprint, or on which particular names earlier preparations designated, except through `K` and `H`.
4. The preparation is name-feasible exactly when both sets are nonempty. The two sorts do not interact.
5. **Release.** Terminal discard releases the discarded probe’s staged claim on `b` ([Staged Admission Ledger](staged-admission-ledger.md) §4). That claim no longer excludes `b`. At each later preparation apply (2) to its own incoming ledger. A new claim on the same name excludes it in every ledger containing that claim. Release does not rename the original prepared contract. An issued `e` remains excluded throughout the episode ([ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) §9).

The sets are relative to **this Gate's own incoming probe ledger**. They assert nothing about the joint compatibility of concurrently live sibling issues, which are open complete-family questions. Eligibility does not license rewriting an already issued contract (Parallel Query Evaluation Schedule §4.2).

*Proof.*
- **(1) and (2).**
  - By ε-SORT and b-SORT, `e` and `b` are drawn from their sorts. Within one call, `η` is the same for every Gate (Complete Admission Frame §13), including the distinct copies made by Repeat desugaring.
  - By SORT, the frame's unavailable set and supply are given per sort, with no structural-position index.
  - By CLAIM, staged exclusion is per name; by EXCL, issued exclusion is per name.
  - SPELL makes every member of the resulting set designatable by some valid procedure, and none outside it is.
  - Complete Admission Frame §8 distinguishes the canonical fold's chosen representative from the name-eligibility set open to any otherwise ETC-valid procedure; the eligibility proof relies on that distinction.
- **(3).**
  - *Derived values.* `b` and `e` are not supplied values of any other family. Every identity that appears to depend on `b` is a structural key under KV: `RecordPlanRef(b,j)`, `(b,TransferSlotId(s),DeliveryId)`, `(b,TransferSlotId(s),k,i,CapId)`, and the crossing-name key `b`. Each such key's supplied value is its own claim, formed after YES and judged by [Boundary Transaction Envelope](boundary-transaction-envelope.md) §10.4 PID-DISJ in *its own* sort. By DISJ-SORT it cannot restrict the choice of `b`.
  - *Pre-query reads.* No pre-query decision reads the spelling (NS-P), and the query value does not contain it (NS-Q).
  - *Body.* The body is Gate-flat, so no contained Atom prepares an `e` or `b`.
- **(4).** Canonical Lifting Fold §7.1's final preparation item requires both names. Gate Evaluation Occurrence §5 makes `{b}` the complete prepared planned-name family. The sorts are disjoint (DISJ-SORT).
- **(5).** Discard removes the tentative claim under Staged Admission Ledger §4. Rule C3 restores the saved ledger after a failed Choice arm. Rules C2 and C5 carry a later retained Gate’s claim forward in Sequence. Thus release concerns the discarded claim, while (2) tests the current ledger. Rule C5 adds each issued evaluation name to `H`, and rollback does not remove it. □

## 5. Transport is a separate proposition

**SNE-G-TRANSPORT (conditional consequence; not part of ELIG and not proved here).**

If two traversals differ only in which eligible names they designated at corresponding preparations, then their corresponding later results differ only by an allowed typed renaming. Every `b`-indexed key and reference, and every provenance and incidence relation, is preserved.

This is **not** established by Typed Admission Equivalence §4, which defines which results may count as equivalent but does not prove that downstream decisions respect it. Its owners are:
- the Canonical Lifting Fold §3 Atom reader-transport lemma ;
- the transaction-domain case of domain-indexed Fold Fresh-Name Equivariance;
- the source-closure, G1/G2 and record-plan transport of Gate Transaction Determinacy §4.

It asserts nothing about equality of raw query history or policy observations. SNE-G-ELIG does not depend on it. Using TRANSPORT inside the ELIG proof would make that proof circular, since Fold Fresh-Name Equivariance consumes ELIG through Gate Transaction Determinacy §2.

## 6. Parallel-free AV corollaries

**ELIG ⇒ UNIF-e.** Clause (1) is the UNIF-e statement, so UNIF-e becomes a derived fact of B.1.

**ELIG + HLC-π ⇒ B-ELIG and agreement of the `e` decision, in AV's Parallel-free domain.** At each aligned Gate preparation:

| Step | Argument |
|---|---|
| `e` | Both configurations lie in `Reach_F`, so HLC(b) gives `E_i = Avail_F ∖ H_{Lᵢ}`. HLC(a) on both sides and `\|H_{L₁}\| = \|H_{L₂}\|` (invariant (iii)) make the two sets equinumerous, so both prepare or neither does. |
| `b` | `B_i = Avail_F(BoundaryTxnPlanId) ∖ Claims_b(K_{Lᵢ})`. AV's invariant (ii) is ACC, which states exactly that the per-sort **eligible remainders** of corresponding ledgers are equinumerous: `\|Avail_F(BoundaryTxnPlanId) ∖ Claims_b(K_{L₁})\| = \|Avail_F(BoundaryTxnPlanId) ∖ Claims_b(K_{L₂})\|`. This is cited directly. It needs no premise that every carried `b` claim lies inside `Avail_F`: entry-established claims on unavailable names keep their input-map relation and do not enter the count. |
| Lifetimes | A Parallel-free traversal contains only three `b` states: retained (claimed), terminally released (removed by discard), and live-pending for the Gate's own body probe, which contains no other preparation. The cited, live but unretained sibling state does not arise. |

AV therefore needs **neither UNIF-e nor B-ELIG as hypotheses**. It needs ELIG and HLC on `Reach_F`, ENTRY-PROV among its root-input premises, the ACC eligible-remainder form of invariant (ii), and the Parallel-free HLC-π as part of invariant (iii), together with its existing reader-transport, Atomic Admission Determinacy and Fold Fresh-Name Equivariance steps for every non-name decision. Those steps are where SNE-G-TRANSPORT's subject matter is actually discharged, inside AV's own induction, so AV does not cite TRANSPORT as a lemma.

**Effective decision for these two sorts.** Preparation needs only nonemptiness of two sets formed from a declared supply minus finite sets. The effective name-feasibility decider of [Lifting Termination and Decidability](lifting-termination-and-decidability.md) §1 settles it:
- for an explicitly finite supply, by a finite test;
- for an effectively enumerated `ω` supply, always yes.

No extra general joint-matching decision procedure is inferred for other identifier sorts.

**Boundary examples.**
- **J1:** `Choice(g₁[NO], g₂[YES])` with `b ∈ {b₀}`. `g₁` issues with `b₀`; the discard releases `b₀` (ELIG 5); `g₂` prepares `b₀` again with a distinct `e`. The same holds on both sides. Now take this Choice as the first child of a Sequence followed by a third Gate. If `g₂` fully admits and the Choice result is retained, the third Gate receives a ledger claiming `b₀` through `g₂`. Even with a third eligible evaluation name, no plan name remains for that preparation.
- **H1:** with a single `e`, `H = {e₀}` after `g₁`, so `E = ∅` and `g₂` is `NotPrepared` on both sides.
- **Incoherent history example:** with `Avail={e₀,e₁}`, `Claims_e(K)={e₀}`, `H_L={e₀}` and `H_fold={e₁}`, the second side violates HLC; equal history size alone would not establish preparation agreement.

## 7. Conditional Gate-free generalization

**Conditional theorem (SNE-GF).** Fix a complete Gate-free semantic branch
family in a lawful ordinary or Gate-flat transaction-local staged input, with
its retained ordinary introducing origins, established identities, and all
other structural descriptors fixed. Assume CENSUS-EX, SUB-CONSTR, and the
common-palette name-side condition below. Assume also that the remaining
reader and joint eligibility predicates transport under coherent substitutions,
with no hidden name-dependent restrictions. For each sort `σ`, write
`D_σ` for the distinct new origins of that sort (references are not further
origins) and `A_σ` for the actual common eligible palette after fixed
exclusions and incoming claims. In the lawful frame/ledger scope this is
`Avail_F(σ) ∖ Claims_σ(K)`, disjoint from the established identities of that
sort. The family has a compatible new-name assignment exactly when

```text
JOINT-ACC:  |D_σ| ≤ |A_σ|  for every σ.
```

**Source census (Layer K only).** The five Action-owned supplied-value
families of [Action Occurrence](action-occurrence.md) §5 are `ActionOccurrenceId`, Fresh-output
`ResourceId`, output `CapId`, projection `ObservationId` and local
`DeliveryId`. Preserve revisions are determined; `AuxRef`, reservation
references (§8), evidence-use references and dependent plan/reference keys
are derived. `Planned(ρ;τ_p,y)` reuses its producer identity. Count one new
origin per fresh draw, tagged by sort and exact introducing scope/role, even
when many dependent references use it. Gate-native draws, previously issued
names, and Layer E event identities are not new ordinary draws.

**CENSUS-EX (premise).** The identified ordinary contract draw families exhaust
its admitted fresh supplied values, with one draw at each declared introducing
position, and ordinary reservations have the stated structural reference.
A later additional family requires an explicit source extension and a census
recheck; no-orphan attribution alone does not establish exhaustiveness.

**COMMON-PALETTE (name-side premise).** Every new ordinary origin of a sort
uses the same `A_σ` as above, and the name-side admissibility requirement on
all new origins is precisely a sortwise injective assignment. This is not a
consequence of counting draw kinds or of equivariance under a restricted
symmetry of a nonuniform name palette.

**SUB-CONSTR (premise).** All finite ordinary input/output-slot structural
constraints are invariant under every coherent pairing of eligible ordinary
fresh representatives at matching origins, including transport of previously
established names. The pairing is determined before the tested constraints
are evaluated. The ordinary premise does not include Gate transfer-slot
`binding_constraints`. Transport of other declared reader and joint predicates
remains independently owed; a symmetry of a restricted subset of names is
not enough.

**Proof.** Necessity is restriction of any complete assignment to each finite
`D_σ`. For sufficiency, select `|D_σ|` distinct elements of each `A_σ` and
assign them to its distinct origins. Established names are disjoint from
these assignments, distinct sorts are typed separately, and every dependent
reference is interpreted by the same origin assignment. The common-palette
and SUB-CONSTR premises, together with transport of the other predicates,
ensure that the name assignment can be incorporated coherently into the fixed
family; if a non-name predicate fails the family is not feasible. On two
corresponding lawful inputs the fixed family descriptors give equal origin
counts and ACC gives equal eligible capacities. Consequently existence of a
joint name assignment is equivalent on both sides. This is the uniform/free
name case of the two-sided `XCOMP_GF^corr` obligation in Parallel Bundle
Determinacy §3, not a proof of all the other feasibility predicates or of a
terminating complete-family solver. □

**Corollary SNE-GF-ORD (current-Core ordinary Atoms).** Under the ordinary
Action-owned contract clauses of [Action Occurrence](action-occurrence.md) §§5–6, 8, the
CENSUS-EX premise is discharged. Require COMMON-PALETTE separately for the family, including every applicable output-token allocation policy. The ordinary
slot-constraint transport law of [ActionSpec Semantic Contract](actionspec-semantic-contract.md) §7
discharges SUB-CONSTR. Thus SNE-GF applies to the stated complete Gate-free
family domain under its remaining reader/joint-predicate transport and
lawful-frame/ledger premises. Fixed incoming Gate-owned claims, if the input
is a formed `TxnIn_g`, remain established and excluded; this does not supply
joint assignment or issue-history laws for a Gate-bearing family.

**Within-frame agreement (narrower, not a substitute).** For one fixed proposal
in the scope of [Admission Determinism](admission-determinism.md), two valid runs differing only by
a lawful choice of representative after semantic selection is fixed
([Complete Admission Frame](complete-admission-frame.md) §8) agree on the admit/refuse class and on
contracts up to typed renaming. The assertion quantifies over valid runs, not
all collision-free substitutions. The common-palette hypothesis and ordinary-slot law
above supply the name-side freedom used by the corollary.

**Disposition.** The abstract theorem retains the three separate premises
above and transport of remaining joint predicates. The corollary discharges
the census and ordinary-slot transport only. Outside it, the
nonuniform joint-matching route and the terminating feasibility/selection
decider of Parallel Bundle Determinacy §3 remain separate. No Gate-bearing
Parallel compatibility or full episode-issue theorem follows. The finite
name-count argument is not a procedure enumerating arbitrary infinite
nonuniform palettes.

## 8. Non-claims

- SNE-G-ELIG gives local availability and eligibility only, not full source/policy equivariance or a multi-Gate canonical-fold issuance algorithm.
- A provenance-carrying root `OrdIn(F,K₀)` requires independently owed ENTRY-PROV.
- Corollary SNE-GF-ORD gives the uniform/free name-side case of `XCOMP_GF^corr` when COMMON-PALETTE and its other stated hypotheses have been verified. The ordinary reservation reference settles Action-owned reservations only. No assumption of actual complete-family formation, non-name feasibility or procedure existence follows from the name counts.
- Gate-bearing Parallel, PLAN-SET, query-schedule comparability, full QIFC, and rebasing of issued `b` are outside this result.

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Admission Determinism](admission-determinism.md) · [Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Complete Admission Frame](complete-admission-frame.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Gate Non-Success and Non-Commitment](gate-non-success-and-non-commitment.md) · [Logical Gate Query Occurrence](logical-gate-query-occurrence.md) · [Pattern Carrier Reference](pattern-carrier-reference.md) · [Staged Admission Ledger](staged-admission-ledger.md) · [Typed Admission Equivalence](typed-admission-equivalence.md)

**Used as a prerequisite by**

[Admission Implementation Substitutability](admission-implementation-substitutability.md) · [Fold Canonicity](fold-canonicity.md) · [Gate Transaction Determinacy](gate-transaction-determinacy.md) · [Parallel Bundle Determinacy](parallel-bundle-determinacy.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
