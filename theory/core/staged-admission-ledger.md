[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)


# Staged Admission Ledger

## 1. Definition

A **staged admission ledger** for frame `F` is:

```text
KLedger = (
  CapReservations,
  CapabilityTransferClaims,
  ResourceClaims,
  PlannedResourceClaims,
  FreshClaims,
  ActionContracts,
  GateEvalContracts,
  BoundaryTxnPlans,
  EvidenceUses,
  StructuralBindings
)
```

It records the all-or-nothing products of successful Layer K admission steps.
It is not the committed semantic world.

## 1.1 Induced ledger coherence

A staged admission ledger is **coherent** only when every retained projection is
grounded in one exact retained staging-origin path and every retained staging origin carries
all ledger projections required by its admitted contract. Write:

```text
LedgerCoherent_F(KLedger).
```

The permitted roots of such origin paths are the retained semantic contracts and plans
already represented by the ledger:

```text
ActionContract(τ);
GateEvalContract(ε̂);
BoundaryTxnPlan(b), including its transaction-contained contracts.
```

Coherence requires at least:

```text
NO ORPHAN RESOURCE CLAIM
  every ResourceClaims entry is induced by an admitted ordinary Action contract
  or by a retained boundary transaction plan that actually claims that exact
  current resource occurrence; a transaction-root-attributed Action claim is
  induced by that retained Action contract and is identified with the exact
  enclosing boundary plan's projection at the accepted Gate merge;

NO ORPHAN PLANNED CLAIM
  every PlannedResourceClaims entry is induced by exactly one retained Action
  contract whose slot carries the exact prospective binding
  Planned(rho; tau_p, y), and tau_p is retained in the same ledger with
  beta_out^plan_{tau_p}(y) = rho;

NO ORPHAN CAPABILITY RESERVATION
  every CapReservations entry is induced by the exact retained Action/Gate/
  transaction authority footprint that selected that token and reservation role;

NO ORPHAN CAPABILITY TRANSFER CLAIM
  every CapabilityTransferClaims entry is induced by an exact ownable capability
  carrier binding of a retained Gate evaluation / Boundary Transaction plan, and
  names the exact transfer slot, carrier reference, and transfer mode;

NO ORPHAN FRESH CLAIM
  every FreshClaims entry is induced by a retained contract or plan that
  allocated or reserved that exact typed dynamic/planned identity;

BOUNDARY CAPABILITY OUTPUT CLAIM
  each retained direct capability output position (s,k,i) of BoundaryTxnPlan(b)
  induces exactly one GateCapOutClaim_b(s,k,i) in FreshClaims with the one
  CapOut^plan_b(s,k,i) value; there is no orphan, duplicate, or contained-Action
  origin for this transaction-native claim;

NO ORPHAN GATE EVIDENCE USE
  every GateEvidenceUse entry in the EvidenceUses component is induced by a
  retained GateEvalContract whose EvidenceUseMap contains that exact
  slot/artifact binding;

NO ORPHAN STRUCTURAL BINDING
  every StructuralBindings entry belongs to a retained contract or plan and
  records its exact static Pattern/Gate/slot origin;

NO ORPHAN GATE DELIVERY PLAN
  every closed Gate delivery plan belongs to one exact retained
  BoundaryTxnPlan(b), is keyed by one exact Xfer Deliver slot, and names one
  unique exact transaction source retained or contained by that same plan; no
  delivery plan may survive as an independent staged object;

TYPE-DIRECTED CONVERSE COMPLETENESS
  every retained origin has every ledger projection required for that origin
  by its own contract type.
```

The converse clause is type-directed, not a claim that every contract projects
into every ledger field. In particular:

