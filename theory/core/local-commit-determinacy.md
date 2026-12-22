[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Local Commit Determinacy

## Statement

Let `X` be execution closed, `S_E` a reachable semantic executor state, and `q`
satisfy `Ready_X(S_E,q)`.

Then the semantic commit result of `q` is unique up to typed fresh-name
isomorphism:

```text
Success envelope
```

or:

```text
DeclaredFailure envelope.
```

Two valid executors cannot assign different semantic outcomes to that same fixed
ready semantic executor state and commit contract.

## Proof

> **Proof**
> `Theta(q)` is fixed by the realized execution problem and is grounded in one
> admitted Action Occurrence or Boundary Transaction Envelope.
>
> The ActionSpec private semantics and admitted identity policies are
> deterministic on their fixed explicit inputs. For an Atomic Boundary
> Transaction, the accepted Gate verdict, exact `BTxnPlan(b)`, exact
> `BCap_E(b)`, exact by-value `ABSemContract(b)`, and the resulting
> `AtomicClosure(q_b)` are fixed before the semantic attempt.
>
> Execution closure excludes scheduler history, wall-clock time, mutable hidden
> services, and other undeclared inputs from the outcome.
>
> Therefore `Theta(q)` determines one success or declared-failure envelope. Any
> remaining difference is only support-preserving spelling of permitted fresh
> identifiers. □

## Boundary

The lemma does not prove that a ready transition terminates. That additional
property is **totality** in [Execution-Closed Realized Problem](execution-closed-realized-problem.md).

---

**Declared prerequisites**

[ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Admission Determinism](admission-determinism.md) · [Atomic Boundary Semantic Contract](atomic-boundary-semantic-contract.md) · [Execution-Closed Realized Problem](execution-closed-realized-problem.md) · [Ready Commit Group](ready-commit-group.md) · [Semantic Commit Step](semantic-commit-step.md) · [Semantic Executor State](semantic-executor-state.md)

**Used as a prerequisite by**

[Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Execution Confluence](execution-confluence.md) · [Independent Commit Commutation](independent-commit-commutation.md) · [Independent Commit Outcome Stability](independent-commit-outcome-stability.md) · [Routing Reification](routing-reification.md) · [Terminal Outcome Partition Invariance](terminal-outcome-partition-invariance.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
