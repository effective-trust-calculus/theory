[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Ordered Choice Determinacy

## 1. Statement

Assume an ETC-valid procedure `L` agrees with the canonical fold on every strict
branch of:

```text
OrderedChoice(P₁,...,Pₙ).
```

Then both procedures select the same least fully admitting branch, or both return
the original Choice when no branch fully admits.

## 2. Proof

> **Proof**
> Every branch is probed against the same fixed pre-Choice `(F,K₀)`. By the
> induction hypotheses, both procedures agree on whether each branch fully
> admits and on the branch result up to typed admission equivalence.
>
> The Ordered Choice rule selects the least index in that fixed full-admission
> set. Therefore both procedures select the same index.
>
> Transactional probing requires every earlier failed or partial probe and every
> later unchosen probe to leave no reservation, Gate evaluation, fresh-name
> claim, planned resource claim, or admitted contract. Thus both retained ledgers are equivalent to the
> selected branch ledger alone.
>
> If the full-admission set is empty, both procedures discard every probe and
> return the original Choice with unchanged ledger.
>
> Exact residual semantics gives `Empty` after selection and the whole original
> Choice after total failure. Hence the results are typed admission equivalent. □



Transactional probing requires every earlier failed or partial probe and every later unchosen probe to leave no reservation, Gate evaluation, fresh-name claim, planned resource claim, or admitted contract. Thus both retained ledgers are equivalent to the selected branch ledger alone.
## 3. Evidence qualification

Changing the evidence frame may change which branch is least fully admitting.
That is a different admission input, not nondeterminism for one fixed input.

---

**Declared prerequisites**

[Canonical Lifting Fold](canonical-lifting-fold.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Exact Pattern Residual](exact-pattern-residual.md) · [Typed Admission Equivalence](typed-admission-equivalence.md)

**Used as a prerequisite by**

[Fold Canonicity](fold-canonicity.md) · [Prospective Fold Canonicity](prospective-fold-canonicity.md) · [Verdict Interface Necessity](verdict-interface-necessity.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