```text
ActionContract(tau)
  projects its selected capability footprint, bound resource-use claims
  (including an exact transaction-root attribution for a lawful contained
  Relocate input), the planned resource claims of its prospective slots, fresh
  planned identities, and structural bindings. Its ordinary evidence-use family
  U_tau remains part of the Action contract itself; it is not reclassified as
  the Gate-specific EvidenceUses relation.

GateEvalContract(epsilon_hat)
  projects its local capability reservations, its exact ownable capability
  transfer claims induced by beta_xfer^plan, fresh planned names, exact
  EvidenceUseMap, and structural bindings.

BoundaryTxnPlan(b)
  grounds boundary-transfer ResourceClaims, CapabilityTransferClaims, prospective
  boundary fresh claims (including exactly one GateCapOutClaim_b(s,k,i) for
  each statically formed direct capability output position), transaction
  structural bindings, and the complete
  GateDeliveryPlanSet_b closed from its static Xfer Deliver slots; every delivery
  plan retains its exact slot and exact transaction source. Contained Action/Gate
  contracts retain their own type-specific projections inside the same atomic
  transaction root.
```

A transaction root may own nested Action/Gate contracts. Their projections are
coherent when the root and nested contracts agree on one atomic retained plan;
the rule does not require duplicating one semantic claim under both identities.

Thus ledger components are **induced views of retained staged contracts**, not
independent state fields that may be toggled separately.

Any incoming `K0` supplied to a canonical lifting call is a staged admission
ledger and therefore must satisfy `LedgerCoherent_F(K0)`.



**Gate evaluation claim projection (RED-Seq; E-ORIGIN).** A retained `GateEvalContract(ε̂)` induces exactly one `GateEvaluationId` fresh claim on its own `e`, in addition to its single planned-identity claim on `b`. No other contract or plan induces a `GateEvaluationId` claim. The staged claim is an identity of the retained contract; it does not erase the fact that issued `e` remains unavailable after an aborted or discarded probe. The `GateEvalContract` is the provisional origin root of an isolated Accepted body child ledger. `RootSeed_g` is a derived exclusion view, never an independent retained ResourceClaims row.
## 2. Capability reservations

`CapReservations` maps each live capability token selected for authority use to exactly one outstanding authority-reservation role. A token already reserved in the ledger is unavailable to an independent later candidate.

The **capability transfer claim set** `CapabilityTransferClaims` maps each exact ownable capability carrier reference bound by a retained boundary transfer to one outstanding transfer-claim role. For a live capability token, a transfer claim is mutually exclusive with every authority reservation and with every other transfer claim on that token in the same ledger. A claimed live token is therefore unavailable to an independent fresh authority match. A planned capability carrier may likewise have at most one outstanding ownable transfer claim.

A capability transfer claim is a staging lock, not a capability reservation: it does not change the token's committed `Available/Reserved/Spent` state, owner, or authority envelope, and it is not a primary `DA` contribution. Its successful disposition is supplied only by the retained Boundary Transaction plan; discarding, refusal, abort, or blockage removes the claim without publishing a transfer effect.

An authority reservation and an ownable capability transfer claim are the two
current **capability staging claim** forms. Their joint exclusivity is a staged
compatibility condition applied beside the fixed committed capability context;
it does not define a second authority context or change the local token state.

## 3. Resource-use claims

`ResourceClaims` records every current live resource occurrence claimed by an
admitted ordinary operation or boundary transfer. A claimed occurrence may not
be independently claimed again in the same ledger, including under the current
exclusive-claim rule for Borrow.

Sequential reuse after successful completion is handled by execution followed by
re-lifting.

**Gate-root/Action resource-claim identification.** A
Gate's prepared Relocate resource slot `(b,s,ρ_s)` fixes one provisional
exclusive `RootSeed_g` exclusion during its guarded-body probe; it does not by
itself insert an orphan `ResourceClaims` entry before the transaction plan is
retained. If the guarded body retains one authorized receiving-side Action input
`(τ,x)` whose canonical binding is exactly `TransactionInputRef(g,s)`, whose
source equals `ρ_s`, and whose destination role permits Borrow or Advance, the
Action induces the **ordinary** `ResourceClaims` entry on `ρ_s` required by its
contract. That entry carries exact transaction-root attribution `(b,s,τ,x)` as
part of the claim's origin; it is neither a new ledger component nor a second
semantic claim. There is at most one such retained entry per `(b,s,ρ_s)`.

