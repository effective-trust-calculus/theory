[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Visibility Snapshot Invariance

## 1. Statement

Fix:

```text
one execution-closed realized problem X;
one lawful visibility interpretation P;
one fixed finite Visibility Seed VisSeed;
one fixed family D_vis of application and deployment visibility declarations.
```

For each run supply `R_hist_i` as defined by Visibility Snapshot §§10–11 (empty where unused). Where an actual historical delivered-subject reference requires that evidence, it must establish the same independently justified historical source correspondence under the transport of the actual citation, origin, typing and committed delivery/support correspondence. Both snapshot constructions must meet the applicable formation and reference-validation conditions. This is not a new premise for histories without such references, nor a consequence of execution confluence that authentic external evidence is accessible.

Two terminating semantic runs of ETC-valid executors for `X` induce
evidence-preserving equivalent final Visibility Snapshots:

```text
VS1 ≅_P VS2.
```

## 2. Preserved semantic surface

The equivalence preserves, up to the permitted typed renaming and profile
relations:

```text
committed semantic origins and commit-group roles
successful and declared-failure outcomes
committed carriage support
source-indexed Base sources and Base facts
Produced Observation Artifacts
DeliveryCommitments
Successful Gate Crossing references
validated exact historical subject/origin correspondence where applicable
view meanings and locus assignments
```

It need not preserve:

```text
scheduler linearization
map order
worklist order
raw realization allocation names
stored versus reconstructed support-presentation evidence for the same committed support anchor
one witness encoding rather than another transport-equivalent encoding under the induced carriage-support representation frame
```

## 3. Proof

> **Proof**
> [Execution Confluence](execution-confluence.md) gives equivalent terminal semantic outcomes for the
> same execution-closed problem under the execution-strategy variation permitted
> by the hypotheses of [Execution Confluence](execution-confluence.md).
> Let `phi_exec` witness the resulting [Causal Execution Trace Equivalence](causal-execution-trace-equivalence.md).
> It preserves the typed committed origins, actual support anchors, carriage
> roles, Observation Artifact productions, profile-neutral Base-support source
> roles, boundary crossings, deliveries, loci, and causal support needed by the
> visibility handoff.
>
> The committed support anchors/cores themselves therefore correspond under
> `phi_exec`. Let `R_exec` be the restriction of `phi_exec` to its corresponding committed
> support anchors. By the
> support-core preservation and identity/inverse/composition laws recorded in
> [Visibility Snapshot Equivalence](visibility-snapshot-equivalence.md) and [Committed Carriage Support](committed-carriage-support.md), this is
> the carriage-support representation frame used for the support-presentation
> comparison; it is not inferred from witness similarity.
>
> After fixing `P`, a snapshot builder may store or reconstruct a different
> carriage-support presentation witness for the corresponding committed anchor.
> [Visibility Snapshot Support-Presentation Invariance](visibility-snapshot-support-presentation-invariance.md) proves that replacing
> only such `~=carry[P,R_exec]`-related support presentations, holding all non-support inputs and the validated historical reference propositions fixed or transported, cannot change the resulting snapshot.
>
> Separately, `VisSeed` and `D_vis` are fixed literally. [Visibility Base Source Exactness and Transport](visibility-base-source-exactness-and-transport.md) restricts `phi_exec` to every committed Base-eligible
> source role, uses identity on the seed/declaration roles, and proves that
> `BaseInterpret_P` yields corresponding source-indexed Base facts with no
> invented, omitted, rematched, or delivery-relabelled Base occurrence.
>
> Observation production, DeliveryCommitments, Gate outcomes, loci, views, and
> their committed origins are already preserved by the execution/trace
> correspondence. In the historical-reference case the fixed independently
> established origin/subject correspondence is preserved by the supplied exact
> reference-validation evidence and the transported committed citation and
> support. Its witness encoding may vary; neither run invents a source,
> rematches it by view, or inserts an earlier event into the current prefix.
> Therefore
>
> ```text
> BuildVisibility_P(VisSeed,D_vis,H1,K_rest1;W_H1,R_hist_1)
>   ≅_P
> BuildVisibility_P(VisSeed,D_vis,H2,K_rest2;W_H2,R_hist_2).
> ```
>
> [Local View Availability](local-view-availability.md) is the least closure of the now-corresponding Base
> facts and DeliveryCommitments, so no further implementation choice remains in
> availability propagation. The resulting snapshots satisfy every clause of
> [Visibility Snapshot Equivalence](visibility-snapshot-equivalence.md). □

### 3.1 Exact crossing-manifest source references (M-EXACT)

The `phi_exec` supplied by execution confluence preserves the complete
committed crossing fact, including `Disc(χ)` and every exact source reference
inside its bound `Manifest_χ`. In the same fixed execution problem, an entry
with source `BoundaryRecord(RecordPlanRef(b,j))` remains attached to the same
retained plan member, transported only by the **existing** typed
execution/source correspondence. The visibility interpretation does not choose
another `j`, reconstruct identity from a schema or equal view, or supply a
new manifest-specific source map.

This exact correspondence is a protected part of the committed boundary
support already compared in `Visibility Snapshot Equivalence` §5. It is
preserved before profile-relative Base interpretation, carriage-support
presentation transport and least availability closure. A different witness
presentation cannot erase an identity mismatch in the committed manifest.

Neither `Disc(χ)` nor its exact member-reference field automatically
introduces `Base` or availability. This argument proves transport of semantic
support, **not** that every permitted presentation of a crossing or manifest
hides the reference or its equality information. PS-M remains an independent
presentation-disclosure obligation, and W1-NOLEAK-Δ remains subject to its
no-new-Base and history-extension premises.

The item citation inside each committed DeliveryCommitment's `boundary_refs`
([Typed Delivery](typed-delivery.md) §7.1) is transported by the same `phi_exec`, as the closed
source of its plan, before any profile-relative interpretation. Visibility does
not rematch it by view or schema. Its presentation is covered by the same open
PS-M obligation.

## 4. Fixed-profile qualification

The corollary compares executions under the same selected lawful profile, the
same fixed Visibility Seed, and the same application/deployment declaration
family `D_vis`.

Two different lawful profiles may intentionally represent different view
vocabularies or Base introductions. Their snapshots require a separately stated
cross-profile translation theorem; they are not identified by this corollary.

## 5. Significance

Visibility invariance is derived from committed semantic structure and a lawful
profile interpretation.

It is not achieved by:

```text
placing a primitive observer map inside the semantic trace
filtering events by renderer locus
treating graph reachability as observer knowledge
choosing one preferred executor schedule
```

---

**Declared prerequisites**

[Abstract Visibility Interpretation](abstract-visibility-interpretation.md) · [Causal Execution Trace Equivalence](causal-execution-trace-equivalence.md) · [Committed Carriage Support](committed-carriage-support.md) · [Execution Confluence](execution-confluence.md) · [Typed Delivery](typed-delivery.md) · [Visibility Base Source Exactness and Transport](visibility-base-source-exactness-and-transport.md) · [Visibility Snapshot](visibility-snapshot.md) · [Visibility Snapshot Equivalence](visibility-snapshot-equivalence.md) · [Visibility Snapshot Support-Presentation Invariance](visibility-snapshot-support-presentation-invariance.md)

**Used as a prerequisite by**

[Executor Implementation Substitutability](executor-implementation-substitutability.md) · [Per-Locus Observable Slice Equivalence](per-locus-observable-slice-equivalence.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
