[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Fold Canonicity

## 1. Statement

**Tier-indexed statement (source-relative; held domains are not certified).** Let `P` be a finite surface Pattern with no `FutureOutputRef`. Assume:
- the S29 transaction-frame successors;
- forward Gate direction;
- the terminating name-feasibility decider;
- the episode-entry condition of Complete Admission Frame §13;
- the ETC-Valid Admission Procedure §9 issued-name exclusion and visitation clauses.

| Tier | Domain | Result | Further conditions |
|---|---|---|---|
| **0a** | Parallel-free; at most one Gate position | FC-EQ, CFC-R, CFC-Q (Proposition Q0) | FC-EQ: reached allocation comparison below; CFC-R/Q0 retain their own construction premises |
| **0b-L** | Parallel-free | any two ETC-valid procedures agree (Lemma AV) | lawful ENTRY-PROV, reachable history configurations, HLC/HLC-π, SNE-G-ELIG and ACC eligible-remainder transport; no standalone UNIF-e/B-ELIG hypotheses |
| **0b-F** | Parallel-free, several Gate positions | FC-EQ against `fold_lift` conditional on separately established canonical conformance | lawful in-call evaluation-name designation in CLF §7.1 (DESIG); the retained-`e` claim (SAL §1.1) where `RG ≥ 2` |
| **1-GF** | **Every** Parallel node has Gate-free branches only; at least one Parallel occurs | FC-EQ, CFC-R **conditionally** | Tier 0b-F's non-Parallel prerequisites where applicable; XCOMP_GF for each Gate-free complete family and effective joint feasibility |
| **1-G** | **Every** Parallel node has **at most one** Gate-bearing branch, and **some** Parallel node has exactly one | FC-EQ, CFC-R **conditionally** | Applicable Tier 0b-F non-Parallel prerequisites; XCOMP_GF at wholly Gate-free Parallel nodes; XCOMP_G at Gate-bearing nodes. **Not** the incompatible literal 1-GF-domain hypothesis. |
| **2** | Unrestricted current Core | **CFC-R and FC-EQ held** | Requires full lawful issuance and selected-family construction, **PLAN-SET** candidate-domain semantics, XCOMP_G and corresponding effective complete-family solver adequacy; collision exclusion alone does not prove canonical completeness or least-family selection. |

**Comparison-specific qualification, all positive tiers.** FC-EQ and AV use the source-local CLF §3 allocation comparison and FFNE §2 at every relevant reached input, including actual retained successor compatibility, and the applicable joint-family and Gate post-body formation premises. The comparison applies to actual choices of the procedures, not merely existence of a matched alternative. Gate preparation and history witnesses do not discharge ordinary allocation compatibility. These conditions qualify procedural agreement, not the separate CFC-R construction of one lawful canonical fold or Q0 instrumentation of its actual run; those retain their own effective formation, selection and issuance premises. No held tier is advanced.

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

In the strengthened Gate fold proposed by S28, the Gate case uses the exact
formed ViewSpec, item key G1, and typed source/record check G2 before
retention. The S28 G1/G2 obligations remain in force for procedures obeying those strengthened rules; the **fold theorem domain is now tiered**, so the earlier unrestricted statement is superseded; the Gate induction step is conditional on
the S28 `Gate Transaction Determinacy` construction and the **explicit
S29 frame-function hypothesis** in GTD §1. The S27 injective record-member
reference is now defined in Boundary Transaction Envelope §10.0. Accordingly
the S28 Gate source checks are necessary but are **not alone sufficient** for the current general theorem. The Tier 0a proof additionally requires exact two-locus construction, lawful one-position name preparation, and the bounded conformance owners; larger tiers require their separately listed history and family witnesses. No general unrestricted fold proof is asserted.
The source-defined query-history disposition is part of the strengthened
judgment and can differ from its predecessor when a new G2 rejection occurs.

## 2. Proof

> **Proof**
> [Canonical Fold Conformance](canonical-fold-conformance.md) establishes that the reference fold itself is
> ETC-valid.
>
> Bounded Repeat is first reduced by [Bounded Repeat Desugaring](bounded-repeat-desugaring.md) to a finite
> core Pattern with stable copy positions. By [Pattern Structural Finiteness](pattern-structural-finiteness.md),
> structural induction is well-founded.
>
> **Empty.** Empty neutrality fixes the unique result.
>
> **Atom.** Apply [Atomic Admission Determinacy](atomic-admission-determinacy.md).
>
> **Sequence.** Apply the induction hypotheses to the children, then
> [Sequential Prefix Determinacy](sequential-prefix-determinacy.md).
>
> **Parallel (conditional higher-tier case only).** When the theorem's domain permits a Parallel constructor, apply the appropriate induction hypotheses to branches and the matching complete-family witness from [Parallel Bundle Determinacy](parallel-bundle-determinacy.md): `XCOMP_GF` for a Gate-free family or `XCOMP_G` where Gate-bearing. Neither a collision check nor a local `b` exclusion by itself proves canonical completeness of the candidate set or the least-family rule. Tier 0a and Tier 0b-L contain no Parallel case.
>
> **Ordered Choice.** Apply the induction hypotheses to all branches, then
> [Ordered Choice Determinacy](ordered-choice-determinacy.md).
>
> **Gate (tier-conditioned).** Each procedure must build its own frame from its exact prepared `(e,b)` contract. The input map extends by paired Gate-origin names, and GTD §2 compares the corresponding `TxnIn_g` bodies. At Tier 0a the preparation is the only reached Gate position. At larger Parallel-free tiers, AV uses SNE-G-ELIG, HLC/HLC-π and ACC on lawful reachable histories; a canonical comparison additionally needs proved multi-Gate designation. No AV argument applies to a Pattern containing Parallel. After lawful body correspondence, GTD closes the Gate under source-specific S28 source and item checks.
>
> In every case, [Exact Residual Uniqueness](exact-residual-uniqueness.md) fixes the same residual once the
> admitted structure is fixed. Every continuation across isomorphic child
> ledgers and transaction-local frames is discharged by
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



Since S29 the statement is additionally relative to:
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

**Lemma AV (lawful agreement; narrow SNE/HLC successor).**

**Statement (AV).** Let `P` be Parallel-free. Let `L₁,L₂` be ETC-valid procedures satisfying VIS and EXCL, with lawful root `OrdIn(F,K₀)` satisfying ENTRY and **ENTRY-PROV**. Suppose their aligned traversal satisfies the source-owned reader/transport hypotheses, the reachable-configuration/HLC and **SNE-G-ELIG** premises, ACC's corresponding eligible-name remainder, and the maintained HLC-π history/ledger invariant. Then `L₁(P;F,K₀) ≃_K L₂(P;F,K₀)`. There is no uniform lower bound on `e` or `b` supply. The local pre-query `e,b` name-feasibility agreement follows from SNE-G-ELIG, HLC and ACC, not independent UNIF-e/B-ELIG assumptions. The maintained source reader/transport hypotheses include the ordinary allocation comparison and actual retained-successor compatibility of FFNE §2, and GTD §4.1 post-body formation.

This is a result **between two lawful procedures**, not a certification that the ordinary `fold_lift` implements multi-Gate issued-name designation. The caller's ENTRY producer and any cross-call proof remain separate.

**Proof-only history.** For each procedure `L`, let `H_L` be the finite set of `GateEvaluationId` names `L` has **issued** so far in this call, including issues whose probes were later discarded. `H_L` is a logical proof witness. It is **not** a fourth fold component, a retained result, or a new ledger field. Write `A_e[η]` for the names of sort `GateEvaluationId[η]` that are eligible at the root `FreshNameState`. By ENTRY, this already excludes names issued earlier in the episode.

**Proof.** By induction on the aligned Parallel-free constructor traversal. The invariant includes the same visited source positions, corresponding retained ledgers `κ`, issued histories paired by structural origin `π`, and the exact domain-corrected HLC-π restriction on current-call issued names still claimed. `SNE-G-ELIG` plus HLC gives equal feasibility of `e` from eligible remainders after spent issues. ACC's per-sort **eligible remainder** gives equal `b` feasibility without assuming that incoming claims all lie within the current available set. Atom reads and publication are transported by the CLF §3 lemma and AAD; Sequence threads only retained compatible extensions; Ordered Choice preserves `κ_in`, selects the same admitting branch and extends it only by `Δκ_selected`, while `π` keeps issues from every visited branch. At each Gate, the common query excludes fresh spelling, the pair `(e,b)` forms corresponding `TxnIn_g` inputs, and GTD plus domain-indexed FFNE transports the complete body and closure. No Parallel case is invoked. The proof never infers lawfulness of a multi-Gate canonical fold from comparing two procedures that are already lawful. □

**Held boundary.** General issued-name designation for `fold_lift`, the cross-call ENTRY producer, and comparisons containing Parallel are not consequences of AV.

---

**Declared prerequisites**

[Atomic Admission Determinacy](atomic-admission-determinacy.md) · [Bounded Repeat Desugaring](bounded-repeat-desugaring.md) · [Canonical Fold Conformance](canonical-fold-conformance.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Exact Residual Uniqueness](exact-residual-uniqueness.md) · [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) · [Gate Transaction Determinacy](gate-transaction-determinacy.md) · [Ordered Choice Determinacy](ordered-choice-determinacy.md) · [Parallel Bundle Determinacy](parallel-bundle-determinacy.md) · [Pattern Structural Finiteness](pattern-structural-finiteness.md) · [Positive Evidence Stability](positive-evidence-stability.md) · [Sequential Prefix Determinacy](sequential-prefix-determinacy.md) · [Sortwise Fresh-Name Eligibility](sortwise-fresh-name-eligibility.md) · [Typed Admission Equivalence](typed-admission-equivalence.md)

**Used as a prerequisite by**

[Admission Implementation Substitutability](admission-implementation-substitutability.md) · [Evaluator Erasure at Layer K](evaluator-erasure-at-layer-k.md) · [Execution Theory Boundary](execution-theory-boundary.md) · [Frozen-Episode Staged Protocol Soundness](frozen-episode-staged-protocol-soundness.md) · [Prospective Fold Canonicity](prospective-fold-canonicity.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