For staged feasibility and branch combination this is a **normal resource-use
claim**: it appears in the same `ResourceClaims` projection inspected by Atom
step 6, Sequence, Parallel branch disjointness, Ordered Choice selection and
child-ledger merge. Its Gate-root attribution authorizes only the precise input
binding route and is **not** an exception to pairwise resource-claim
disjointness. Direct, historical, prospective, second-slot and other-resource
routes cannot adopt the exclusion merely by naming the same `ρ_s`; an
independent claim on the root occurrence is prohibited. On accepted Gate
closure, the boundary plan's `ResourceClaims` projection and this attributed
Action claim are identified as **one semantic claim** under §1.1, with both
contracts retained. If there is no Action consumer, the retained boundary plan
grounds the single claim itself. A probe that fails leaves no retained claim.
No resource effect, owner change or availability change occurs at admission.

## 3.1 Planned resource claims

```text
PlannedResourceClaims : PlannedOcc ⇀ (tau_c, x, tau_p, y)
```

records the exclusive prospective Borrow claim of a consumer contract `tau_c`
on the planned Fresh output `rho = beta_out^plan_{tau_p}(y)` of a retained
producer contract ([ActionSpec Semantic Contract](actionspec-semantic-contract.md) §5.1).

```text
one planned occurrence has at most one entry;
no occurrence is both a ResourceClaims key and a PlannedResourceClaims key;
rejected, failed and discarded probes retain no entry.
```

A planned claim is a staged conditional entitlement to one declared future use.
It is not ownership, liveness, availability or authority, and it reserves
nothing in committed state.

## 4. Fresh-name claims

`FreshClaims` reserves typed dynamic and planned carrier identities against
collision. A fresh claim does not make a planned resource or capability live.

If the containing transaction is discarded, its claims are released without
semantic history unless a later diagnostic doctrine says otherwise.

**Name-only claim.** `GateCapOutClaim_b(s,k,i) : FreshClaim[CapId]`
reserves only the typed identity `CapOut^plan_b(s,k,i)` of the specific
`CapabilityPlan_b` output position. It is owned by `BoundaryTxnPlan(b)` and
carried with that plan through child merge and realization without duplication.
It makes no capability `Available` or `Reserved`, supplies no owner or
capacity-source fact, and gives no contained Action a matchable carrier.
The output's capacity source is the bound carrier of the same slot, which
already holds one `CapabilityTransferClaims` entry (§2; Boundary Transfer
Contract §11 source containment); the name claim adds no second claim on it.
Its downstream consumer is the unique transaction-native
`BoundaryDARoleKey(b,s,k,i)` on Atomic Success, and it is released on
DeclaredFailure and blocked noncommit; that finalization is fixed by
[Realized Execution Problem](realized-execution-problem.md) §§2.3–2.4, a consumer of this ledger, not a
premise of it. It does not identify a capability transfer claim with an
independent body authority reservation; §§2 and 10 remain unchanged.

## 5. Action contracts

`ActionContracts` contains complete admitted [Action Occurrence](action-occurrence.md) contracts
grounded in committed live inputs, currently available capabilities, and fixed
evidence and policy snapshots, except for transaction-local Gate bindings and
prospective bindings (§3.1).

The ledger does not mark their planned effects as completed.

## 6. Gate evaluation contracts

`GateEvalContracts` contains prepared or accepted [Gate Evaluation Occurrence](gate-evaluation-occurrence.md)
contracts retained by successfully staged Gate constructors.

A discarded Choice, Parallel, or Gate probe leaves no retained evaluation
contract.



