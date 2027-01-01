[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Fold Canonicity

## 1. Statement

**Tier-indexed statement (source-relative; held domains are not certified).** Let `P` be a finite surface Pattern with no `FutureOutputRef`. Assume:
- the two-locus Gate transaction frame of Complete Admission Frame §10 and the static body rule of Pattern Grammar §7;
- forward Gate direction;
- the terminating name-feasibility decider;
- the episode-entry condition of Complete Admission Frame §13;
- the ETC-Valid Admission Procedure §9 issued-name exclusion and visitation clauses.

| Tier | Domain | Result | Further conditions |
|---|---|---|---|
| **0a** | Parallel-free after desugaring, with at most one static Gate position in the desugared Pattern | FC-EQ, CFC-R, CFC-Q (Proposition Q0) | FC-EQ: reached allocation comparison below; CFC-R/Q0 retain their own construction premises |
| **0b-L** | Parallel-free | any two ETC-valid procedures agree (Lemma AV) | lawful ENTRY-PROV, reachable history configurations, HLC/HLC-π, SNE-G-ELIG and ACC eligible-remainder transport; no standalone UNIF-e/B-ELIG hypotheses |
| **0b-F** | Parallel-free, several Gate positions | FC-EQ against `fold_lift` conditional on separately established canonical conformance | lawful in-call evaluation-name designation in Canonical Lifting Fold §7.1 (DESIG); the retained-`e` claim (Staged Admission Ledger §1.1) where `RG ≥ 2`. For the two actual traversals discharge (N) by the §7 prefix induction under its history and eligibility conditions, as below |
| **1-GF** | **Every** Parallel node has Gate-free branches only; at least one Parallel occurs | FC-EQ, CFC-R **conditionally** | Tier 0b-F's non-Parallel prerequisites where applicable; XCOMP_GF for each Gate-free complete family and effective joint feasibility. Gate-free Parallel preserves issued histories. Supply the continuation invariant below. Require (N) at each compared preparation |
| **1-G** | **Every** Parallel node has **at most one** Gate-bearing branch, and **some** Parallel node has exactly one | FC-EQ, CFC-R **conditionally** | Applicable Tier 0b-F non-Parallel prerequisites; XCOMP_GF at wholly Gate-free Parallel nodes; XCOMP_G at Gate-bearing nodes. Also require (N) and the history and family conditions below. The 1-GF domain restriction does not apply. |
| **2** | Unrestricted current Core | **CFC-R and FC-EQ held** | Comparison would also require (N) and the history and family conditions below. Requires full lawful issuance and selected-family construction, **PLAN-SET** candidate-domain semantics, XCOMP_G and corresponding effective complete-family solver adequacy; collision exclusion alone does not prove canonical completeness or least-family selection. |

**(N) Evaluation-name agreement for procedural comparison.** At each paired Gate preparation required by the comparison, the two eligible evaluation-name sets after claims and earlier issues are either both empty or both nonempty. Establish this on corresponding reachable prefixes independently of the result being proved. Include preparations reached after a discarded probe or a retained child. This condition alone does not pair unaligned Parallel explorations. The relevant family witnesses must account for their actual spending wherever it affects formation, exclusions, selection or a continuation. Equal retained ledgers and a joint assignment for a winning family alone do not imply (N).

**Parallel-free discharge of (N).** In §7, compare the actual traversals from the same lawful root. At Tier 0b-F this argument applies to the canonical side only with independently established canonical conformance and lawful designation. Use the reachable configurations, history invariants and eligibility conditions of §7. At each reached pair of Gate preparations, HLC and [Sortwise Fresh-Name Eligibility](sortwise-fresh-name-eligibility.md) §§4, 6 reduce the eligible evaluation names on each side to the common available supply minus that side's earlier issues in this call. The incoming history bijection gives equal finite issue counts. For a finite supply the remainders therefore have equal cardinality, and an infinite supply leaves both remainders nonempty. This establishes (N) before the current issue decision.

For those paired preparations this discharges the evaluation-name premise of [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) §2 wherever invoked. Justify auxiliary comparisons separately under §1.1. All other comparison premises remain in force, including those for plan names, readers, actual allocations and continuations. The Parallel tiers retain their own requirements for (N).

**History and family conditions.** Preserve the applicable issued-history correspondence at each continuation. In 1-GF, require its preservation through the selected merge or restoration at Gate-free Parallel, including the correspondence of prior issued names still claimed. No new issues or evaluation claims arise there. A lawful merge or restoration preserving inherited claims leaves their correspondence unchanged. This extension is a premise beyond the Parallel-free proof of AV. In 1-G, require independent Gate-bearing family comparison including the actual allocated inputs, corresponding complete feasible families, order, compatible selected realizations and actual successor closure. Where Gate Transaction Determinacy §2 is invoked, require its full fixed-input comparison and origin-preserving history bijection, including discarded issues. Condition (N) alone does not supply that bijection. These are conditional obligations. They do not construct a solver.

**Comparison-specific qualification, all positive tiers.** FC-EQ and AV use the source-local Canonical Lifting Fold §3 allocation comparison and Fold Fresh-Name Equivariance §2 at every relevant reached input, including actual retained successor compatibility, and the applicable joint-family and Gate post-body formation premises. The comparison applies to actual choices of the procedures, not merely existence of a matched alternative. Gate preparation and history witnesses do not discharge ordinary allocation compatibility. These conditions qualify procedural agreement, not the separate CFC-R construction of one lawful canonical fold or Q0 instrumentation of its actual run; those retain their own effective formation, selection and issuance premises. No held tier is advanced.

For every tier invoking a canonical result, supply the terminating frame of Lifting Termination and Decidability §1, including finite bounded resolution of every reached issue, and the applicable §2 result and uniqueness conditions. This requirement does not turn a comparison of two already valid procedures into canonical conformance.

Above Tier 0a, any use of canonical conformance requires a separate proof for that domain. The table lists obligations there. Canonical Fold Conformance supplies CFC-R and Q0 only at Tier 0a. Query-interaction canonicity beyond Tier 0a is not part of this theorem.



Let `L` be any [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md). For a finite surface Pattern `P` containing no `FutureOutputRef`, a lawful root `OrdIn(F,K₀)` satisfying the source prerequisites, and **only when the applicable tier above establishes canonical fold conformance and procedural agreement**:

```text
L(Desugar(P);F,K₀)
  ≃_K
fold_lift(Desugar(P);F,K₀).
```

Thus within a certified tier, the result is equivalent up to [Typed Admission Equivalence](typed-admission-equivalence.md). This theorem makes no unrestricted current-Core claim for held tiers.

### 1.1 Conditional Gate proof boundary

For corresponding rather than identical Gate inputs, require the fixed-input comparison at the procedure’s own input to be in the cited lemma’s domain, including lawful designation and its history witness. Transport its canonical side to the other actual input under Fold Fresh-Name Equivariance §2, including the Gate-preparation and successor premises. This auxiliary comparison requires independent justification and introduces no issue into either traversal.

The Gate case uses the exact formed ViewSpec, item key G1, and typed
source/record check G2 before retention. The Gate induction step uses
[Gate Transaction Determinacy](gate-transaction-determinacy.md) §§1–2 under its preparation, issued-history and
source hypotheses. In particular, the procedure must agree with the canonical
fold on the strict guarded body at the procedure's own Gate-body input. Each
procedure constructs its own transaction frame from its prepared contract. The
injective record-member reference is defined in Boundary Transaction Envelope
§10.0. The Gate source checks are necessary but **not alone sufficient** for this
theorem. The Tier 0a proof additionally requires exact two-locus construction,
lawful one-position name preparation, and the bounded conformance owners; larger
tiers require their separately listed history and family witnesses. No general
unrestricted fold proof is asserted. The source-defined query-history
disposition, including a G2 rejection, is part of the judgment.

## 2. Proof

> **Proof**
> For FC-EQ use [Canonical Fold Conformance](canonical-fold-conformance.md) at Tier 0a. Higher tiers require their own conformance proof. AV has the separate proof in §7. Induct on desugared syntax with the hypothesis quantified over corresponding reached ordinary inputs and lawful Gate-flat transaction inputs, including the inherited baseline, established map, each traversal's actual issue exclusions and the applicable comparison premises. Invoke it only where those premises hold.
>
> Bounded Repeat is first reduced by [Bounded Repeat Desugaring](bounded-repeat-desugaring.md) to a finite
> core Pattern with stable copy positions. By [Pattern Structural Finiteness](pattern-structural-finiteness.md),
> structural induction is well-founded.
>
> **Empty.** Empty neutrality fixes the unique result.
>
> **Atom.** Use [Atomic Admission Determinacy](atomic-admission-determinacy.md) at the procedure’s own lawful input. Transport the canonical Atom comparison to the corresponding input by [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) §4 under the stated reader, allocation and actual successor premises. Compose the maps on the established support.
>
> **Sequence.** Apply the child hypothesis at the initial pair and after each fully admitted pair using the actual retained prefix map and successor premises. Stop together on a nonempty residual. Apply [Sequential Prefix Determinacy](sequential-prefix-determinacy.md).
>
> **Parallel (conditional higher tiers).** Use the child comparisons required in actual allocated views. [Parallel Bundle Determinacy](parallel-bundle-determinacy.md) supplies the Gate-free comparison under its two-sided premises. Gate-bearing `XCOMP_G` and its history, selection and realization obligations are separate open premises. Use the applicable family comparison to transport exhaustion or the least feasible family and its coherent merge. Carry the resulting ledger correspondence and the actual histories into any continuation under the successor premises.
>
> **Ordered Choice.** Start with the first pair. The child hypothesis gives equal full-admission status and an extending map on success. On failure restore the saved ledger correspondence, retaining the actual exclusions on each side. Apply the history and allocation premises at the next reached pair. [Ordered Choice Determinacy](ordered-choice-determinacy.md) now applies without comparing unvisited arms.
>
> **Gate (tier-conditioned).** Each procedure must build its own frame from its exact prepared `(e,b)` contract. The input map extends by paired Gate-origin names, and Gate Transaction Determinacy §2 compares the corresponding `TxnIn_g` bodies. At Tier 0a the preparation is the only possible visit, so entry and corresponding eligibility settle (N). In the conditional Parallel tiers use the required history and family premises, including (N) for compared preparations and the full §1.1 bridge for any fixed-input comparison. At larger Parallel-free tiers, AV uses SNE-G-ELIG, HLC/HLC-π and ACC on lawful reachable histories; a canonical comparison additionally needs proved multi-Gate designation. No AV argument applies to a Pattern containing Parallel. After lawful body correspondence, Gate Transaction Determinacy closes the Gate under source-specific source and item checks.
>
> In every case, [Exact Residual Uniqueness](exact-residual-uniqueness.md) fixes the same residual once the
> admitted structure is fixed. At continuations use the independently supplied reached-input and history conditions with
> [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md), and compatible maps for the selected merged
> child scopes amalgamate by its §3 argument. Typed composition then yields one
> result isomorphism extending the fixed input identity.
>
> Hence equivalence holds on the declared tier and only under its stated source and lawful-issuance premises. □

## 3. Meaning

The theorem says:

```text
ETC-valid implementations may compute admission differently;
they may not give admission a different semantic result.
```

Permitted implementation freedom includes:

```text
search algorithm
memoization
symbolic versus concrete matching
parallel evaluation of independent probes
internal data structures
raw fresh-name spelling
```

provided the final Layer K result lies in the same typed equivalence class.

The theorem is deliberately close to conformance-by-construction: the
ETC-validity contract fixes the semantic choices, while this proof shows that
the remaining algorithmic freedom and fresh spelling cannot change the result.

## 4. Why the result is conditional

Canonicity is relative to the current ETC-validity contract, including:

```text
canonical aggregate matching
no-speculative-output Sequence semantics
all-or-nothing Parallel
left-biased transactional Choice
all-or-nothing Gate staging
exact residual syntax
```

Changing one of those doctrines defines a different admission semantics and
requires a new canonicity theorem.

The prospective Fresh–Borrow binding is such a change. Its theorem is
[Prospective Fold Canonicity](prospective-fold-canonicity.md), which reuses this proof's constructor cases and
replaces the Atom case.



The statement is additionally relative to:
- the two-locus Gate transaction frame and its static body domain;
- forward Gate direction;
- an effective name-feasibility decider;
- episode-entry exclusion of previously issued evaluation names;
- issued-name exclusion and in-order visitation in Gate preparation;
- where several Gate positions can be reached, a lawful evaluation-name designation in the canonical fold;
- for Parallel, restricted Gate-free name compatibility, and its Gate-bearing extension where a branch contains a Gate;
- where Gates can be co-retained, distinct retained evaluation identities;
- for Parallel families with several Gate-bearing branches, a declared reading of which plan spellings the candidate set ranges over (open).
## 5. Positive evidence is not a canonicity lever

The proof fixes the complete frame. It does not need a theorem that whole-Pattern
admission is monotone under evidence extension.

[Positive Evidence Stability](positive-evidence-stability.md) remains a local predicate law required of valid
admission. Ordered Choice can change selected branches when the evidence snapshot
changes without contradicting this theorem.

## 6. Layer boundary

Fold Canonicity is Layer K canonicity.

It does not prove:

```text
canonical FlowGraph realization
execution confluence
failure-trace equivalence
oracle soundness
obligation truth
internalizability
```

Those require downstream results over fixed Layer K outputs.


## 7. Parallel-free lawful-procedure agreement (AV; separate from fold conformance)

**Lemma AV (lawful agreement).**

**Statement (AV).** Let `P` be Parallel-free. Let `L₁,L₂` be ETC-valid procedures satisfying VIS and EXCL, with lawful root `OrdIn(F,K₀)` satisfying ENTRY and **ENTRY-PROV**. Suppose their aligned traversal satisfies the source-owned reader/transport hypotheses, the reachable-configuration/HLC and **SNE-G-ELIG** premises, ACC's corresponding eligible-name remainder, and the maintained HLC-π history/ledger invariant. Then `L₁(P;F,K₀) ≃_K L₂(P;F,K₀)`. There is no uniform lower bound on `e` or `b` supply. The local pre-query `e,b` name-feasibility agreement follows from SNE-G-ELIG, HLC and ACC, not independent UNIF-e/B-ELIG assumptions. The maintained source reader/transport hypotheses include the ordinary allocation comparison and actual retained-successor compatibility of Fold Fresh-Name Equivariance §2, and Gate Transaction Determinacy §4.1 post-body formation.

This is a result **between two lawful procedures**, not a certification that the ordinary `fold_lift` implements multi-Gate issued-name designation. The caller's ENTRY producer and any cross-call proof remain separate.

**Proof-only history.** For each procedure `L`, let `H_L` be the finite set of `GateEvaluationId` names `L` has **issued** so far in this call, including issues whose probes were later discarded. `H_L` is a logical proof witness. It is **not** a fourth fold component, a retained result, or a new ledger field. Write `A_e[η]` for the names of sort `GateEvaluationId[η]` that are eligible at the root `FreshNameState`. By ENTRY, this already excludes names issued earlier in the episode.

**Proof.** By induction on the aligned Parallel-free constructor traversal. The invariant includes the same visited source positions, corresponding retained ledgers `κ`, issued histories paired by structural origin `π`, and the exact domain-corrected HLC-π restriction on current-call issued names still claimed. At the root both current-call histories are empty. At each reached Gate use the incoming invariant to discharge (N) as in §1 before comparing the current issue decisions. Once the other pre-query decisions agree, both sides issue or both refrain from issuing. Only in the former case extend `π` by the fresh pair for this visit, keeping the extension through any subsequent discard. ACC's per-sort **eligible remainder** gives equal `b` feasibility without assuming that incoming claims all lie within the current available set. Atom reads and publication are transported by the Canonical Lifting Fold §3 lemma and Atomic Admission Determinacy; Sequence threads only retained compatible extensions; Ordered Choice preserves `κ_in`, selects the same admitting branch and extends it only by `Δκ_selected`, while `π` keeps issues from every visited branch. At each Gate, the common query excludes fresh spelling, the pair `(e,b)` forms corresponding `TxnIn_g` inputs, and Gate Transaction Determinacy plus domain-indexed Fold Fresh-Name Equivariance transports the complete body and closure. No Parallel case is invoked. The proof never infers lawfulness of a multi-Gate canonical fold from comparing two procedures that are already lawful. □

**Held boundary.** General issued-name designation for `fold_lift`, the cross-call ENTRY producer, and comparisons containing Parallel are not consequences of AV.

---

**Declared prerequisites**

[Atomic Admission Determinacy](atomic-admission-determinacy.md) · [Bounded Repeat Desugaring](bounded-repeat-desugaring.md) · [Canonical Fold Conformance](canonical-fold-conformance.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Exact Residual Uniqueness](exact-residual-uniqueness.md) · [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) · [Gate Transaction Determinacy](gate-transaction-determinacy.md) · [Ordered Choice Determinacy](ordered-choice-determinacy.md) · [Parallel Bundle Determinacy](parallel-bundle-determinacy.md) · [Pattern Structural Finiteness](pattern-structural-finiteness.md) · [Positive Evidence Stability](positive-evidence-stability.md) · [Sequential Prefix Determinacy](sequential-prefix-determinacy.md) · [Sortwise Fresh-Name Eligibility](sortwise-fresh-name-eligibility.md) · [Typed Admission Equivalence](typed-admission-equivalence.md)

**Used as a prerequisite by**

[Admission Implementation Substitutability](admission-implementation-substitutability.md) · [Evaluator Erasure at Layer K](evaluator-erasure-at-layer-k.md) · [Execution Theory Boundary](execution-theory-boundary.md) · [Frozen-Episode Staged Protocol Soundness](frozen-episode-staged-protocol-soundness.md) · [Prospective Fold Canonicity](prospective-fold-canonicity.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
