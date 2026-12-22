[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Selected-Family Query Support

## 1. Definition

For one Parallel input with nonempty feasible-family set, let:

```text
a* = the canonical least feasible complete family
```

under the fixed `CanonicalOrders` of the complete admission frame.

Define `SelectedSupport(P;F,K,V)` recursively. Outside Parallel it uses the
exact constructor-semantic family. At a nested Parallel it uses that
constructor's selected-family support.

The **Selected-Family Query Support** is:

```text
SelQ(P;F,K0,V)
  = ||_Q[i=1..n]
      SelectedSupport(Pi;F_i^a*,K0_i^a*,V).
```

If the feasible-family set is empty, `SelQ` is undefined or represented by an
explicit `NoSelectedFamily` result rather than the empty family.

## 2. Meaning

`SelQ` records the logical query support internal to the canonical retained
Parallel family.

It includes queries discarded by inner constructors inside a selected branch,
but it excludes queries arising only from losing complete candidates or
incomplete backtracking states.

## 3. Determinacy

For a fixed actually supplied complete-family selection and its lawful instrumented branch judgments, the displayed definition determines `SelQ`. Across distinct procedures, [Parallel Bundle Determinacy](parallel-bundle-determinacy.md) gives selected-family agreement only on its stated comparison domain; a Gate-bearing family needs its own established family/issuance comparison. In addition, the actual candidate-local instrumented judgments must have corresponding query supports, including discarded inner probes, under the applicable reached-continuation and issuance premises. Typed equivalence of retained `(K,R,K₁)` alone does not establish equality of that query history. Under those conditions `SelQ` transports by the declared Logical Gate Query Family isomorphism. This definition supplies neither a solver nor a new Gate-bearing family theorem.

## 4. Scope

`SelQ` supports:

```text
correspondence with the retained admitted Parallel structure;
query support of the selected semantic family;
and comparisons restricted to retained-family behavior.
```

It is not the complete evaluator-facing history of arbitrary admission
procedures.

---

**Declared prerequisites**

[Complete-Candidate Potential Query Envelope](complete-candidate-potential-query-envelope.md) · [Logical Gate Query Family](logical-gate-query-family.md) · [Parallel Bundle Determinacy](parallel-bundle-determinacy.md)

**Used as a prerequisite by**

[Parallel Query Evaluation Schedule](parallel-query-evaluation-schedule.md) · [Query Instrumentation Finiteness and Canonicity](query-instrumentation-finiteness-and-canonicity.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