"Prepared or accepted" names the formation stage of a contract. An issued contract in provisional `Accepted` may seed the isolated body child ledger of its own Gate probe; that membership is provisional and is not final incorporation. A Gate evaluation contract enters a merged, published or incoming constructor ledger only through a successful constructor merge (§11). A contract whose evaluation is still `Prepared`, i.e. has not passed `Prepared -> Queried(v)` ([Gate Evaluation Occurrence](gate-evaluation-occurrence.md) §10), is part of neither.
## 7. Boundary transaction plans

`BoundaryTxnPlans` contains complete [Boundary Transaction Envelope](boundary-transaction-envelope.md) plans,
including each plan's exact `GateDeliveryPlanSet_b`. The delivery family is
prospective staged contract structure, not a committed support ledger.

No crossing, transfer, Gate-delivery support, DeliveryCommitment, destination
availability, or body primary effect exists merely because a plan is present.

## 8. Gate evidence uses

`EvidenceUses` contains exact Gate evidence-use entries:

```text
GateEvidenceUse(
  GateEvaluationRef,
  EvidenceUseSlot,
  exact_artifact,
  use_role
).
```

Every entry is the exact projection of one retained `GateEvalContract(ε̂)` and its `EvidenceUseMap_ε̂`. The artifact is the identity-bearing semantic artifact fixed in the admission frame; the ledger does not reduce the binding to `EvidenceArtifactId`, `AttestationId`, or any ambient handle.

For attestation-use slots, the typed attestation binding is the restriction of this same exact evidence map. There is no second semantic reliance channel.

A ledger that erases the episode component of `GateEvaluationRef` or replaces an exact artifact referent with an identifier-only lookup key is incoherent.

## 9. Structural bindings

`StructuralBindings` records the correspondence from contracts to static Pattern
positions, GateKeys, requirement-slot instances, and evidence-use slots.

This provenance must survive later realization.

## 10. Transaction-local exception

Inside one accepted Gate probe, a child **probe** may refer to transaction-provided
carrier roles from `F_g^txn` when:

```text
the Gate evaluation is Accepted;
the carrier is bound by Xfer(g);
the consumer belongs to the same atomic Boundary Transaction.
```

The child probe may therefore test and admit contained candidates against those
scoped bindings before destination ownership commits. The resulting child-ledger
entries are **retained or merged only if the complete Gate body admits** under the
canonical probe discipline; otherwise the child ledger and every transaction-local
reference are discarded.

Thus `complete body admits` is a retention condition on the Gate child ledger,
not a circular precondition for evaluating each contained candidate.

These references may not escape into an outer ordinary ledger as globally live
carriers.

**Provisional root-exclusion view.** For each prepared ownable live-resource
Relocate slot, a successful Gate evaluation forms the finite, exact
`RootSeed_g={(b,s,ρ_s)}` from its source bindings. It is scoped to the
*isolated guarded-body probe*, not published as an independent ledger claim or
committed state. Ordinary resource-claim matching must honor this exclusion
before an Atom is selected by Ordered Choice. Its sole exception is the first
ordinary `ResourceClaims(ρ_s)` entry **induced by a retained Action contract**
with exact attribution `(b,s,τ,x)` and an authorized `TransactionInputRef(g,s)`
route as defined in §3. The entry is retained in the ordinary child ledger only
when that branch is selected; it is never a separate `RootUse` object. A failed
branch or discarded Gate releases the provisional exclusion and all child
claims. This prevents a presenting-side
committed direct reference from independently claiming a Gate's Relocate source,
even if that committed source is otherwise locally visible.



**Exact accepted root.** A Gate evaluation lawfully in provisional `Accepted` may form the exact transaction-root exclusion for a body probe. The provisional root is not a committed owner and is not an independently retained claim. Only successful closure incorporates the Gate's own prepared `b` and its attributed authorized source claims, with no duplicate root claim.
## 11. Child ledgers

