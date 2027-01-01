[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Query Instrumentation Finiteness and Canonicity

## 1. Parallel-free statement (tier-qualified)

For a finite well-formed Parallel-free core Pattern with **at most one Gate position**, one fixed lawful complete modeled input satisfying ENTRY and ENTRY-PROV, and the source query-instrumentation rules, the logical query family produced by a lawful instrumented judgment is finite and unique up to the declared typed occurrence-anchor isomorphism.

For a Parallel-free root with **multiple potentially reached Gate positions**, the corresponding statement is **conditional** on an actual lawful, injective evaluation-name designation over the whole root call, including discarded queries, and preservation of root coordinates under every recursive descent. The ordinary `fold_lift(P;F,K₀)` signature does **not** supply that designation or record its issue history; its general conformance remains open. The instrumented judgment's result, if lawfully supplied, must not be mistaken for a proof that `fold_lift` implements issued-name exclusion.

**Restricted sufficient construction (not a native fold theorem).** Fix the expanded source root, including Repeat-copy indices. Enumerate the Gate positions by constructor path in structural child order before any issue. If the root frame has a corresponding ordered eligible prefix at least this long, every designated name remains eligible upon reaching its position, and all recursive calls preserve the root coordinate map, designate the `i`-th position with the `i`-th element. Then distinct positions issue distinct `e` names. Skipped positions issue nothing, though the construction can require surplus available names. ENTRY excludes previous-call issues; an actual query schedule or episode protocol must carry every new issue, even one later discarded. A standalone subtree reindexing does not inherit this argument. The required root-map/natural-fold integration and cross-call producer remain separate obligations.

For uniqueness across distinct lawful judgments, require actual reached-input agreement, including Fold Fresh-Name Equivariance §2 ordinary allocation/continuation premises and applicable Gate formation transport. In the fixed one-run instrumentation case no cross-procedure equivalence is needed. Potential structural envelopes and their finiteness do not depend on this stronger comparison. The same comparison qualification applies to the shared-schedule and selected-family uniqueness claims below.

## 2. Shared-schedule statement (conditional)

For a finite core Pattern, fixed complete modeled input, and a valid Parallel Query Evaluation Schedule `SQ`, a **lawful issued-name designation** and the required complete-family feasibility/selection contract, the instrumented judgment yields a finite family:

```text
ReachQ[SQ]
```

unique up to typed fresh-name isomorphism **relative to those premises**. This does not construct the general Gate-bearing Parallel schedule/issuance producer or assert schedule-independent discarded-query history.

## 3. Schedule-independent Parallel objects (bounded and conditional)

For fixed finite Parallel input, the potential-query envelopes `PotQ` and `PotQ^loc` are finite for the finite semantic candidate/view domain with lawfully supplied candidate-local supports. Their construction does not require selecting the outer winning family or counting every raw fresh spelling as a different semantic candidate. Inside each candidate the recursive support may depend on actual admission and selected continuations. Invariance across distinct judgments or inputs requires correspondence of all relevant candidate/view supports, including losing and incomplete candidates in the respective envelope, with the applicable reached-input and issuance transport. Finiteness alone does not prove that comparison or enlarge either envelope to an arbitrary union over raw-name histories.

The selected-family support `SelQ` is deterministic **only when** the relevant complete-family feasibility/selection construction is actually established: the restricted Gate-free theorem of [Parallel Bundle Determinacy](parallel-bundle-determinacy.md) §3 with its two-sided origin-witness and effective solver premises, or a separately proved Gate-bearing Parallel counterpart. The latter remains held, as do unrestricted issued-name designation and cross-schedule comparison. This note does not assert unconditional `SelQ` for arbitrary Gate-bearing Parallel.

On the reached-call witness domain of [Local Potential Query Envelope](local-potential-query-envelope.md) §3 there is a total map from complete anchors to local anchors. Independently, for each valid schedule its issue-coverage premise supplies a total map from actual issued anchors to local anchors under that definition's §5. Both are image containments relative to supplied comparisons.

## 4. Proof

> **Proof**
> **Parallel-free induction.** Empty and Atom contribute no events. Sequence
> takes a finite ordered sum over exactly the visited children. Ordered Choice
> takes a finite ordered sum over probes through the first fully admitting
> branch or all branches when none admits. Gate contributes zero or one event
> in the current Gate-flat core. Bounded Repeat is finite Sequence. Admission
> Determinism fixes each local semantic selection on its lawful input. In a comparison of different judgments, the reached continuation premises above transport the actual subsequent inputs and selected results; fixed verdict behavior then gives the corresponding query outcomes.
>
> **Complete-candidate envelope.** The finite Pattern and complete frame contain
> finite token, claim, role, and slot sets. Hence the globally complete
> allocation-candidate set is finite. The recursively defined complete support of every branch is finite by structural
> induction, so `PotQ` is finite. The restricted [Parallel Bundle Determinacy](parallel-bundle-determinacy.md) fixes
> the least feasible candidate and therefore `SelQ` **only where its Gate-free two-sided origin-witness and solver premises hold**. In a Gate-bearing Parallel case, the same step requires the still-held independent complete-family and issuance premises; no general `SelQ` determination is inferred here.
>
> **Local-potential envelope.** For each finite branch, there are finitely many
> locally well-typed allocations of the finite available tokens, claims,
> evidence bindings, and roles. Their recursively defined local supports are finite by structural induction and
> form finite `PotQ^loc`. For a supplied complete-to-local witness, recurse in expanded syntax height. The paired Parallel call supplies each restricted child summand, ordered constructors supply the actual reached child summands, and the Gate case supplies the matching leaf. Taking their tagged source sum defines the map even when different summands have overlapping images.
>
> **Schedule containment.** Apply the separate per-issue witness of schedule validity, also on abandoned partial probes. Neither allocation membership nor the complete-to-local map constructs it.
>

> **Shared-schedule determinacy.** A valid `SQ` fixes the semantic branch-local
> probe sequence, certified exclusions, and selected result. Child judgments are
> compared by induction under the actual reached-input and issuance premises, not merely a common schedule. Therefore the exact family is unique up to typed
> occurrence-anchor renaming on that comparison domain. □

## 5. Scope

Distinct valid Parallel schedules may produce different discarded query
families. The theorem does not claim cross-schedule exact equality.

## 6. Scoped-identity canonicity

The canonicity proof uses [Logical Gate Query Family](logical-gate-query-family.md)'s typed isomorphism together with [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md). A lawful admission renaming transports `EpisodeId` and local Gate-evaluation names componentwise, so on the applicable comparison domain of §§1–4 the resulting query family is unique up to the same theorem-level typed fresh-name isomorphism.

No query multiplicity, precedence, retained/discarded status, Gate outcome, or protected semantic reliance changes merely because the persistent evaluation anchor is now explicitly scoped.

---

**Declared prerequisites**

[Complete-Candidate Potential Query Envelope](complete-candidate-potential-query-envelope.md) · [Episode Scope](episode-scope.md) · [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) · [Local Potential Query Envelope](local-potential-query-envelope.md) · [Parallel Query Evaluation Schedule](parallel-query-evaluation-schedule.md) · [Pattern Structural Finiteness](pattern-structural-finiteness.md) · [Query-Instrumented Layer K Judgment](query-instrumented-layer-k-judgment.md) · [Selected-Family Query Support](selected-family-query-support.md)

**Used as a prerequisite by**

None declared

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
