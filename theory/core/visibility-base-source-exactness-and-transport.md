[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Visibility Base Source Exactness and Transport

## 1. Statement

Fix:

```text
one execution-closed realized problem X;
one lawful visibility interpretation P;
one finite Visibility Seed VisSeed;
one fixed finite application/deployment declaration family D_vis.
```

For any terminating semantic execution of `X`, let the committed visibility
handoff expose the exact profile-neutral semantic source roles retained by
[Visibility Snapshot](visibility-snapshot.md). Then the Base source/declaration construction is exact:

```text
BaseFacts_P
  =
{
  BaseInterpret_P(s,delta)
  |
  delta in BaseDecls(D_vis),
  s is the exact existing source selected by delta,
  BaseEligible_P(s,delta)
}.
```

Consequently the semantic Base-fact family is uniquely determined by:

```text
P,
VisSeed,
D_vis,
and the exact committed source-role family,
```

modulo only the permitted representation of finite Base witnesses.

Now let two terminating traces of the same `X` satisfy:

```text
T1 ~=_exec T2
```

under one witness `phi_exec` of [Causal Execution Trace Equivalence](causal-execution-trace-equivalence.md). Then
there is one **Base-source transport** bijection:

```text
phi_BaseSrc : BaseSources(T1) -> BaseSources(T2)
```

which is:

```text
identity on fixed VisSeed source roles;
identity on fixed BaseDecl roles in D_vis;
the restriction of phi_exec on committed Base-eligible source events;
source-class preserving.
```

Applying the fixed profile interpretation yields corresponding source-indexed
Base facts:

```text
BaseFacts_P(T1)  ≅_Base,P  BaseFacts_P(T2),
```

preserving the exact Base evidence required by [Visibility Snapshot Equivalence](visibility-snapshot-equivalence.md).

## 2. Exactness

By [Visibility Snapshot](visibility-snapshot.md), each Base declaration names exactly one seed or
structural committed source role. A declaration is not a terminal-history search.

For a terminating run there are only two cases for that selector:

```text
seed selector:
  the exact seed source is fixed by VisSeed;

committed selector:
  the exact semantic role either published or did not publish in the committed
  handoff.
```

If the exact source exists, `BaseEligible_P(s,delta)` is determined solely by the
semantic fields of the pair and the fixed profile/declarations. It does not read
availability or a partially constructed snapshot.

The BASE-EXIST, BASE-NO-INVENT, BASE-NO-OMIT, BASE-FUNCTIONAL,
BASE-CLASS-UNIQUE, and BASE-DECLARATION-NONALIAS laws of [Abstract Visibility Interpretation](abstract-visibility-interpretation.md) therefore make `BaseFacts_P` the complete non-aliased semantic
image of the exact eligible pair family. No additional Base-selection or
duplicate-explanation choice remains.

## 3. Transport of initial sources

`VisSeed` and `D_vis` are fixed inputs to both executions.

Therefore every initial Base source/declaration pair corresponds by identity on:

```text
seed role;
source class = InitialFrame;
Base declaration role;
target view role;
target locus;
introduction-schema meaning;
initial origin.
```

Profile representation may change only the finite witness encoding permitted by
`BaseInterpret_P`.

## 4. Transport of committed sources

[Causal Execution Trace Equivalence](causal-execution-trace-equivalence.md) preserves the committed semantic event
correspondence, including:

```text
Observation Artifact production roles;
carrier-presentation roles;
profile-neutral Base-support publication roles;
exact event/source identity under permitted typed renaming;
admitted origin;
locus support;
exact carrier/view role.
```

Because both traces execute the same fixed `X`, each `BaseDecl(delta)` selects the
same structural source role in both runs. If that role publishes in one
terminating trace, causal execution-trace equivalence gives its exact
corresponding publication in the other. Source class is structural and therefore
preserved.

`BASE-ELIGIBILITY-NATURAL` from [Abstract Visibility Interpretation](abstract-visibility-interpretation.md) gives:

```text
BaseEligible_P(s1,delta)
  iff
BaseEligible_P(phi_exec(s1),delta).
```

`BASE-REPRESENTATION-NATURAL` then transports the interpreted Base record and
witness meaning.

## 5. No delivery re-rooting

The theorem has no case in which:

```text
DeliveryCommitment;
effective delivery;
DeliveryWitness;
or an Avail derivation
```

is transported as a Base source, because those objects are outside the closed
Base source-class family.

Thus a delivery-derived receiving view remains delivery-derived within the same
snapshot. It may become the source of a later effective Delivery because it is
available; it does not acquire a second Base explanation.

A distinct committed Base-support source or a later-episode initial source is
required to establish a new root.

## 6. Consequence for snapshot invariance

For execution-equivalent terminal histories under fixed `P`, `VisSeed`, and
`D_vis`, the Base clause of evidence-preserving snapshot equivalence is no longer
an assumed or post-hoc interpretation step.

It is supplied by `phi_BaseSrc` and `BaseInterpret_P`.

Together with the independently preserved Observation Artifacts,
DeliveryCommitments, committed support anchors/cores, Gate outcomes, and lawful
support-presentation transport, this discharges the Base premise consumed by
[Visibility Snapshot Invariance](visibility-snapshot-invariance.md).

## 7. Scope

This theorem does not:

```text
impose one universal Base-locality policy across all lawful profiles;
turn Layer E source roles into observer-relative Base facts;
make DeliveryCommitment a Base source;
compare two different visibility profiles;
prove the broader cross-endpoint Visibility Projection Functoriality program;
model query/deployment or physical side channels.
```

It proves only the source exactness and same-fixed-X transport required by the
release-core visibility canonicity claim.

---

**Declared prerequisites**

[Abstract Visibility Interpretation](abstract-visibility-interpretation.md) · [Causal Execution Trace Equivalence](causal-execution-trace-equivalence.md) · [Visibility Snapshot](visibility-snapshot.md)

**Used as a prerequisite by**

[Visibility Snapshot Invariance](visibility-snapshot-invariance.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
