[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Canonical Fold Conformance

## 1. Statement — bounded conformance and held extensions

**CFC-R (lawful retained conformance, Tier 0a).** Let `P` be a finite desugared, well-formed **Parallel-free** current-Core Pattern with **at most one static Gate position**. `GP(P)` denotes the number of Gate positions in that desugared syntax, counting distinct Repeat copies. Fix a lawful root `OrdIn(F,K₀)` satisfying the episode-entry `FreshNameState` exclusion and the separately owed root-ledger ENTRY-PROV condition. Assume the directed Gate schema of Gate Schema §5 and Boundary Transfer Contract §2, exact two-locus `BuildTxnFrame`, one prepared `(e,b)` before query, staged Source/Claim/Authority checks and retained-Gate closure; the [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) §9 visitation/issued-name requirements; and the terminating-frame and local result conditions of [Lifting Termination and Decidability](lifting-termination-and-decidability.md) §§1–2, including effective complete formation and finite bounded resolution. Assume the applicable §2 transport and Admission Determinism hypotheses for uniqueness.

Under these exact hypotheses the canonical `fold_lift(P;F,K₀)` exists, is unique up to typed admission equivalence, and conforms to the applicable ETC-valid admission clauses for this **Tier 0a domain**, with a Gate-flat guarded body evaluated at `TxnIn_g`, without claiming a new committed crossing at Layer K. The one Gate-position bound makes issue non-reuse within the root call immediate; episode entry excludes earlier-call names. This is a source-relative construction, not an unrestricted current-Core theorem.

**Independent proof sketch (not derived from Fold Canonicity).** Termination is inherited from strict structural descent and all §1 local termination premises of Lifting Termination and Decidability. Empty, Atom, Sequence and Ordered Choice satisfy their source-owned validity clauses by structural induction. There is no Parallel constructor. At the only possible Gate position, pre-query validation includes both `e` and the exact `b`; the accepted body receives its own full two-locus transaction frame, while post-YES source closure, G1/G2 and envelope checks determine retained status. An unsuccessful Gate probe discards its tentative ledger changes and preserves in the proof-indexed query history any query it actually issued. Retained fresh `b` and evaluation claims are stage-valid under [Staged Admission Ledger](staged-admission-ledger.md). Thus all admitted result components and the exact residual satisfy the declared Tier 0a clauses. □

**Higher-tier obligations, not additional proved CFC-R statements.** When more than one Gate position is reachable, the native fold's lawful issuance of all `e` names (including discarded probes) requires a separately established multi-position designation and its caller/episode producer. For Gate-free Parallel, construction of one lawful fold requires the effective one-sided complete-family feasibility and selection contract (including a lawful realization of the selected family) of [Canonical Lifting Fold](canonical-lifting-fold.md) §5. The two-sided `XCOMP_GF^corr` witness from Parallel Bundle Determinacy belongs to the additional cross-procedure comparison. Neither a general higher-tier construction nor that comparison is proved here. With Gate-bearing Parallel, the joint `XCOMP_G` construction, valid issue scheduling, complete `Feas(P)`/least-family semantics, PLAN-SET and effective solver adequacy remain open. The syntactic upper bound `RG(P)` on simultaneously retained Gate contracts is **not** a feasibility guarantee. Staged retained-`e` claims (RED-Seq) do not themselves make discarded issues reusable or prove a general fold algorithm. These are held premises, not established extensions of the Tier 0a theorem.

## 2. What the theorem establishes

The theorem concerns admission, not execution or realization.

It proves that the fold publishes only:

```text
grounded occurrence and Gate contracts
lawful reservations and resource claims
collision-free planned names
exact constructor witnesses
exact residual syntax
```

It does not claim that a FlowGraph has already been produced or that any primary
effect has committed.

## 3. Proof

> **Proof**
> By [Pattern Structural Finiteness](pattern-structural-finiteness.md) and
> [Lifting Termination and Decidability](lifting-termination-and-decidability.md), the recursive fold and every finite
> constructor-local search terminate.
>
> We verify the validity clauses by structural induction on the desugared core
> Pattern.
>
> **Empty.** The fold returns `(KEmpty,Empty,K₀)` and allocates or reserves
> nothing. Empty neutrality and layer discipline hold.
>
> **Atom.** The Atom rule uses the complete local frame, verifies current
> resource and ownership bindings, solves the complete aggregate capability
> match canonically, evaluates every declared non-authority predicate, validates
> the planned effect shape and effective complete legal identity formation on that input, and publishes one complete occurrence contract only
> on success. A failed Atom retains no partial ledger delta. Thus grounded
> admission, staged linearity, determinism, residual exactness, and layer
> discipline hold.
>
> **Sequence.** The fold visits children left-to-right and threads the staged ledger.
> Earlier issues remain subject to episode-wide exclusion, even after discard. At the first nonempty residual it stops and retains the exact
> residual child followed by the unvisited suffix. No later child is inspected.
> Thus Sequence discipline, aggregate linearity, and exact residual semantics
> hold.
>
> **Parallel (conditional only).** Every branch is probed from the same snapshot, and retention requires a complete compatible family. The claim that the fold searches an adequate **complete feasible candidate set** and selects its canonical least member is valid only under the tier's explicit `XCOMP_GF` or `XCOMP_G`, `PLAN-SET` where necessary, and effective solver/designation premises. Mere exclusion of issued-family collisions does not establish existence, completeness or canonicity of such a selection. This case is absent from Tier 0a.
>
> **Ordered Choice.** Reached branches are probed against the same snapshot in source
> order, through the least fully admitting branch or exhaustion. The fold retains the least fully admitting branch and discards every
> other reached probe. If none fully admits, it returns the original Choice and unchanged
> ledger. Thus priority, determinism, and residual exactness hold.
>
> **Gate (Tier 0a or under the stated higher-tier premises).** The fold validates the exact presenting-side source, earlier resource claims and feasible `(e,b)` before query. Following YES and provisional acceptance it forms `BuildTxnFrame` on that same accepted prepared contract and probes the Gate-flat body at `TxnIn_g`. G1/G2 and envelope closure validate the eventual `BoundaryTxnPlan(b)` after the body. No committed crossing is published by K; failures discard provisional ledger state but never undo an issued query event. Non-reuse of `e` across multiple reached Gate positions is an additional canonical-designation premise beyond Tier 0a.
>
> Bounded Repeat has already desugared into a finite Sequence of structurally
> distinct copies, so no additional semantic case is required.
>
> Within the certified tier, the fold uses only the declared frame, constrained name feasibility and the source-owned canonical semantic choice. [Admission Determinism](admission-determinism.md) supplies local selection uniqueness. Effective source-compliant formation and the applicable tier's own family and issuance premises establish the validity of this actual fold. Cross-procedure continuation agreement is the distinct FC-EQ result with its own comparison premises; it is not inferred by this proof. It is not a blanket proof of general Parallel fold canonicity. Local positive predicates inherit
> [Positive Evidence Stability](positive-evidence-stability.md) without implying whole-Pattern monotonicity.
>
> Hence every ETC-validity clause claimed in the applicable tier holds, under that tier’s stated prerequisites. □

### 3.1 Reference-fold clause (source-relative)

The canonical fold's Gate case applies the existing pre-query source-binding
validation, then post-YES closure, the formed `GateDeliverySupport` key, G1
and G2 (which includes the `TransferSourceSupport_F` permission), then the
existing envelope rejection/retention rule. A reference implementation that
omits G2 does not conform to this source-relative strengthened admission judgment.
The amendment is to semantic conformance, not a claim that the currently
released Rust implementation already enforces it.

## 4. Grounding consequences

Every retained Action contract is grounded in:

```text
one source Atom position
committed current input occurrences
valid local ownership
one complete canonical capability assignment
fixed evidence and policy snapshots
one collision-free planned identity family
```

Every retained Gate plan is grounded in the corresponding two-sided local
matches, fixed query input and snapshot, accepted bounded verdict, exact transfer
binding, and completely admitted transaction-local body.

## 5. Confinement consequence

The fold cannot reserve or claim a carrier absent from the complete frame or a
lawful transaction-local Gate binding.

It cannot create authority by admission, substitute evidence for authority, or
publish a successful primary effect before execution.

## 6. Scope

This theorem does not prove:

```text
that every Pattern fully admits
that a realized FlowGraph is execution-ready
that execution succeeds
that a YES verdict is true
that different valid schedulers have equivalent traces
```

Those are downstream questions.


### Proposition Q0 — bounded query-interaction conformance

**Statement.** Let `P` be a Parallel-free desugared Pattern with `GP(P) ≤ 1`, and assume the CFC-R premises. Then:

1. there is a valid instrumented derivation `F,K₀ ⊢ P ⇓K (K,R,K₁) ▹ QK` ([Query-Instrumented Layer K Judgment](query-instrumented-layer-k-judgment.md) §2, abbreviated QIK, Parallel-free form);
2. for the chosen canonical run it erases to `fold_lift(P;F,K₀) = (K,R,K₁)` (QIK §9);
3. `QK` has zero or one logical occurrence; and
4. the occurrence's final query state and Gate outcome role are given by QIK §6, and its disposition by QIK §6 together with the enclosing constructors (QIK §§4–5).

Read as the canonical fold's query interaction, this meets the QIK §10 conformance clauses that apply to a Parallel-free Pattern:
- each actual semantic Gate consultation corresponds to exactly one event;
- each event corresponds to one logical consultation;
- no extra logical consultation occurs.

**Scope.** This is **semantic** query-interaction conformance only. Host dispatch, receipt, transport retries, logging and policy-observation facts are not certified. QIK §10 itself treats transport retries as realization events and captured records as diagnostics. Q0 also does **not** claim that `QK` can be reconstructed from `(K,R,K₁)`.

*Proof.* If `GP(P) = 0`, then `QK = 0_Q`. That follows from QIK §3 for Empty and Atom, and from §§4–5, since ordered sums and Choice-discards of empty families are empty. Otherwise let `g` be the unique Gate position.

**Reachability.** By the visitation discipline of [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) §9 and QIK §§4–5, `g` is visited at most once:
- Sequence leaves later children unvisited after the first residual;
- Choice leaves later branches unvisited after the least fully admitting branch;
- Repeat is a desugared Sequence (QIK §8);
- the Gate-flat body contains no Gate.

If `g` is unvisited, `QK = 0_Q`. Otherwise exactly one probe of `g` occurs, and exactly one of (a)–(c) applies locally. For an occurrence issued in (b) or (c), apply (d) to determine its final disposition through the enclosing constructors.

**(a) Pre-query refusal.** A required pre-query check of [Canonical Lifting Fold](canonical-lifting-fold.md) §7.1 fails. These checks cover presenting and receiving authority, `Cond(g)`, transfer sources and locality, ownable capability transfer claims, capability output-entry formation and preparation of `e` and `b`. This includes the case where no eligible `e` remains under the issued-name exclusion of [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) §9 or no `b` is feasible against this Gate's own incoming ledger ([Complete Admission Frame](complete-admission-frame.md) §10).
- By QIK §6, any authority or other pre-query refusal contributes **zero** logical query occurrences, and the ordinary result is the unchanged whole Gate residual.
- **Preserve the source-specific stop class.** The two authority comparisons use `PresentingAuthorityRefusal` or `ReceivingAuthorityRefusal`, respectively. `Cond(g)`, exact-source and name-preparation failures are `PreQueryStructuralRefusal` under [Layer K Failure and Residual Projection](layer-k-failure-and-residual-projection.md) (LKFRP) §§4–5; no refusal is relabeled merely because it issues no query. The stage is `NotPrepared` when preparation has not completed. If a future source defines an actual post-preparation/pre-issue refusal, retain Layer K Failure and Residual Projection §5's `PreparedAndNotIssued` rule instead.
- This classification distinction is independent of the Q0 zero-event theorem and preserves all protected refusal distinctions.

**(b) Issued; non-success or post-YES failure.** Preparation succeeds, so by QIK §6 the Gate contributes exactly one logical occurrence, anchored at `ε̂=(η,e)`. Its final state, outcome role and Gate-local disposition are given by QIK §6's table:
- `Resolved(NO)`: `VerdictNO`, `Discarded([])`
- `Resolved(UNKNOWN)`: `VerdictUNKNOWN`, `Discarded([])`
- YES with body residual: `GuardedBodyResidual`
- The general reservation-invalidation row has no canonical instance by Canonical Lifting Fold §7.2 and Gate Evaluation Occurrence §12.
- YES with envelope failure: `BoundaryEnvelopeValidationFailure`

Post-YES `Deliver`, G1, G2 and envelope failures route by QIK §6.1. Both reachable YES failure roles also have local disposition `Discarded([])`. Finite resolution and the canonical order of checks exhaust the cases. In every row of (b) the ordinary Gate result is the unchanged Gate residual with no retained Gate state (Canonical Lifting Fold §§7.2–7.5). The body contributes no event, because "The current Gate-flat body contributes no nested Gate query family."

**(c) Issued and admitted.** `Resolved(YES)`, `GateAdmitted`, `Retained`. The ordinary Gate result retains the Gate contract and `BoundaryTxnPlan(b)`.

**(d) Enclosing disposition.**
- If `g` lies in a Choice branch earlier than the least fully admitting branch, its family receives `Discard_Choice` (QIK §5).
- If no branch of that Choice fully admits, every visited branch family receives the enclosing Choice-discard disposition (QIK §5).
- If `g` lies in the residual child of a Sequence, its occurrence "remain[s] represented with [its] final disposition" (QIK §4).
- Choice drops the staged contributions of discarded branches while retaining their query events with the enclosing discard (QIK §5). Sequence stops at the first residual child and keeps the admitted prefix, the admitted part of that child and its outgoing ledger (Canonical Lifting Fold §4). It adds no blanket discard to the visited families (QIK §4). A surrounding Choice may subsequently discard that Sequence branch.

**Conformance clauses.**
- *One event per consultation:* an event exists exactly when `g` is reached and prepared ((b) and (c)). The fold makes exactly one semantic consultation in that case and none otherwise ((a), or `g` unvisited). The fixed bounded query and `QI-No-Fresh` exclude a second consultation inside the same probe.
- *No extra consultation:* there are no other Gate positions, and the Gate-flat body issues none.
- *Non-reuse:* at most one issue occurs in this call, and by ENTRY its `e` was not issued earlier in the episode.
- *Anchor disjointness in ordered sums.* A family of size at most one has no pair of distinct occurrences whose anchors could collide. Episode non-reuse is the separate check above.
- *The Parallel clauses of QIK §§7 and 10*, schedule validity and `PotQ^loc` containment: **not applicable**, because `P` is Parallel-free.

**Erasure.** QIK §9 applies to the valid derivation constructed above. The ordinary result is fixed by CFC-R, and the event labels by (a)–(d). Only the direction from derivation to ordinary result is claimed.

□

**Scope.** Q0 holds **relative to** ENTRY as a frame-formation hypothesis and to the exact Gate-preparation and source-closure rules. It constructs no episode-history persistence. Keeping ENTRY true across root calls is the episode caller's obligation, and Q0 does not discharge it.

---

**Declared prerequisites**

[Admission Determinism](admission-determinism.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Exact Pattern Residual](exact-pattern-residual.md) · [Layer K Failure and Residual Projection](layer-k-failure-and-residual-projection.md) · [Lifting Termination and Decidability](lifting-termination-and-decidability.md) · [Pattern Structural Finiteness](pattern-structural-finiteness.md) · [Query-Instrumented Layer K Judgment](query-instrumented-layer-k-judgment.md)

**Used as a prerequisite by**

[Admission Implementation Substitutability](admission-implementation-substitutability.md) · [Fold Canonicity](fold-canonicity.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
