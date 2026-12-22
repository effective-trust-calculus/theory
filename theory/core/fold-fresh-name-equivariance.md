[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Fold Fresh-Name Equivariance

## 1. Purpose

After an admitted child, two valid procedures may hold ledgers that are
isomorphic rather than equal. Constructor induction therefore needs a
heterogeneous statement: the canonical fold transports an input isomorphism to
an output isomorphism.

## 2. Statement

Let

```text
ι : (F,K₀) ≅in (F',K₀')
```

be an admission-input isomorphism in the sense of
[Typed Admission Equivalence](typed-admission-equivalence.md). For every finite well-formed core Pattern `P`
in the domain-indexed scope below, under the stated source transport and
constructor feasibility hypotheses:

```text
fold_lift(P;F,K₀) ≃_{K,ι} fold_lift(P;F',K₀'),
```

and the exact residuals are literally equal.



**Domain-indexed canonical fold equivariance.** Given corresponding lawful `OrdIn` inputs, or corresponding `TxnIn_g` inputs for one fixed Gate-flat body, the canonical fold transports the established-name input relation to a typed result relation extending it, with literally equal source residuals, under source-supported policy-reader/structural reference transport. The Gate case invokes the unique `BuildTxnFrame` on corresponding prepared contracts and the transaction-domain induction hypothesis. For each reached pair of corresponding Atom inputs require two-sided existence of a complete legal name assignment for its corresponding non-name descriptor. For nonuniform policies this condition must hold at every compared continuation reached under the actual retained origin pairings; equality of total remaining capacity alone cannot propagate it. Uniform free eligibility gives the name-side test by sortwise counts. ACC transports remaining total capacities. Parallel feasibility must be a typed, renaming-invariant *semantic* predicate with two-sided existence of compatible assignments for each corresponding complete family (not just individually isomorphic branch results). No new Gate-bearing Parallel compatibility premise is discharged by the ordinary Atom amendment. This theorem does not assert that a procedure's actually issued query identifiers are episode-nonreusable or that every valid query schedule exists.
**Reached-domain qualification (AP-4).** Use the allocation part of CLF §3 throughout the compared calls. The local two-sided assignment condition covers all corresponding reached semantic proposals needed to determine selection, not only the winning proposals or paths already known to agree. In addition to ACC and the existing source-reader hypotheses, the actual selected support extensions must leave every further reached comparison in its independently established domain. Compare ordinary discarded-probe restoration under the source rules; issued Gate names retain their separate history discipline. A relation preserved by actual transitions is one sufficient discharge; explicit reached-call witnesses also suffice on a finite comparison. Matched existence alone is not sufficient for arbitrary independent selectors. A global unused-supply bijection is neither required nor, without the applicable reader, selector and continuation hypotheses, sufficient. Where body or Parallel results are followed by further calls, compare the actual resulting state, not an alternative possible assignment. The endpoint conclusion is unchanged; continuation-domain closure is an additional premise when needed.

## 3. Isomorphism closure used by the proof

Identity, inverse, composition, and structural restriction are the corresponding
many-sorted map operations. Compatible child extensions amalgamate only after a
constructor has selected a jointly compatible merged ledger. At that point the
newly retained fresh-claim domains are disjoint and every child map agrees with
`ι` on the common input, so their union is one typed bijection extending `ι`.
No claim is made that all discarded probes allocate disjoint raw spellings.

## 4. Proof

> **Proof**
> Proceed by structural induction on `P`.
>
> **Empty.** Both folds return the neutral structure over the transported input;
> no extension is required.
>
> **Atom.** Use the source-local Atom-reader transport lemma of
> [Canonical Lifting Fold](canonical-lifting-fold.md) §3 on corresponding lawful `OrdIn` or Gate-flat
> `TxnIn_g` inputs. The step-2 resolver (Pattern Carrier Reference), proposal
> formation and resource-route/locality checks, staged current/planned claims
> including applicable RootSeed attribution, and the match graph built from
> the fixed local capability context correspond. The same declared semantic
> order selects corresponding matches. The declared evidence-use/policy
> reads and fixed profile/static witness transport in their lawful usage roles;
> the source-owned derivation, authority-provenance, projection, local-delivery
> and publication checks retain their reader-transport hypotheses. This proof
> does not infer invariance of an arbitrary predicate from its being static.
>
> For the ordinary name and constraint component, the exhaustive
> Action-owned draw positions of [Action Occurrence](action-occurrence.md) §§5–6, 8 give
> corresponding demands. Check two-sided assignment existence against the
> actual allocation rules on both inputs. Under a common unrestricted
> per-sort palette this is the finite injection test against eligible capacity;
> equal capacities follow from the complete-frame comparison or staged ACC.
> Otherwise require the independent two-sided witness above. On either side a
> shortage precludes complete assignment. For existing assignments pair the
> values by their distinct typed origins and carry dependent references.
> [ActionSpec Semantic Contract](actionspec-semantic-contract.md) §7 gives `Sat(c,B)=Sat(c,ι̂ B)` for all
> ordinary slot constraints at their authorized stages, including established
> name transport. This treats lack of a supply assignment separately from
> structural rejection; it does not classify a masked first stop or fix the
> richer S26 refusal record. Together with the reader-transport premises all
> admission predicates and the existence of a complete name assignment
> correspond. The Gate-owned preparation/closure conditions remain separate.
>
> Thus the admit/refuse class agrees. [Admission Determinism](admission-determinism.md) fixes each
> side's lawful result for its own complete proposal; it is not used to infer
> equality across proposals before the above transport. On admission, pair
> the actual retained representatives by their exact origins and carry their
> dependent coordinates, extending `ι` on the newly represented support; ACC
> preserves the eligible remaining counts. On refusal, both residuals are the
> same source Atom and their incoming ledgers correspond. Any other state used by a subsequent compared call must satisfy the applicable restoration/transport hypotheses of §2 and CLF §3.
>
> **Sequence.** Apply the induction hypothesis to the first child, obtaining an
> extension `ι₁`. Equal residual syntax makes both folds stop at the same child,
> or both continue. In the latter case apply the induction hypothesis to the
> next child under `ι₁`. Finite iteration yields the final transported result.
>
> **Parallel.** Start with corresponding pre-Parallel snapshots. Pair candidate allocations of available tokens and current resource-use claims by their established maps. Each child runs in its corresponding allocated branch view. Apply the child induction hypothesis there, in both directions, for the candidate allocations under comparison. Feasibility additionally requires the stated two-sided
> complete-family assignment/merge hypothesis, including complete admission,
> pre-existing footprint compatibility, typed claim compatibility and any
> structural transaction roles. Only under that hypothesis is it invariant
> under the transport; the strict-child induction alone does not establish
> joint name realizability. Canonical family order uses no raw fresh spelling by
> [Complete Admission Frame](complete-admission-frame.md), so the least feasible families correspond.
> Use the maps of the actual coherently realized selected child derivations, justified by CLF §5 and PBD §3; amalgamate only those compatible maps as in §3, not arbitrary prior probe maps. Empty
> feasibility gives the identical whole-Parallel residual.
>
> **Ordered Choice.** Each branch pair corresponds. Full admission is exact
> residual emptiness, hence invariant. The least fully admitting structural
> index is equal and the retained branch map extends `ι`; all other probe maps
> are discarded.
>
> **Gate.** The current body is Gate-flat. Local matches, transfer-source
> bindings, GateKey, obligation identity, public fields, SnapshotId, and declared
> DeploymentSnapshotId correspond. QI-No-Fresh in [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) makes the two
> declared query values literally equal, so snapshot stability returns the same
> verdict class. Non-success yields the identical whole-Gate residual. On
> `YES`, transaction-local frames correspond under an extension of `ι`; apply
> the induction hypothesis to the body. Envelope validation uses the independently witnessed post-body legal name formation and transport conditions below, together with its source-owned typed incidence and other predicate transport. Retained plan-local names are paired by structural role; corresponding aborts return the identical Gate residual.
>
> In all cases the result map extends the input map and preserves every field of
> transported admission equivalence. Exact residual recursion never inserts a
> procedure-local fresh name, so residual equality is literal. □

**Gate closure qualification.** Corresponding prepared `(e,b)` and lawful body results do not alone establish name-feasibility agreement for newly formed Gate-native plan members. Apply the actual post-body source rules of CLF §§7.5–7.5.1 and Boundary Transaction Envelope §§8.2, 10.3–10.4, including crossing, observation/attestation and direct capability output identities as applicable. The exact existing claims and fixed prepared identities remain fixed under the current map; require two-sided legal formation and transport of actual prospective claims. Abort discards the ordinary ledger delta, not an issued evaluation. No general Gate-bearing Parallel discharge follows.

### 4.1 Gate delivery source-lookup transport

For a typed fresh-name map `ρ` preserving exact committed-structural-record
identity, immutable Observation field values, same-profile reference and
`PolicySnapshot.TransferSourceSupport` declarations, the supported Core
source lookup satisfies:

```text
Den_{P_K}(selector_s, ρ(S)) = Den_{P_K}(selector_s, S)
G2(ρ(b),P_K;F) iff G2(b,P_K;F)
```

where fresh identity coordinates are interpreted through `ρ` rather than
compared literally. Conditional on actual legal formation and corresponding supply/eligibility for each Deliver slot, `ρ` also transports the exact
`GateDeliveryIdClaim_b(s)` and its typed supply to the corresponding claim
for `ρ(b)`; the BTE §8.2 / CLF §7.5.1 name-supply check is invariant. This
introduces no committed delivery identity at Layer K. The argument is by cases on `BoundArtifact` (committed
metadata transported) and `BoundaryRecord` (record plan member reference and
production template transported). It does not cover `ContainedProjection`
until its source owner supplies complete typing. The conclusion requires
S27's record-member injectivity and S29's typed transaction-local frame
transport for the general Gate-body case; it is not a proof of either premise.



**S29 canonical structural cases.** Gate-free Atom and Sequence cases transport every source-owned reader and use ACC together with the independently established reached allocation comparisons on retained staged continuations. Ordered Choice discards the maps of unselected branches; Parallel merges only compatible selected-family maps, under the explicitly stated joint feasibility/realizability premise. For a Gate reached at an ordinary input, pair locally prepared `(e,b)` by sort and origin, construct the unique corresponding `BuildTxnFrame` inputs, and use the Gate-flat body induction hypothesis. The Gate case inherits the G1/G2 and Deliver exact-record transport clauses. This is canonical-to-canonical typed transport, not proof that issued identities are never reused within an actual episode or that general Parallel candidate selection is realizable.
## 5. Corollaries

Under the applicable §2 and §4 premises, the lemma supplies:

```text
Sequence continuation across isomorphic child ledgers;
Parallel feasible-family and selected-merge invariance;
Gate-body continuation across isomorphic transaction-local frames;
compatible child-map amalgamation in Fold Canonicity.
```

## 6. Scope

This is a Layer K meta-property. It neither proves canonicity by itself nor
renames pre-existing semantic identities. Layer R consumes one fixed admitted
result; Layer E uses its own causal trace equivalence.

## 7. Query-instrumentation boundary

This lemma continues to prove equivariance of the ordinary retained fold.
Fresh-name transport for logical query families, `PotQ`, `PotQ^loc`, `SelQ`, and
`ReachQ[SQ]` is established by the companion
[Query Instrumentation Finiteness and Canonicity](query-instrumentation-finiteness-and-canonicity.md) theorem.

## 8. Scoped-reference case

The equivariance proof treats the frame `EpisodeId` as a renamable fresh input scope and each `GateEvaluationRef=(η,e)` as a typed pair. The induction transports both coordinates together and preserves their incidence.

Because the fold carries exact evidence artifacts rather than re-resolving names, the evidence-use part of the induction uses the fixed evidence-artifact bijection. No new semantic choice is introduced by scoped references.

Therefore the theorem retains its existing strength: raw fresh spellings may vary, but the admitted Pattern, residual, authority use, Gate/Boundary structure, exact evidence reliance, and protected identity/provenance account correspond under the typed admission equivalence.

## 9. Prospective bindings

The theorem extends to Gate-free Patterns containing `FutureOutputRef`
([Prospective Fold Canonicity](prospective-fold-canonicity.md)). The admission-input isomorphism `ι` fixes the
root baseline `B` as part of `K₀` and the committed output history as part of
`F`.

A prospective binding names a producer output identity allocated in the same
call. Its image under the result map is the image of that allocation, and its
planned claim is transported componentwise. Prospective resolution and the
prospective admission tests depend on the planned occurrence only through its
producer role, type, locus, tag and claim status. They never depend on its raw
spelling ([Complete Admission Frame](complete-admission-frame.md) §8). The Atom case of §4 therefore goes
through unchanged.

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Admission Determinism](admission-determinism.md) · [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Complete Admission Frame](complete-admission-frame.md) · [Episode Scope](episode-scope.md) · [Exact Pattern Residual](exact-pattern-residual.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Pattern Grammar](pattern-grammar.md) · [Staged Admission Ledger](staged-admission-ledger.md) · [Typed Admission Equivalence](typed-admission-equivalence.md)

**Used as a prerequisite by**

[Fold Canonicity](fold-canonicity.md) · [Gate Transaction Determinacy](gate-transaction-determinacy.md) · [Lifting Termination and Decidability](lifting-termination-and-decidability.md) · [Parallel Bundle Determinacy](parallel-bundle-determinacy.md) · [Prospective Fold Canonicity](prospective-fold-canonicity.md) · [Query Instrumentation Finiteness and Canonicity](query-instrumentation-finiteness-and-canonicity.md) · [Sequential Prefix Determinacy](sequential-prefix-determinacy.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