Sequence may extend the current ledger directly. Parallel, Choice, and Gate use
isolated child ledgers:

```text
probe against a ledger snapshot
validate the complete constructor result
merge on success
throw away on failure or nonselection
```

A merge is valid only when all resource, capability, fresh-name, evidence-use,
provenance, and transaction identities remain compatible and the merged result
still satisfies `LedgerCoherent_F`.

**Atomic transaction-root merge.** Merge validates the one Gate Relocate source
slot and the (optional) **ordinary attributed `ResourceClaims` entry** induced
by its single contained receiving-side Action. Verify exact occurrence, slot,
`TransactionInputRef(g,s)` route, destination role, Borrow/Advance disposition,
and single-use exclusivity. Because this claim was already visible to the Atom
and Parallel coherence checks, merge cannot discover a second retained
consumer that those checks ignored. Identify the Gate plan's projection with
the attributed Action claim under §1.1: one semantic claim, two contracts. If
there is no authorized consumer, the plan alone projects the claim. Reject an
independent conflicting claim or inconsistent attribution. `RootSeed_g` is
erased after validation; no semantic effect is committed by the merge.

## 12. Publication boundary

A successful canonical lift publishes the resulting admission ledger as Layer K
state. Publication means reservations and admitted contracts are outstanding.
It does not mean any planned primary effect has committed.

## 13. Episode and boundary-plan coherence

All Gate evaluation contracts retained by one ledger belong to the fixed episode scope of its admission frame. Any `BoundaryTxnPlan(b)` projected from an accepted Gate carries the same exact `GateEvaluationRef` as its source Gate contract.

Every distinguished Gate-attestation structural-record plan retained by a boundary transaction remains a member of that transaction's `StructuralRecordPlan_b` family and carries both its exact plan reference and its separately fixed prospective Observation artifact identity.

## Ordinary local-delivery claim retention

Every retained local-delivery declaration induces exactly one FreshClaims entry
as specified by [Action Occurrence](action-occurrence.md), including contained occurrences. Supplied
DeliveryId values are disjoint from committed identities and other retained
fresh claims of that sort. Probe rollback restores the incoming ledger. Gate
evaluation names already issued remain excluded for the episode. Success, direct failure and blocked noncommit finalize the
claim through the exact executable-group footprint under
[Realized Execution Problem](realized-execution-problem.md) §2.4.

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Complete Admission Frame](complete-admission-frame.md) · [Episode Scope](episode-scope.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Linear Use Discipline](linear-use-discipline.md)

**Used as a prerequisite by**

[Admitted Pattern Structure](admitted-pattern-structure.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Canonical Realization](canonical-realization.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Exact Pattern Residual](exact-pattern-residual.md) · [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) · [Gate Transaction-Local Resource Locality](gate-transaction-local-resource-locality.md) · [Layer K Contextual Admission Semantics](layer-k-contextual-admission-semantics.md) · [Layer K Failure and Residual Projection](layer-k-failure-and-residual-projection.md) · [Layer R Realization Contract](layer-r-realization-contract.md) · [Parallel Bundle Determinacy](parallel-bundle-determinacy.md) · [Pipeline Independence Completeness](pipeline-independence-completeness.md) · [Pipeline Readiness Completeness](pipeline-readiness-completeness.md) · [Prospective Atom Admission Determinacy](prospective-atom-admission-determinacy.md) · [Prospective Fold Canonicity](prospective-fold-canonicity.md) · [Realized Execution Problem](realized-execution-problem.md) · [Reference Realization Existence](reference-realization-existence.md) · [Sortwise Fresh-Name Eligibility](sortwise-fresh-name-eligibility.md) · [Staged Attestation Groundedness](staged-attestation-groundedness.md) · [Typed Admission Equivalence](typed-admission-equivalence.md) · [Typed Attestation Requirement](typed-attestation-requirement.md) · [Within-Episode Attestation Independence](within-episode-attestation-independence.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
