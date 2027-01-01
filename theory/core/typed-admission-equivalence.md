[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Typed Admission Equivalence

## 1. Admission-input isomorphism

For one fixed source Pattern `P`, let `F` and `F'` be
[Complete Admission Frame](complete-admission-frame.md)s and let `K₀` and `K₀'` be their corresponding
well-formed incoming staged ledgers. An **admission-input isomorphism**

```text
ι : (F,K₀) ≅in (F',K₀')
```

is a many-sorted bijection on the fresh identifiers already present in the two
inputs such that:

```text
P, structural positions, PatternNamespace, GateKeys, and slot identities are fixed;
all committed resource occurrences and pre-existing capability identities are fixed;
SnapshotIds, policy identities, and every other non-fresh semantic input are fixed;
fresh identifier sorts, inequality, structural origin, and transaction membership are preserved;
reservations, claims, bindings, and ownership incidence are carried componentwise;
on complete-frame inputs, FreshNameState supplies have an order-preserving typed comparison witness;
on staged continuation inputs, the eligible remaining name capacities correspond by sort (Available-Count Correspondence, ACC, §1b below);
CanonicalOrders correspond and never compare raw procedure-local fresh spelling.
```

The common case has `F = F'` and differs only in names staged by an earlier
child. Transaction-local Gate frames may also correspond under `ι` when their
fresh carrier bindings differ in spelling.

**Profile immutability.** The admission-input correspondence additionally fixes `VProfileRef(P_K)` and preserves its independently validated `VStatic` witness and all profile-sensitive declaration judgments. A fresh-name renaming may transport references but cannot change the identity, view language or transform denotation of `P_K`. A different visibility profile is not typed-admission equivalent by mere graph isomorphism or fresh-name renaming. This remains distinct from comparing *completed* visibility snapshots.



**Established names versus unused supply.** The graph of `ι` fixes already represented names and their exact claims, provenance and incidence. The complete-frame order-preserving typed supply witness is frame-level evidence, not an assignment frozen on names still unused. Corresponding staged continuations instead preserve the per-sort cardinality of eligible unallocated names, together with all other input conditions; name allocations extend `ι` by exact introducing origins. No successor may collapse existing names or retrospectively rename an issued contract within one history.


### 1a. Domain-indexed transaction admission-input correspondence

Keep ordinary `ι:(F,K)≅in(F',K')` for complete-frame inputs. For two formed Gate transaction inputs of the *same structural Gate/body position*, define `ι_k : (F_g^txn,K_c) ≅in^txn (F_g^{txn′},K'_c)` only when:

```text
1. Their **base input pairs** `(F,K_g)` and `(F',K'_g)` correspond under
   the ordinary source `≅in` (with its ledger conditions and, for staged continuations, available-count correspondence), fixing
   committed resource occurrences, pre-existing capability identities,
   Pattern structure, transfer slots and static destination roles.
2. The associated GateEvaluationRef pairs transport componentwise:
     ε̂=(η,e)  ->  ε̂'=(ι(η), ι(e));
   no third fresh identity is assigned to the pair.
3. The prepared b : BoundaryTxnPlanId maps to a same-sort b′,
   preserving Gate structural origin and the unique prepared-name claim.
4. The resource Relocate overlays correspond pointwise; on the present
   fixed committed-source equivalence, R_g and R'_g are literally identical.
5. Scope_g=(ε̂,b) maps to Scope'_g. Given 3 and 4, the equality
   ι_k(RootSeed_g)=RootSeed'_g is a consequence, not an extra premise.
6. Child ledgers correspond under the CURRENT extension ι_k, including all
   newly allocated ActionOccurrenceIds, origin-tagged resource claims,
   reservations, evidence uses and staged fresh claims.
7. FrameIn projections, policy/evidence and selected profile bindings,
   committed output resolver inputs, canonical orders and availability
   comparisons transport in their lawful usage roles.
8. The domain is the Gate-flat Body_WF(g) of a well-formed directed Gate, and neither side introduces a nested Gate or
   new Gate body evidence-support constructor.
```

The relation is a many-sorted **input isomorphism** and extends the ordinary relation; it is not a claim of equality of raw fresh spellings. Every retained corresponding child step may extend `ι_k` by the structurally paired fresh names of that step. The local-view transport law quantifies over each such current extension, not only the map at the Gate entry. For complete-frame inputs the original order-preserving typed supply correspondence remains mandatory; for staged continuations ACC available-count correspondence applies. Neither permits collapsing fresh names. The generic `GateEvalContract` prepared planned-name family for current Core is `{b}` ([Gate Evaluation Occurrence](gate-evaluation-occurrence.md) §5), so no unowned extra preparation name is silently introduced.

This definition alone proves neither fold equivariance nor global query-anchor non-reuse. Those belong respectively to the generalized constructor/Fold Fresh-Name Equivariance proof and [Parallel Query Evaluation Schedule](parallel-query-evaluation-schedule.md) §4.2 and the open issued-history obligation. The full typed result relation in §§2–12 remains unchanged except where its theorems explicitly consume `≅in^txn`.


### 1b. Available-Count Correspondence (ACC)

Fix corresponding eligible typed name sets `A_σ,A′_σ` with `|A_σ|=|A′_σ|`, and an established-name map `ι`. If corresponding admitted steps retain finite disjoint new claims `C_σ,C′_σ` of equal sizes, with a bijection pairing each newly introduced name by its exact structural owner and role, then `ι` extends by those paired names and the remaining eligible sets still have equal per-sort cardinalities. This is cardinality and represented-identity transport, not an order-isomorphism of unused supplies, an allocation algorithm, a general Parallel joint witness, or an episode-issue nonreuse mechanism.

The finite case follows by equal subtraction, the infinite case by finite deletion, and injection plus origin correspondence constructs the extending map. The eligible remainder refers to actually compatible staged claims, not a speculative merger of incompatible siblings.
## 2. Transported typed admission equivalence

Let two Layer K results be produced from inputs related by `ι`:

```text
A  = (K,R,KLedger)   from (P,F,K₀)
A' = (K',R',KLedger') from (P,F',K₀').
```

They are **transported typed admission equivalent**, written:

```text
A ≃_{K,ι} A',
```

when one compatible many-sorted result isomorphism **extends `ι`** and preserves
every semantic field below.

For literally identical inputs, ordinary typed admission equivalence is the
identity-transport case:

```text
A ≃_K A'  iff  A ≃_{K,id} A'.
```

Thus the transported relation is not an illicit use of the fixed-input relation;
it is the heterogeneous relation needed to compare continuations under
isomorphic staged ledgers.

## 3. Fixed structural and pre-existing data

The correspondence fixes:

```text
source Pattern and constructor tags
structural paths, child order, and Repeat origin map
PatternNodeKeys, Atom and Gate positions, GateKeys
requirement-slot identities
all committed ResourceIds and occurrences
all pre-existing CapIds
existing observation and evidence references
SnapshotIds, policies, and verdict-interface identities
```

No procedure may replace one pre-existing token with another merely because the
two have equivalent authority profiles.

## 4. Renamable fresh identifiers

The result extension may rename, within sort:

```text
ActionOccurrenceId
GateEvaluationId
BoundaryTxnPlanId
prospective GateCrossingId claim
fresh ResourceId or CapId
fresh ObservationId, event id, record id, or reservation id
other typed plan-local names
```

It preserves freshness, inequality, structural origin, provenance incidence,
planned resource and authority incidence, and transaction membership. It may
not fuse, split, or cross identifier sorts.

## 5. Action-contract preservation

The occurrence correspondence preserves:

```text
source Atom position and ordinary locus
closed ActionSpec application
input occurrence, PatternOutputRef and FutureOutputRef bindings, including the
  Current/Planned tag and the producer role and planned occurrence of every
  prospective binding
input dispositions
planned output identities and revisions
planned V and D_res incidence
requirement-slot assignment and selected pre-existing capabilities
reservation roles and evidence references
planned authority mutations and provenance
planned projection roles, each with its reserved ProjObsIdPlan_τ(π)
  (Action Occurrence §5), and auxiliary-record roles
success, failure, and abort obligations
```

Private execution output values are not Layer K fields unless fixed declared
constants in the ActionSpec application.

## 6. Gate and boundary-plan preservation

The correspondence preserves:

```text
GateKey and presenting/receiving loci
selected local requirement matches
fixed bounded QueryInput, SnapshotId, verdict class, and VerdictRef role
transfer-slot bindings and transaction-provided carrier roles
boundary manifest and body source coverage
GateDeliveryPlanSet correspondence keyed by the fixed Xfer Deliver slots,
  preserving each closed source, destination/disclosure/provenance role, and
  support role under the result isomorphism
for each Deliver slot s of each retained plan b:
  the one GateDeliveryIdClaim_b(s), keyed by (b,s,DeliveryId), with its
    typed fresh-name supply transported under the result isomorphism;
  delivery_view_role_b(s) and the attached static GateDeliverViewSpec_g(s),
    literally equal
  DeliveryTyping_b(s) = (SourceTypingRef_b(s), v_s, w_s), with v_s and w_s
    literally equal and SourceTypingRef_b(s) fixed for a pre-existing
    committed source and transported by the result isomorphism for a
    post-closure BoundaryRecord source
for each j in StructuralRecordPlan_b:
  GateRecordObsPlan_b(j), keyed by RecordPlanRef(b,j) under the result
    isomorphism, with every non-identity Obs coordinate literally equal and
    its identity-allocation rule and origin transported
BoundaryTxnPlan structure and prospective crossing endpoints
atomic commit and abort conditions
```

These clauses are required, not decorative. Exact-frame re-admission
([Boundary Transaction Envelope](boundary-transaction-envelope.md) §8.1; Realized Execution Problem §2.0.1(ii);
Layer R Realization Contract §2.1) compares the re-derived result with the
retained one only up to this relation. A retained result whose stored `v_s`,
`w_s` or record-production values differ from the re-derived ones is therefore
**not** equivalent to it, even when the closed sources correspond and
`⟦steps_s⟧(v_s)=w_s` holds of the stored pair. View, schema and transform
values are compared literally; no view-equivalence or non-amplification
quotient is taken.

The current core is Gate-flat. The preserved relation is transaction
membership, not undefined transaction nesting.

## 7. Ledger preservation

The ledger correspondence preserves:

```text
pre-existing capability reservations
every KLedger.FreshClaims member of each GateProspectiveIds(b) (Boundary
  Transaction Envelope §10.4), keyed by its transaction, member or slot: each
  non-attestation GateRecordObsIdClaim_b(j) and each GateDeliveryIdClaim_b(s);
  none is omitted, duplicated or rebound;
every Action-contract projection identity claim ProjObsIdPlan_τ(π), keyed by
  (τ, ProjPlanRef(τ,π), ObservationId); none is omitted, duplicated or rebound;
ownable capability transfer claims, including exact live token/carrier identity,
  inducing Gate/transaction origin, transfer slot, and transfer mode
current resource-occurrence claims
planned resource claims, keyed by planned occurrence, consumer slot and producer
  role
requirement-slot and contract ownership of every claim
fresh-name sort and structural origin
success/failure/abort disposition obligations
evidence and structural bindings
Gate-flat transaction membership
```

Actual selected footprints over pre-existing tokens are fixed, not quotiented by
authority-profile similarity.

## 8. Admitted-structure preservation

The correspondence preserves admitted source coverage, Sequence order, the
complete Parallel branch family, selected Ordered Choice index, Gate body
coverage, constructor structure, and transaction boundaries.

Presence or omission of an empty child witness with empty source coverage is a
non-semantic presentation normalization.

## 9. Residual agreement

Exact residuals are literally equal under the fixed source identity:

```text
R = R'.
```

Behavioral equivalence, reassociation, optimization, or residual alpha-renaming
is insufficient.

## 10. Typed composition laws

The transported relations satisfy:

```text
identity:     A ≃_{K,id} A
inverse:      A ≃_{K,ι} B  =>  B ≃_{K,ι⁻¹} A
composition:  A ≃_{K,ι} B and B ≃_{K,κ} C
              => A ≃_{K,κ∘ι} C
restriction:  an isomorphism restricts to every closed structural child scope
amalgamation: compatible child extensions over one common input unite when
              the selected merged ledgers have disjoint newly allocated domains
```

The amalgamation premise concerns retained compatible results, not every
isolated probe. It follows from merged-ledger fresh-claim compatibility.

Ordinary `≃_K` is therefore reflexive, symmetric, and transitive.

## 11. Ignored implementation details

The quotient may ignore:

```text
matching and search algorithm
search order not reflected in the selected canonical result
memory layout and cache structure
proof-search trace and diagnostic wording
transport retries that remain one semantic Gate query
logical query instrumentation and transport realization, which are compared by separate relations
presence or omission of empty child witnesses with empty source coverage
serialization format
```

Query emission remains a real external interaction; its exclusion is registered
by the Gate Query Emission Frontier rather than mistaken for semantic equality
at that boundary.

## 12. Episode-scoped and exact-artifact transport

A typed admission-input isomorphism includes a bijection on represented `EpisodeId`s and transports every `GateEvaluationRef=(η,e)` componentwise. It may rename the two raw spellings but may not change their incidence, fuse distinct scoped references, or split one reference.

Exact evidence bindings are transported by the fixed evidence-artifact correspondence: a slot bound to artifact `a` maps to the corresponding exact artifact, not to a newly resolved artifact with an equal identifier spelling.

Boundary Transaction correspondence preserves each exact Gate-attestation structural-record plan, its `GateAttestationPlanRef`, and its prospective `GateAttestationObsIdPlan`; these may be lawfully renamed only under the owning typed identity correspondence. The same holds for every member of the prospective identity family `GateProspectiveIds(b)` ([Boundary Transaction Envelope](boundary-transaction-envelope.md) §10.4), including each `GateRecordObsIdClaim_b(j)` and `GateDeliveryIdClaim_b(s)`, keyed by its member or slot.

## Local-delivery claim correspondence

The occurrence and ledger correspondence preserves and reflects every
LocalDeliveryIdClaim of [Action Occurrence](action-occurrence.md), its declaration incidence,
cardinality and owning occurrence. Supplied values correspond under the same
coherent typed fresh-name renaming as the other FreshClaims entries.

---

**Declared prerequisites**

[Admitted Pattern Structure](admitted-pattern-structure.md) · [Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Complete Admission Frame](complete-admission-frame.md) · [Episode Scope](episode-scope.md) · [Exact Pattern Residual](exact-pattern-residual.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Pattern Structural Identity](pattern-structural-identity.md) · [Staged Admission Ledger](staged-admission-ledger.md) · [Visibility Profile Selection Contract](visibility-profile-selection-contract.md)

**Used as a prerequisite by**

[Admission Implementation Substitutability](admission-implementation-substitutability.md) · [Atomic Admission Determinacy](atomic-admission-determinacy.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Causal Execution Trace Equivalence](causal-execution-trace-equivalence.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Fold Canonicity](fold-canonicity.md) · [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) · [Gate Transaction Determinacy](gate-transaction-determinacy.md) · [Layer K Contextual Admission Semantics](layer-k-contextual-admission-semantics.md) · [Layer R Realization Contract](layer-r-realization-contract.md) · [Ordered Choice Determinacy](ordered-choice-determinacy.md) · [Parallel Bundle Determinacy](parallel-bundle-determinacy.md) · [Prospective Atom Admission Determinacy](prospective-atom-admission-determinacy.md) · [Prospective Fold Canonicity](prospective-fold-canonicity.md) · [Sequential Prefix Determinacy](sequential-prefix-determinacy.md) · [Sortwise Fresh-Name Eligibility](sortwise-fresh-name-eligibility.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
