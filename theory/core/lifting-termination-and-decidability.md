[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Lifting Termination and Decidability

## 1. Terminating frame

A complete admission frame is **terminating** when:

```text
every declared structural predicate terminates;
every authority and scope eligibility predicate terminates;
every evidence predicate terminates;
every finite aggregate matching problem is decided by a terminating solver;
every canonical finite branch-search comparison terminates;
every reached Gate issue resolves in finite time to a schema-valid, stable YES, NO or UNKNOWN result;
every transaction validation predicate terminates, including source closure, G1, G2 and envelope checks;
VStatic(P_K,w_K) for the selected visibility profile terminates;
every static realizability check VDeclOK(P_K,a,w_K) and G1(b,P_K) terminates.
```

The last two conditions hold whenever `P_K ∈ FinStat`
([Visibility Profile Selection Contract](visibility-profile-selection-contract.md) §3): each is a finite table check over
the profile's static signature. A current-Core frame selects such a profile.

The theorem does not claim that an arbitrary external service responds.

A timeout qualifies only if the declared semantics supplies a finite bounded non-success verdict satisfying Bounded Gate Verdict Interface §§6, 9–10. A finite pre-verdict abort does not qualify. Resolution is required at every issue reachable under the permitted traversal and inputs, including probes later discarded. This is a condition on use of the frame with the declared query semantics, not an additional evaluator field.



**Typed input and name feasibility.** The fold operates on lawful `OrdIn(F,K)` roots and `TxnIn_g(F_g^txn,K_c)` Gate-flat bodies, under the same structurally finite strict subpattern recursion. Termination includes effective checking of proposed `e,b` name feasibility against the declared typed supply, unavailable set and finite staged claims, as well as source-locality and incoming-claim membership checks. An explicitly finite supply gives a finite test; a genuinely effective enumeration of an `ω` supply with finite exclusions admits a terminating search. Other supply domains require a separately declared effective decision procedure. Declared predicates must terminate on the permitted transaction-presented argument shapes, without introducing new policy reads.
**Effective complete formation.** The terminating-frame assumptions include effective complete decision of legal assignment existence and effective lawful representative designation for each reached ordinary or Gate-native semantic proposal, and each relevant joint family. These tests include actual source eligibility, exclusions, fixed claims and assignment-dependent checks, including whether a candidate realization obeys the internal branch/continuation selection rules. The effective solver premise concerns the complete lawful descriptor-realization decision, not merely checking a proposed final matching. A finite explicitly enumerable assignment domain with terminating checks suffices. Finite introducing-origin demand and a pointwise decidable eligibility predicate over an effectively enumerable infinite supply do not alone decide assignment nonexistence. The enumeration argument above applies to the stated finite-exclusion supply case, not arbitrary eligibility. No general policy language or allocator is selected here.

## 2. Statement

Let `P` be finite, desugared and well formed at a lawful root `OrdIn(F,K0)` with finite ledger and terminating frame as in §1. Consider the canonical computation

```text
fold_lift(P;F,K0)
```

Its structural recursion and local tests terminate. For a result theorem also require the root entry and incoming-provenance conditions, legal traversal, effective complete formation and representative selection, effective decision of each reached preparation and, when it succeeds, lawful designation and issue without reuse, and determinate check routing at every reachable step. For uniqueness require canonical designation yielding literally identical local successors, or the hypotheses of Fold Fresh-Name Equivariance §2 for each reached comparison, including actual successor closure and the applicable issue-history correspondence. Establish these local conditions independently of result uniqueness. These are local obligations on all permitted prefixes. Each reached constructor must have a specified next action or terminal rule, including for failed formation. No assumption of a successful admission is required.

At the name check an empty eligible pool gives the unchanged whole Gate residual without issue. This is a defined preparation failure within the result domain. For uniqueness, in either designation case require that the reached successors include admissible and corresponding issue exclusions wherever a continuation uses them, as in §3. Identical retained ledger spellings alone do not establish this.

On this domain the fold returns a result. With this transport and the hypotheses of Admission Determinism it is unique up to typed admission equivalence. Full admission and residual membership are decidable relative to these effective choices and deciders. This does not establish issuance satisfying the non-reuse conditions for an unrestricted Pattern or agreement of alternative procedures.

## 3. Proof

By [Pattern Structural Finiteness](pattern-structural-finiteness.md), `P` has finitely many constructor
occurrences and finite depth.

Proceed by structural induction.

### Empty and Atom

`Empty` returns immediately.

Atom performs finitely many structural checks over finite declared families,
including `VDeclOK(P_K,a,w_K)`, one finite aggregate matching problem and complete legal name formation. Each terminates by the frame assumptions.

### Sequence

Sequence has finitely many children. Each recursive child call is on a strict
subpattern and terminates by induction. The loop stops after finitely many
children or at the first nonempty residual.

### Parallel

Parallel has finitely many branches and a finite committed input state.

The family of semantic candidate descriptors, carrier allocations and branch-plan shapes is finite because:

```text
resource and capability contexts are finite;
requirement profiles are finite;
constructor families are finite;
fresh roles and introducing origins are fixed by finite declarations;
raw name assignments are realization witnesses for these descriptors.
```

By the explicit effective complete formation premise of §1, the terminating canonical solver decides the compatible realizations of each relevant descriptor and either finds the selected feasible complete family with a lawful realization or proves none exists. Deterministic designation alone would not prove this.

### Ordered Choice

Choice probes finitely many branches in order. Each probe terminates by induction.

### Gate

Pre-query checks terminate. Failure leaves the whole Gate residual without issue. Otherwise the one reached issue resolves finitely. NO and UNKNOWN stop. On YES the unchanged pre-query checks permit provisional acceptance by Canonical Lifting Fold §7.2. Only provisional acceptance invokes the strict Gate-flat child, which terminates by induction. All reached reservation, source-closure, G1, G2 and envelope checks terminate by §1. A routed failure leaves the whole Gate residual. Successful validation retains the Gate.

### Repeat

Bounded Repeat desugars to a finite Sequence, reducing to the Sequence case.

Thus structural descent and the finite local computations terminate. With the additional local coverage obligations of §2, induction also yields a result since each child returns and its parent has a specified continuation or terminal rule. For uniqueness, at corresponding inputs use [Admission Determinism](admission-determinism.md) for local results and the fixed canonical rules for traversal and selection. Induct on children, requiring corresponding intermediate ledgers and issued histories to remain admissible and equivalent at each continuation. This requires the applicable fresh-name transport conditions, not uniqueness of local matches alone. □



**Body subcall.** For finite `Body_WF(g)` and lawfully formed terminating `TxnIn_g` satisfying the applicable §2 result and determinism conditions, the canonical guarded-body fold terminates and is single-valued by the original strict-subpattern structural induction. Termination needs no procedure-comparison theorem. Single-valuedness uses the designation or transport condition of §2.
## 4. Decidability result

On the promised §2 result domain these predicates are decidable relative to the effective choices, deciders and Gate responses of that run. No decision procedure for domain membership is asserted. Evaluate by one effective traversal, recording the relevant local results. A position test refers to a specified reached probe with its actual incoming view and ledger. For Choice also fix the Choice occurrence and test the selected index there. No value is assigned here to an unvisited probe. Actual issues consume their episode names. Reading a recorded answer does not authorize a second issue.

```text
FullLift(P;F,K0)
ResidualIsEmpty(P;F,K0)
AtomAdmitsAt(p;F,K0)
ParallelFullyAdmitsAt(p;F,K0)
ChoiceSelects(i;F,K0)
GateFullyAdmitsAt(p;F,K0)
```

## 5. Complexity boundary

This theorem does not establish:

```text
O(|P| × C)
polynomial-time lifting
tractable Parallel search
constant-time capability matching
constant-time Gate evaluation
```

Aggregate bipartite matching, scope predicates, transactional Gate validation,
and complete Parallel allocation may dominate the cost.

A complexity theorem requires fixed concrete algorithms and representations.

---

**Declared prerequisites**

[Admission Determinism](admission-determinism.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Complete Admission Frame](complete-admission-frame.md) · [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) · [Pattern Structural Finiteness](pattern-structural-finiteness.md) · [Visibility Profile Selection Contract](visibility-profile-selection-contract.md)

**Used as a prerequisite by**

[Canonical Fold Conformance](canonical-fold-conformance.md) · [Gate Transaction Determinacy](gate-transaction-determinacy.md) · [Layer R Realization Contract](layer-r-realization-contract.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
