[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Ordered Choice Determinacy

## 1. Statement

Compare an ETC-valid procedure and the canonical fold at the same desugared `OrderedChoice(P₁,...,Pₙ)` position under corresponding lawful inputs, with a fixed typed input map and corresponding inherited call baselines. Assume both traversals complete under the ordered visitation and restoration rules. At each jointly reached arm, compare the actual probe inputs, including the exclusions from each traversal's prior issues. Assume agreement on residual emptiness there and, on full admission, typed equivalence of the complete child results extending the saved input map.

Both select the same least fully admitting arm or both exhaust. Their retained Choice triples are typed-admission equivalent.

## 2. Proof

> **Proof**
> Both reach the first arm. Suppose they reach arm `i`. On full admission both stop here, with the same selected index and Empty residual. The child map extends to the Choice wrapper and its retained ledger. No later arm is probed.
>
> Otherwise both discard the tentative child result, including any partial Sequence prefix and its staged claims. Both restore the saved ledger and its correspondence. Each traversal still excludes every evaluation name it issued, including in this probe. No equality of discarded triples follows or is needed. If another arm exists, both reach it and the hypothesis applies there with their actual histories.
>
> Induction over this finite prefix gives a common winner or exhaustion. On exhaustion both return the empty admitted witness, the original Choice residual and the saved ledger. □

## 3. Evidence qualification

Changing the evidence frame may change which branch is least fully admitting.
That is a different admission input, not nondeterminism for one fixed input.

---

**Declared prerequisites**

[Canonical Lifting Fold](canonical-lifting-fold.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Exact Pattern Residual](exact-pattern-residual.md) · [Typed Admission Equivalence](typed-admission-equivalence.md)

**Used as a prerequisite by**

[Fold Canonicity](fold-canonicity.md) · [Prospective Fold Canonicity](prospective-fold-canonicity.md) · [Verdict Interface Necessity](verdict-interface-necessity.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
