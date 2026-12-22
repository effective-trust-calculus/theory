[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Pipeline Independence Completeness

## 1. Purpose

[Execution Footprint and Independence](execution-footprint-and-independence.md) correctly refuses to infer semantic
independence from quotient incomparability alone. This lemma proves the missing
converse for problems actually produced by the Layer K -> Layer R pipeline,
without assuming conflict completeness in the statement.

**SQ6-R3 realization-proof call-site qualification.** When this note invokes [Realization Soundness](realization-soundness.md) for a pipeline-derived execution, it uses the following statement: a result validly admitted under `AFrame[P_K]` is never rejected by canonical realization on typing grounds, every emitted item is typed and source-licensed, and every validated successful realization under a well-formed profile-continuous frame satisfies the preservation clauses. The existence of a successful realization is not imported: it remains a premise of any argument that needs it (for the selected reference realization frame it is discharged by [Reference Realization Existence](reference-realization-existence.md); for any other frame it remains a premise). The matching `EAIn.RTypingCert` binds the realized result. Readiness and execution-closure premises remain separate, and no visibility snapshot is inferred from a sound graph. Claims about raw executor states without an `EAIn` certificate retain their existing raw scope and do not recover a profile identity.

## 2. Statement

Let `X = (F,Sigma_0,Theta,Phi_fail)` be a raw well-formed
**pipeline-derived** [Realized Execution Problem](realized-execution-problem.md).

Then for all distinct executable groups `q,r`:

```text
q and r incomparable in F_cg  =>  Ind_X(q,r).
```

Thus every pipeline-derived problem satisfies the conflict-completeness clause
of [Execution Completeness Conditions](execution-completeness-conditions.md).

## 3. Proof

> **Proof**
> Fix quotient-incomparable executable groups `q,r`.
>
> By the definition of pipeline-derived in [Realized Execution Problem](realized-execution-problem.md), `F`
> is produced by a realization-sound Layer R construction over one admitted
> Layer K result and `Theta` agrees with the admitted origins and realization
> footprints. [Realization Soundness](realization-soundness.md) clause 3 already proves that every
> dependency and typed carriage relation used downstream is explicit in `F`.
> No additional explicit-dependency premise is required.
>
> **Capabilities.** Their capability read/disposition families are inherited
> from one merged staged ledger. [Staged Admission Ledger](staged-admission-ledger.md) §2 permits at most
> one outstanding linear staging claim on one live token across authority
> reservation and ownable capability transfer, and forbids overlap between the
> two claim classes. Every successful capability mutation or relocation in
> `Theta` is rooted in the corresponding retained claim. Any lawful shared
> read-only authority fact is modeled as an immutable view, not as two token
> dispositions. Hence no capability mutation/read conflict crosses the groups.
>
> **Resource occurrences and owner loci.** Retire, Advance, Consume, and every
> owner-locus mutation require exclusive claims. The staged ledger uses
> exclusive claims: a claimed occurrence may not be independently
> claimed again, including under Borrow. Therefore neither group writes an
> occurrence or owner-locus cell read or written by the other.
>
> **Prospectively bound occurrences.** Let `ρ` be the planned Fresh output of
> producer `τ_p`, claimed by consumer `τ_c` ([Staged Admission Ledger](staged-admission-ledger.md) §3.1).
> No other group's contract names `ρ`. A current binding resolves only to an
> occurrence committed before admission, and `Σ_committed` excludes the
> episode's planned outputs ([Complete Admission Frame](complete-admission-frame.md) §2). A second planned
> binding is excluded by claim exclusivity. Every other output is a distinct
> fresh identity or the successor of a different input. Hence only `τ_p`'s
> group writes `ρ` and `Σ_C(ρ)`, and only `τ_c`'s group reads them. These two
> groups are comparable ([Planned Supply Order Redundancy](planned-supply-order-redundancy.md)).
>
> **Fresh identities.** Planned resource outputs, Observation Artifacts,
> DeliveryCommitments, carrier-presentation records, event identities, and
> prospective crossing names appear as unique typed claims in the merged staged
> ledger. Compatibility of the selected admitted family forbids duplicate
> claims. Their published identity supports are therefore disjoint; no
> assumption about raw per-probe spellings is used.
>
> **Additive record families.** Events, derivation facts, Observation Artifacts,
> committed carriage support, Base-support records, DeliveryCommitments,
> provenance facts, and crossings are modeled at per-record identity granularity
> by [Commit Contract Event Schema](commit-contract-event-schema.md). Appending distinct identified records is
> not a conflicting write to one monolithic store.
>
> **Reads and carriage.** An admitted carrier reference of `r` resolves only
> through `r`'s own pre-existing inputs or a represented producer. If the
> producer belongs to `q`, realization completeness supplies a dependency and
> typed carriage path from `q` to `r`, hence `q <_cg r`, contrary to
> incomparability. The same argument covers resource outputs, Observation
> Artifacts, boundary records, declared provenance, and any source view whose
> availability is consumed by `r`.
>
> A DeliveryCommitment record may exist without being effective. When `r`
> normatively consumes the resulting available view, the source support belongs
> to `Read_r` and the producer dependency is explicit. The least availability
> closure therefore introduces no hidden semantic read or write.
>
> **Failure scopes.** `FailScope_q` may contain descendants of `q`, including
> descendants also reachable from `r`; overlap of descendant cones is permitted.
> Independence requires only that neither incomparable group lies in the
> other's failure cone and that failure updates compose by the monotone
> source-indexed semantics of [Failure Propagation Contract](failure-propagation-contract.md). Both hold.
>
> **Atomicity and delivery support.** Commit-group quotient well-formedness
> forbids atomic re-entry. Every carrier transfer, presentation, delivery
> commitment, or boundary publication used by another group induces an explicit
> quotient dependency. No hidden atomic or visibility-support conflict remains.
>
> **No residual mutable store.** [ActionSpec Semantic Contract](actionspec-semantic-contract.md) and the closed
> represented effect surface require every normative read and write to inhabit
> one of the typed carrier, authority, observation, boundary, failure, or record
> families checked above. A free-standing shared register such as the audit
> countermodel's `z` is not a lawful hidden semantic location in a
> pipeline-derived problem.
>
> Every conjunct of `Ind_X(q,r)` therefore holds. □

## 4. Boundary

This is a K/R-to-E soundness bridge. It does not assert that an arbitrary
hand-built raw problem is conflict complete, prove confluence or termination,
or select a visibility profile.

---

**Declared prerequisites**

[ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Closed ETC Primary Effect Signature](closed-etc-primary-effect-signature.md) · [Commit Contract Event Schema](commit-contract-event-schema.md) · [Commit Group Quotient](commit-group-quotient.md) · [Execution Footprint and Independence](execution-footprint-and-independence.md) · [Failure Propagation Contract](failure-propagation-contract.md) · [FlowGraph Well-Formedness](flowgraph-well-formedness.md) · [Linear Use Discipline](linear-use-discipline.md) · [Planned Supply Order Redundancy](planned-supply-order-redundancy.md) · [Realization Footprint](realization-footprint.md) · [Realization Soundness](realization-soundness.md) · [Realized Execution Problem](realized-execution-problem.md) · [Reference Realization Existence](reference-realization-existence.md) · [Staged Admission Ledger](staged-admission-ledger.md) · [Typed Delivery](typed-delivery.md) · [Unique Ownership](unique-ownership.md)

**Used as a prerequisite by**

[Pipeline Execution Preparedness](pipeline-execution-preparedness.md) · [Pipeline Readiness Completeness](pipeline-readiness-completeness.md) · [Prospective Binding Execution Adequacy](prospective-binding-execution-adequacy.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
