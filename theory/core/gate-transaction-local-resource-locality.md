[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)


# Gate Transaction-Local Resource Locality

## 1. Statement

Fix one accepted Gate probe with the two-locus frame `F_g^txn = BuildTxnFrame(F,GateEvalContract(ε̂))`.
Let exact current live resource occurrence `rho=(r,k)` be bound by the Gate's
declared transfer contract as a receiving-side carrier at `lambda+`.

Let `x@lambda+` be a contained ordinary candidate in that same atomic [Boundary Transaction Envelope](boundary-transaction-envelope.md), **whose declared input is the authorized `TransactionInputRef(g,s)`** resolved to `rho` and whose disposition is licensed by `d_s`. Let `A_x` be the [Local Admission Comparison View](local-admission-comparison-view.md) derived from the exact `F_g^txn` and current Gate child ledger.

Then:

```text
ResourceLocal_{A_x}(rho,lambda+).
```

This may hold while the committed state still satisfies:

```text
owns_{Sigma_committed}(lambda-,r).
```

Destination ownership need not have committed yet.



**S29 route-qualified receiving locality.** A relocated resource at `λ⁺` is available for a contained Action's same-transaction Borrow/Advance only through the exact authorized resolved `TransactionInputRef(g,s)` route, for the transfer slot and destination role `d_s` declared by the accepted Gate. A direct `ResourceOccurrenceRef` with the same denotation does not acquire receiving permission from being in the same envelope. Such an unauthorized direct-route use fails locality as `OwnershipOrLivenessRefusal` at the Atom locality check, before attempting independent root-claim attribution. The overlay grants no committed ownership, capability, or evidence support.
## 2. Proof

[Complete Admission Frame](complete-admission-frame.md) §10 constructs `F_g^txn=(F,Ovl_g,Scope_g)` from the unchanged complete frame and the accepted exact prepared Gate contract. At `λ⁺`, `Ovl_g` presents only the prepared live-resource Relocate roles, without transferring committed ownership or adding capabilities. The candidate's `Sigma_A` is this scoped local semantic-state presentation, and its `transaction_view_A` is derived from `Scope_g` and the current child ledger. By [Local Admission Comparison View](local-admission-comparison-view.md) §2 and [Ordinary Resource Locality](ordinary-resource-locality.md) §2.2, the receiving-locality conditions hold **only** for the exact resolved `TransactionInputRef(g,s)` whose disposition role is authorized; the same-denotation direct route is not licensed.

[Staged Admission Ledger](staged-admission-ledger.md) section 10 separates child-probe usability from
retention. A contained candidate may use the receiving carrier when the Gate
evaluation is Accepted, the carrier is bound by `Xfer(g)`, and the consumer
belongs to the same atomic Boundary Transaction. `Xfer(g)` supplies the declared
carrier role; `transaction_view_A` supplies the staged same-transaction
permission/scope under which this candidate may use the receiving binding carried
by `Sigma_A`.

The same section makes complete-body admission a **retention** condition on the
child ledger rather than a precondition of the individual candidate admission.
This matches [Canonical Lifting Fold](canonical-lifting-fold.md) sections 7.4-7.5 and [Staged Admission Ledger](staged-admission-ledger.md) section 11: the Gate body is folded in an isolated child ledger, the
probe is discarded if the body does not fully admit, and the child ledger is
merged only after the complete Gate transaction plan validates. The
transaction-local branch therefore licenses candidate admission inside the probe
without circularly assuming that the whole body already admits.

No committed destination ownership is inferred. □

## 3. Commit and discard

If the complete Boundary Transaction commits and its
`ResourcePlacementPlan_b` relocates `r` from `lambda-` to `lambda+`,
[Boundary Transaction Envelope](boundary-transaction-envelope.md) changes the unique owner locus **on commit**
while preserving the same current occurrence when the relocation is revision-free.

A later ordinary committed admission view therefore satisfies the committed
branch:

```text
current(r)=rho
and
owns(lambda+,r).
```

If the Gate probe is discarded or the transaction does not commit, the
transaction-local receiving binding disappears with the probe and no destination
owner-locus change follows.

Thus:

```text
transaction-local receiving locality
  --commit of declared relocation-->
committed owner-locus locality

transaction-local receiving locality
  --discard/noncommit-->
no destination committed locality.
```

**Advance variant (S20 RS-(E) source successor).** If the accepted destination-role
use is an Action `Advance` of `ρ=(r,k)` and the entire enclosing Atomic group
commits, the unique ownership poststate is `owns(λ⁺,r)` and the *current*
resource occurrence is `(r,k+1)`, as fixed by the contained Action's `V` plan.
The Gate placement and the contained Action's output-owner clause both
assign owner `λ⁺`, while only the Action contributes the version and content
transition. No precommit receiving ownership is inferred; failure/discard
leaves neither effect. This is distinct from the revision-free case above.

**Proof of the Advance variant.** Step 6 of the repaired Canonical Lifting Fold
permits one transaction-root-attributed Action `ResourceClaims` entry only via
the receiving-side slot and Borrow/Advance destination role. The contained
`Advance` therefore has `loc(τ)=λ⁺`. In the *single atomic* Semantic Commit
Step, §2.1 assigns `owns(loc(τ),r)` for the Action output, and §3 assigns
`owns(λ⁺,r)` for the Gate's Relocate placement. These are equal owner writes,
so Unique Ownership §2 is respected. Semantic Commit Step §§2.1 and 5
allocate the sole version/current-content update from the Action, while the
Gate's plan adds no separate version successor. The Atomic transaction
publishes both compatible components on Success, or neither on noncommit.
This proves the asserted poststate conditional on successful commit; it does
not prove that a successful Layer E execution exists. □ Terminal `Retire` via the same
Relocate receiving slot is not admitted under Boundary Transfer Contract §3.

## 4. Nonclaims

The theorem does not:

```text
publish destination ownership before commit;
make the carrier globally usable at lambda+;
permit the binding outside the same atomic transaction;
introduce a second committed resource-placement coordinate;
make a Semantic View available;
or grant capability authority.
```

## 5. Layering and bridge disposition

The Gate-specific relocation and commit argument lives here rather than in
[Ordinary Resource Locality](ordinary-resource-locality.md) so the root admission-locality definition does not
acquire [Boundary Transfer Contract](boundary-transfer-contract.md) as a transitive premise merely to state the
ordinary committed branch.

This theorem is intentionally a downstream Current Theory bridge with no
Current Theory `used_by` edge. `Ordinary Resource Locality` may cite it under
`see_also`, but cannot depend on it without reversing the intended dependency
direction. Research closure may cite this theorem directly when it needs the
Gate witness for the transaction-local branch.

---

**Declared prerequisites**

[Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Boundary Transfer Contract](boundary-transfer-contract.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Complete Admission Frame](complete-admission-frame.md) · [Local Admission Comparison View](local-admission-comparison-view.md) · [Ordinary Resource Locality](ordinary-resource-locality.md) · [Semantic Commit Step](semantic-commit-step.md) · [Staged Admission Ledger](staged-admission-ledger.md)

**Used as a prerequisite by**

None declared

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
