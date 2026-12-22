[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Independent Commit Commutation

## Statement

Fix one execution-closed realized execution problem `X`. Let `S_E` be a reachable
semantic executor state of `X`. Let `q` and `r` be distinct,
simultaneously Ready groups satisfying:

```text
Ind_X(q,r).
```

Suppose one two-step serialization has terminal semantic commits:

```text
S_E --q:o_q--> S_E^q --r:o_r--> S_E^{qr},
```

where each outcome is Success or one declared semantic failure.

Then the opposite serialization also exists:

```text
S_E --r:o_r--> S_E^r --q:o_q--> S_E^{rq},
```

with the **same per-group local outcomes** `o_q` and `o_r`, and the two orders
yield post-pair semantic executor states related by the exact typed state relation:

```text
S_E^{qr} ~=_state[rho] S_E^{rq}
```

for one support-preserving correspondence `rho`, and equivalent causal event structure, including:

```text
the complete source-indexed blocking-record family;
committed Observation Artifact production;
committed carriage and presentation support;
Base-support records;
DeliveryCommitments.
```

The statement is symmetric if the initially exhibited serialization is `r;q`.
For every fixed lawful visibility interpretation applied afterward, the two
orders therefore derive equivalent local availability.

## Proof

> **Proof**
> By [Independent Commit Outcome Stability](independent-commit-outcome-stability.md), the existing `q` commit does not
> change `r`'s partial terminal result. Because `r` commits with `o_r` after
> `q`, it already has the same terminal result `o_r` at `S_E`. Committing `r`
> first likewise preserves `q`'s readiness and terminal result `o_q`.
> Therefore the opposite serialization exists and has the same outcome pair.
>
> It remains to prove that the two fixed outcome updates commute.
>
> **Occurrence content.** [Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md) §1.1 makes
> `Σ_C` write-once. An entry is written only by the step that makes its
> occurrence current and is never mutated afterwards. It survives Retire, and no
> DeclaredFailure or noncommit route writes one. On Success,
> [Semantic Commit Step](semantic-commit-step.md) §2.1 writes `Σ_C(ρ_y)` for every registered output
> `y` at the key `ρ_y = β_out^plan_τ(y)` fixed by `Theta`. This covers both
> Fresh and Preserve outputs, and outputs of an ordinary occurrence contained in
> an Atomic group. The same registration writes the registry cell of the output
> identity or advances an input occurrence, so IND-2 makes the content keys
> written by `q` and `r` disjoint.
>
> The complete outcome-relevant capsule includes the represented content inputs
> and fixed reads of the closed contract ([Typed Semantic Executor State Equivalence](typed-semantic-executor-state-equivalence.md) §2;
> [Realized Execution Problem](realized-execution-problem.md) §2.2). A committed slot uses its exact
> committed-source binding; a previously committed entry is never overwritten.
> A prospective predecessor reference is retained at its fixed source, and reads
> its producer's entry at the attempt only after the producer has Succeeded
> ([Ready Commit Group](ready-commit-group.md) §4). A content input supplied by an in-episode producer
> and permitted to affect a consumer's outcome must be a committed effect of
> a strict quotient predecessor, by execution closure and Outcome Stability.
> By IND-1, neither of `q`, `r` reads newly published outcome-relevant content
> from the other. Moreover, because both are Ready at `S_E`, neither is the
> still-Pending producer of the other's required prospective input. This uses
> the complete closed contract, not an assertion that its ordinary resource
> slots exhaust every private read of an Atomic contract.
>
> **Success / Success.** Independence gives disjoint incompatible read/write,
> capability-disposition, fresh-publication, carrier-transfer,
> DeliveryCommitment, presentation, and boundary effects. The two deterministic
> atomic updates commute modulo the per-result support correspondences permitted
> by their fixed contracts. Distinct identified records combine by set union, and
> their local causal bundles remain incomparable except for already represented
> dependencies. Each group writes its own content entries at the fixed keys of
> `Theta`. Outcome Stability supplies the same represented input to each group
> in both orders, so by [Local Commit Determinacy](local-commit-determinacy.md) the values a group writes
> correspond under its own per-result support correspondence and the declared
> result representation equivalence of the output role.
>
> **Success / Failure.** Outcome Stability fixes which group succeeds and which
> group fails under either serialization. Failure locality cannot block the
> incomparable successful group. Independence ensures the success does not read
> or overwrite the failing group's semantic publications. Applying the success
> update and the failure/blocking delta in either order therefore yields
> corresponding state and event/support families, with the same Blocked set and
> source-indexed causal records. The failing group writes no `Σ_C` entry
> ([Semantic Commit Step](semantic-commit-step.md) §4), and neither does any group it newly blocks. The
> succeeding group's content entries are as in Success / Success.
>
> **Failure / Failure.** Outcome Stability fixes both declared failure classes
> under either serialization. Their descendant cones may overlap. `Blocked` is
> a single monotone status, while [Failure Propagation Contract](failure-propagation-contract.md) records every
> ultimate failure source. Set-dependence, monotonicity, idempotence, and
> [Failure Closure Determinacy](failure-closure-determinacy.md) gives the blocked set, source-indexed record
> family, and groupwise blocked-noncommit cleanup as functions of the final
> failure set. Applying the two source deltas in either order therefore yields
> exactly the closure, record family, and terminal staged-claim state for
> `{q,r}`. Cleanup is idempotent on overlapping descendant cones, so no
> first-arriving failure becomes privileged and no staged claim is double
> released. The incremental delta attributed to the second step need not be
> textually identical across the two orders; the final source-indexed closure
> and claim state are identical. Neither order writes a `Σ_C` entry.
>
> **Derived availability.** Neither order commits `Avail` as mutable semantic
> state. They commit the same finite Base, observation, carriage, presentation,
> and DeliveryCommitment support up to the evident event isomorphism. The least
> Base-and-Delivery closure is therefore the same under either order for every
> fixed lawful profile.
>
> **Typed post-state relation.** In all three cases, the two orders have the same
> semantic statuses, reservation and claim structure, and the same represented
> resource, capability, projection, observation, carriage, delivery, boundary,
> failure, and blocking relations, modulo the per-result support correspondences
> already supplied by Outcome Stability. They also have the same occurrence-keyed
> `Σ_C` entries with the same output source occurrence, including retained
> historical entries. Entries written before `S_E` are shared, and the values
> written by `q` and `r` correspond as stated in each case. Every identity
> literally fixed by `X`, including every content key, is unchanged.
>
> Execution closure additionally requires every value-bearing
> producer-to-consumer binding to be representation compatible. Therefore the
> corresponding result values and supports published by `q` and `r` enter every
> remaining Pending group's outcome-relevant capsule as corresponding values.
> This includes a prospective predecessor reference
> ([Realized Execution Problem](realized-execution-problem.md) §2.2). The same typed reference is retained
> in both orders. While the producer is Pending, neither side supplies a
> committed value for it. Once the producer has Succeeded, any value presented
> through that reference is its exact committed `Σ_C` entry, which corresponds
> by the preceding paragraph. At the consumer's attempt the lookup is of that
> entry, not a fresh source selection. The two orders agree on producer statuses;
> they do not require eager resolution at publication. Groups newly Blocked
> leave the Pending quantifier.
>
> Use the identity on the common established support of `S_E` and on identities
> fixed by `X`. The per-result support correspondences agree there. Restrict each
> new part to the genuinely new support of its own group (not to every input or
> reference carried by its result). In each order the two results publish
> support-preserving extensions ([Semantic Representation Naturality](semantic-representation-naturality.md) §4;
> [Semantic Commit Step](semantic-commit-step.md) §6), so new support is disjoint from established and
> fixed support; IND-5 separates the two groups' new support in each respective
> order. Hence the new parts have disjoint domains and disjoint ranges. Shared
> blocking records and cleanup are the fixed source-indexed closure already
> compared in the failure cases, not independently allocated group-local names.
> Gluing the common identity map with both new parts, preserving their dependent
> incidences, gives one support-preserving correspondence and witnesses:
>
> ```text
> S_E^{qr} ~=_state[rho] S_E^{rq}.
> ```
>
> At trace level the only remaining difference is append order of causally
> incomparable events, quotiented by causal execution trace equivalence. □

## Consequence

The lemma now establishes the exact local exchange rule required by a schedule
or adjacent-transposition argument without assuming execution totality:

```text
one valid terminal serialization of simultaneously Ready independent q,r
  => the swapped serialization exists
  => each group keeps its own Success / DeclaredFailure outcome
  => the post-pair states agree under typed semantic executor-state equivalence
  => the causal event structures agree.
```

Terminal execution theorems may therefore use local adjacent exchange without
silently assuming that a Ready group's outcome is invariant under the preceding
independent commit; that invariance is now owned by
[Independent Commit Outcome Stability](independent-commit-outcome-stability.md).

---

**Declared prerequisites**

[Causal Execution Trace Equivalence](causal-execution-trace-equivalence.md) · [Execution Footprint and Independence](execution-footprint-and-independence.md) · [Execution-Closed Realized Problem](execution-closed-realized-problem.md) · [Failure Closure Determinacy](failure-closure-determinacy.md) · [Failure Propagation Contract](failure-propagation-contract.md) · [Independent Commit Outcome Stability](independent-commit-outcome-stability.md) · [Linear Use Discipline](linear-use-discipline.md) · [Local Commit Determinacy](local-commit-determinacy.md) · [Ready Commit Group](ready-commit-group.md) · [Realized Execution Problem](realized-execution-problem.md) · [Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md) · [Semantic Commit Step](semantic-commit-step.md) · [Semantic Executor State](semantic-executor-state.md) · [Semantic Representation Naturality](semantic-representation-naturality.md) · [Typed Semantic Executor State Equivalence](typed-semantic-executor-state-equivalence.md)

**Used as a prerequisite by**

[Execution Confluence](execution-confluence.md) · [Terminal Outcome Partition Invariance](terminal-outcome-partition-invariance.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
