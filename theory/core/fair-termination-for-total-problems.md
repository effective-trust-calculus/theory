[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Fair Termination for Total Problems

## Statement

Let `X` be an execution-prepared, execution-closed, execution-total realized
execution problem with fixed FlowGraph `F`. Write `Q_exec(X)` for `Q_exec(F)`.
Consider executions of ETC-valid executors for `X` satisfying E14, represented by finite
or infinite step sequences, with implementation-only waiting represented as
stuttering (unchanged semantic state). Require every finite considered
execution to end at a semantic terminal state.

Each considered execution reaches a terminal semantic state after finitely
many semantic commits, at most `|Q_exec(X)|` in a valid sequential semantic
presentation.

## Proof

> **Proof**
> Use the initial and subsequent semantic commit boundaries after fixed failure
> closure. The executable quotient is finite. If a nonterminal state has no
> Ready group, choose a quotient-minimal Pending group. Every strict predecessor
> is terminal. If one is Failed or Blocked, blocking completeness makes the
> chosen group Blocked, a contradiction. Otherwise every predecessor Succeeded,
> and readiness completeness makes the chosen group Ready. Thus every reachable
> nonterminal failure-closed state has Ready work.
>
> Totality gives a terminating normative transition with Success or
> DeclaredFailure for each selected ready group. This is not a claim that every
> actual implementation attempt returns: [Semantic Commit Step](semantic-commit-step.md) §7 permits
> operational abort before commit with unchanged semantic state.
>
> Suppose there is no further semantic commit after a nonterminal boundary.
> If the considered step sequence is finite, its last semantic state is
> nonterminal, contrary to the endpoint restriction. If it is infinite, its
> remaining steps are implementation-only (including waiting represented as
> stuttering); the semantic state stays unchanged and the exhibited Ready group
> remains continuously Ready, contradicting E14. Hence another semantic commit
> is attained at a finite step index. Finite aborted attempts and retries are
> allowed. Actual commits obey the fixed contract, and E13 supplies lawful
> sequential presentations of implementation-parallel commits.
>
> Each serialized commit terminates its selected group and its blocking delta
> only removes further nonterminal groups. The number of nonterminal executable
> groups is therefore a strictly decreasing natural-number measure at commit
> boundaries. There can be at most its initial value, bounded by `|Q_exec(X)|`,
> such commits. The last boundary must be terminal, since a nonterminal one
> would attain another commit. □

## Qualification

For an execution-prepared and execution-closed but non-total problem, Execution
Confluence compares terminating runs but does not assert termination.

The step-sequence convention and endpoint restriction qualify the executions
compared here; they do not redefine all semantic prefixes as terminal runs or
add a non-abandonment obligation to E14. Operational abort is not a declared
semantic failure without the exact applicable declared commit contract. No
existence of a considered execution, physical completion, recovery, delivery,
or bound on wall time, attempts or implementation-only steps is asserted.

---

**Declared prerequisites**

[Commit Group Quotient](commit-group-quotient.md) · [ETC-Valid Executor](etc-valid-executor.md) · [Execution Completeness Conditions](execution-completeness-conditions.md) · [Execution Strategy](execution-strategy.md) · [Execution-Closed Realized Problem](execution-closed-realized-problem.md) · [Failure Propagation Contract](failure-propagation-contract.md) · [Realized Execution Problem](realized-execution-problem.md) · [Semantic Commit Step](semantic-commit-step.md) · [Terminal Outcome Partition Invariance](terminal-outcome-partition-invariance.md)

**Used as a prerequisite by**

[Executor Implementation Substitutability](executor-implementation-substitutability.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
