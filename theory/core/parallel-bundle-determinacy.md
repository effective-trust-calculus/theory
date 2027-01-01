[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Parallel Bundle Determinacy

## 1. Statement

**Restricted Gate-free Parallel determinacy (`XCOMP_GF^corr`).** Fix one finite Gate-free Parallel Pattern and the entire corresponding complete candidate-family comparison domain, two lawful corresponding incoming inputs (ordinary or staged `TxnIn_g`), and a typed equivalence map on their **already established** identities. Suppose an ETC-valid procedure `L` agrees with the canonical fold on all strict branch Patterns at their applicable actual allocated views (tokens and fixed current resource-use claims). Assume:

- each side enumerates or effectively solves the complete semantic feasible-family candidates, preserving all non-name eligibility and merging predicates;
- the **two-sided introducing-origin realization-existence comparison** of §3 (`XCOMP_GF^corr`) holds for each corresponding candidate family;
- canonical selection compares corresponding semantic family descriptors under `CanonicalOrders` as provided by the complete frame, without treating raw fresh spelling as a tie-breaker; and
- for the actual selected pair of lawful coherent family realizations, the origin-wise support extension preserves the constituent semantic blocks and every applicable dependent incidence, as in §3. This does not require arbitrary permitted-move matching or continuation closure beyond this endpoint.

Then both procedures either select corresponding least feasible **complete Gate-free** branch families and publish typed-equivalent **whole `(K,R,K₁)` triples**, or both retain no branch result and return the corresponding original Parallel residual and ledger. A one-sided ability to find a name assignment does not suffice.

This does **not** assert unconditional general Parallel determinacy, Gate-bearing `XCOMP_G`, a full episode query history, or a complete solver from ACC alone.

## 2. Feasible-family set

For fixed `(F,K₀)`, let `Feas(P)` be the finite set of **semantic structural complete-family descriptors modulo eligible typed fresh-name re-spelling**, subject to a lawful one-sided realization on that actual input and to the following joint predicates:

```text
every branch residual is Empty
the capability staging claims of the branches are jointly compatible: the union of
  their authority-reservation footprints and their ownable capability transfer
  claims claims no live token twice, in either claim form or across the two forms
resource claims are pairwise disjoint
planned resource claims are pairwise disjoint
fresh-name claims are compatible
Boundary Transaction plans do not conflict
ownership and provenance obligations coexist
```

The capability clause is the joint staging-claim compatibility relation owned by
[Staged Admission Ledger](staged-admission-ledger.md) §2, not disjointness of authority footprints alone. A
branch that binds a live token as an ownable capability transfer carrier and a
sibling branch that selects the same token for a fresh authority match do not
form a feasible family, even though neither branch reserves it in the other's
authority footprint.

A one-sided realization must satisfy the constituent branch formation and selection rules in their actual allocated views, including any reached continuation checks affected by the supplied names, as in Canonical Lifting Fold §5. A compatible final assignment is not sufficient if it cannot lawfully realize those semantic branch results. The two-sided condition of §3 compares the resulting intrinsic feasible-family sets; it is not part of the definition of feasibility on a single input.

The set is semantic. An implementation may enumerate or solve it differently.

**Allocation reading.** The branch-admission families range over the
allocations of [Canonical Lifting Fold](canonical-lifting-fold.md) §5. The allocatable objects are:

- the available capability tokens;
- the fixed current resource-use claims.

An allocation assigns each allocatable object to **at most one** branch view
(**ALLOC-PART**). An object assigned to no branch is in no branch's view.
Current resource-use claims are allocated, not merely key-checked
(**RES-VIEW**). Each branch is admitted canonically inside its allocated view.

Under a total-allocation reading, an `Empty` Parallel branch would absorb
objects. Removing it would then change the selected family even on a Pattern
with no planned claim. *Gate-Free Structural Law Certification* (outside Core) relies on
ALLOC-PART.

**Planned claims.** A planned resource claim names the exact planned occurrence
fixed by its `FutureOutputRef` and producer role. Planned occurrences are not
allocated to branch views. A planned claim is checked by key against the
incoming ledger and, across branches, by the pairwise-disjointness line above.

Whether a branch's plan retains a planned claim can still depend on its
allocated view. An Ordered Choice inside the branch may select a different arm
in a different view. So two fixed branch plans that claim one planned
occurrence are incompatible, while another allocation may yield branch plans
whose retained claims are compatible.

No allocation repairs the collision only when every full admission of each of
the two branches retains the claim. That holds, for example, when neither
claimer has an Ordered Choice ancestor below the Parallel.



Fix a complete Gate-free family in the preceding domain. In sort σ, let Dσ contain its distinct surviving origins requiring fresh identities and let Aσ contain the eligible names after fixed claims and exclusions. Suppose every origin in Dσ can use every member of Aσ, all distinct origins in that sort require distinct names, and every combination of sortwise injections preserves the remaining incidence, eligibility and lawful branch formation/selection constraints by consistent substitution. Then the family satisfies the fresh-name predicate if and only if |Dσ| ≤ |Aσ| for every sort.

Necessity follows by restricting a joint witness to each sort. For sufficiency, enumerate each finite Dσ and choose that many distinct elements of Aσ. Interpret every dependent occurrence using its origin’s assigned element. The common eligibility and substitution hypotheses make the union of these assignments a joint witness. If eligibility varies by origin, use the witness predicate itself. If another joint predicate fails, exclude the family from Feas(P).
## 3. Proof

**Restriction and induction.** Gate-free branch probes begin from corresponding allocated views of the snapshots under ALLOC-PART and RES-VIEW, not merely corresponding common unallocated inputs. Apply the strict-child comparison and its Fold Fresh-Name Equivariance premises inside each relevant view. The strict-child induction hypotheses give corresponding branch results, but do **not** by themselves show that independently chosen unused fresh spellings admit a compatible joint realization. That is the separate `XCOMP_GF^corr` obligation below. [Staged Admission Ledger](staged-admission-ledger.md) and [Linear Use Discipline](linear-use-discipline.md) determine the non-name resource/capability merge predicates, and [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) transports declared reader semantics on the stated domain.



**Restricted domain.** For each corresponding complete **Gate-free** semantic candidate branch family in the domain of §1, fix its typed structural origins, binding incidences, fixed claims and all non-name feasibility predicates. Compare re-spelling only where the actual source formation permits it. On the two lawful, corresponding `OrdIn` inputs or `TxnIn_g` staged continuations, let `ι` map the **already established** names. The original complete-frame supply comparison is a frame-level witness. On staged continuations the available-name input invariant is ACC's per-sort eligible remaining capacity **plus every source-specific eligibility constraint**; it need not be an order-isomorphism of the unused remainders. No unused name is presumed in the graph of `ι`.

**Origin-witness compatibility.** A lawful name realization on either side comprises legal assignments to the family's **distinct introducing origins**, one name per origin, preserving required unequal origins, fixed established identities, exact role/equality constraints and all dependent incidence, together with lawful constituent derivations in their actual allocated views. Its legality includes actual source eligibility, incoming claims, assignment-dependent checks and internal selections. The two-sided comparison condition `XCOMP_GF^corr` requires, independently of the theorem conclusion, for **every corresponding complete semantic candidate family**, existence of such a lawful realization on one input if and only if one exists on the other. A corresponding origin descriptor is fixed before this comparison. This is an existence comparison, not a back-and-forth matching of every permitted move, and not yet a comparison of the actual selected realizations. The latter is required separately for the whole-triple conclusion. The existence comparison can be discharged by:

1. **Uniform/free case:** every origin of a sort has the same available eligible palette and coherent substitution preserves all constituent formation and selection, free of additional name tests; JOINT-ACC (`|D_σ| ≤ |A_σ|`) plus ACC establishes existence on both sides, provided all other feasibility predicates transport.
2. **Nonuniform case:** give an explicit two-sided existence witness or a stronger origin-preserving joint matching construction on the lawful realization domain, respecting each origin's eligible subset, all fixed/dependent constraints and actual constituent selection. Equality of eligible counts alone is insufficient.

Do not treat this as an unproved global fact about every `FreshNameState` or general Gate-bearing family. The match/existence premises are source obligations for the claimed restricted theorem domain. With `XCOMP_GF^corr` and transported non-name predicates, corresponding semantic complete families are feasible on both sides, in both directions. The same `CanonicalOrders` on corresponding **semantic family descriptors** therefore chooses corresponding least feasible families. If no family is feasible, both retain no Parallel branch claims and return the original Parallel residual and the corresponding incoming ledger.

**Full-triple incorporation.** For the selected family, take one **actual lawful realization on each side**. Pair each newly introduced name by its corresponding structural origin. Because each realized assignment is injective on origins that require distinct identifiers, this pairing is a typed bijection **only on the two newly realized supports**; those supports are disjoint from established incoming identities. Extend `ι` by this pairing *after* forming both lawful assignments. This does not require mapping unused supply elements. The extension agrees with every child introduction in the actual coherent selected realization (not necessarily the independently designated spellings of its earlier probes), and one origin referenced many times maps consistently throughout its source, role, claim and derived-key incidences. The original incoming ledger transports under `ι`, while all new selected-family rows, keys, claims, evidence uses and dependent references transport under the extended map. Merge compatibility (capability, current/planned resources, transaction, authority, provenance) is checked jointly and preserved. The admitted Parallel structure, branch order, source coverage, Empty branch residuals and exact merged `K₁` consequently transport, yielding a single typed equivalence of the **entire `(K,R,K₁)` triple**.

**Scope and decidability.** A separately required terminating feasibility/selection decider must decide the supported finite complete-family domain, including nonuniform matching when permitted. ACC and JOINT-ACC do not themselves supply this algorithm over arbitrary infinite effective eligibility. Only Gate-free candidate families are covered; neither issued `e` nor exact pre-query `b` in Gate-bearing branches is eligible for post-issue renaming by this rule. **The two-sided selected-family correspondence and full-triple transport complete the restricted proof. □**

The actual joint realization must preserve the selected branch semantic blocks under the source-supported coherent family formation rule, including all assignment-dependent predicates; it is not a license to rename a previously issued or committed contract. Two-sided existence alone does not prove the selected branch blocks correspond. When the whole triple is used as input to a further comparison, independently establish the Fold Fresh-Name Equivariance §2 continuation-domain premises on the actual merged result. This endpoint lemma by itself does not assert that further property.

## 4. Why the old footprint sublemma is unnecessary

The current core does not publish partial Parallel progress. It chooses one
complete globally compatible family or publishes none.

Consequently, the admitted Parallel witness itself contains the complete selected
branch footprints. There is no separate question of reconstructing a hidden
partial footprint from an admitted prefix.

## 5. Query-schedule scope

This theorem fixes:

```text
the semantic complete-candidate set;
the feasible-family set;
the canonical selected family;
and the retained Parallel result.
```

It does not fix which losing complete candidates or incomplete branch-local
allocation states a valid solver probes while establishing that result.

Accordingly:

```text
PotQ
  is the complete-candidate query envelope;

PotQ^loc
  ranges over local views, including incomplete ones; a valid backtracking schedule supplies a reached local-support witness for each actual issue;

SelQ
  is the selected-family support;

ReachQ[SQ]
  is exact only relative to one valid query-evaluation schedule.
```

This clarification does not weaken retained Parallel Bundle Determinacy.

---

**Declared prerequisites**

[Admission Determinism](admission-determinism.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) · [Linear Use Discipline](linear-use-discipline.md) · [Sortwise Fresh-Name Eligibility](sortwise-fresh-name-eligibility.md) · [Staged Admission Ledger](staged-admission-ledger.md) · [Typed Admission Equivalence](typed-admission-equivalence.md)

**Used as a prerequisite by**

[Fold Canonicity](fold-canonicity.md) · [Parallel Query Evaluation Schedule](parallel-query-evaluation-schedule.md) · [Prospective Fold Canonicity](prospective-fold-canonicity.md) · [Selected-Family Query Support](selected-family-query-support.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
