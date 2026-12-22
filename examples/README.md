[Home](../README.md) · [Reading paths](../theory/core/README.md) · [Terms](../reference/TERMS.md) · [Sources](../reference/README.md)

# Two experiments in ETC

Start with [the measurement story](../docs/WALKTHROUGH.md) or try either experiment directly. The first uses a finite research model under review. The second follows a Core construction.

## 1. Which jobs depend on calibration?

**Try it.** Download [order.html](demos/order.html) and open it in a browser. It runs offline. The table below also gives the experiment on paper.

A lab runs four jobs. Calibration A precedes analyses B and C, which are unordered relative to each other. Both precede publication D. The arrows specify prerequisites for success. No payload path is implied.

Imagine B and C are both set to fail if attempted. A succeeds, both analyses fail, and D is blocked. There are two causes for D’s blockage. Now also set A to fail. How many failures will be recorded?

**One.** B and C never run. A is now the sole failed group. The [Failure Propagation Contract](../theory/core/failure-propagation-contract.md) §§2–4 distinguishes committed failure facts from blocked descendants. A group blocked by two distinct failed sources has a record for each source.

### Turn the question around

Hide the arrows. For reconstruction the observer sees only which jobs succeeded. A blocking record with a path or predecessor witness could reveal additional structure. Assume a fixed finite acyclic order, reliable observations of the complete success set, no retries and no other causes of failure. Every eligible job runs. In each counterfactual trial exactly one job will fail if reached.

| Potential failure | Successful jobs | Failed or blocked |
|---|---|---|
| A | none | A, B, C, D |
| B | A, C | B, D |
| C | A, B | C, D |
| D | A, B, C | D |

For a trial at x, every predecessor succeeds. Job x fails and exactly its descendants block. Cross x off the last column to read its strict successors. Four trials recover five ordered pairs.

**Which arrows can these trials miss?** Add a direct arrow from A to D. The table stays identical. So do the outcomes for all combinations of potential failures. The trials recover reachability, while the two edge lists remain indistinguishable. Change the retry policy, the observation interface or the fixed order and the inference needs a new argument.

The extra assumptions that make these trials possible belong to this example. Core does not give an observer permission to induce failures or inspect every outcome.

## 2. A crossing with nothing to transfer

Suppose an ordinary action succeeds and makes no primary contribution. Now put the empty action inside a successful Gate transaction between distinct loci. Choose empty transfer and delivery plans and produce no attestation. Does the second execution still have empty primary support?

**No.** ETC counts a successful crossing record as a primary effect, labeled DC. The construction below realizes DC with all the other primary effects absent. If we compared only transferred payloads, the two cases would look alike.

| Constructed case | Nonempty coordinates | Reason |
|---|---|---|
| Empty ordinary success | none | Success alone requires no primary contribution. |
| Fresh output with no predecessor | LS | A resource lineage begins. |
| Borrowed input related to a fresh output | LC | The new output has a predecessor. The borrowed input is not retired. |
| Borrowed input with only a classified projection | PO | A projection artifact appears without a lineage event. |
| Empty action inside the successful crossing | DC | The boundary record exists even with an empty transfer plan. |
| The derived-output case inside that crossing | LC, DC | The contained action and the crossing contribute separately. |

### From six cases to sixty-four

Take five fragments with disjoint roles and slots. Choose any combination of the fresh output, a retirement without successor (LE), the lineage relation, a capability transformation (DA) and the projection. The construction supplies the matching authority and semantic setting. A capability reservation by itself contributes no DA mutation. The Gate construction then adds DC to any one of the 32 ordinary supports. Its crossing record is distinct from a projection artifact.

Run the accompanying [support calculation](demos/support.py) with Python 3.9 or later from this document’s directory.

```sh
python3 demos/support.py
```

The script checks the projected families of the simplified examples, including the predecessor and retirement tests. The proof that suitable admitted, realized and successful objects exist is the substantial step. Read [Current-Core Generator Support Realizability](../theory/core/current-core-generator-support-realizability.md) §§2–6 for the disjoint gadgets, restricted point interpretation, identity sources, authority assignments and exact crossing record. The script does not implement admission, execution or those formation checks.

### Why the singletons matter

First choose a comparison that preserves each of the six coordinates. Pick any coordinate. Its pure witness has that coordinate nonempty. Every finite trace built without that coordinate leaves it empty under the trace projection. An equivalence that preserves each coordinate cannot identify the two. This explains both the strength and the limit of [Six-Coordinate Irredundancy](../theory/core/six-coordinate-irredundancy.md). A coarser observer who forgets coordinates poses a different question.

[What Core establishes](../docs/CLAIMS_AND_LIMITS.md) · [Research directions](../research/README.md)


[Home](../README.md) · [Reading paths](../theory/core/README.md) · [Terms](../reference/TERMS.md) · [Sources](../reference/README.md)
