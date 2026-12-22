[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Successful Primary Declaration Nonvoidness

## 1. Statement

Let `tau` be a successfully completed ordinary Action Occurrence, either
unenclosed or committed as a contained local occurrence of a successful Atomic
Boundary Transaction. Then every
admitted primary authority-mutation declaration and every admitted projection
declaration has a committed primary contribution:

```text
for every m in AuthMut_a:
  |DAFiber_tau(m)| = |AuthOut^plan_tau(m)| >= 1;

for every pi in Proj_a:
  |POFiber_tau(pi)| = 1.
```

Equivalently, the canonical lifecycle maps are surjective:

```text
g_DA^tau : DA_tau ->> AuthMut_a
g_PO^tau : PO_tau ->> Proj_a.
```

DA multiplicity is exactly the fixed output arity of the declaration; projection fibers are singleton because `Proj_a` is artifact-indexed.

## 2. Authority proof

By [ActionSpec Semantic Contract](actionspec-semantic-contract.md), every `m in AuthMut_a` has a finite nonempty output family `AuthOut_a(m)` and no ordinary relocation or output-less retirement form. [Action Occurrence](action-occurrence.md) instantiates exactly one `AuthMutPlan(tau,m)` with the corresponding finite nonempty `AuthOut^plan_tau(m)` family. [Commit Contract Event Schema](commit-contract-event-schema.md) fixes exactly one ordinary DA role for each schema output position, and [Semantic Commit Step](semantic-commit-step.md) publishes those roles on Success with the reserved fresh capability carried as typed support. By [Primary Declaration Lifecycle](primary-declaration-lifecycle.md), these roles are exactly `DAFiber_tau(m)`. Hence `|DAFiber_tau(m)| = |AuthOut^plan_tau(m)| >= 1`. □

The disjoint transforming-source discipline is upstream well-formedness; because the occurrence match is injective, distinct declarations cannot satisfy this theorem by double-disposing the same selected source authority line. Bare admission-cost spend is not an `AuthMut` contribution at all.

## 3. Projection proof

By [ActionSpec Semantic Contract](actionspec-semantic-contract.md), every `pi in Proj_a` is one planned
classified projection artifact. [Action Occurrence](action-occurrence.md) instantiates exactly one
`ProjPlan(tau,pi)`. [Semantic Commit Step](semantic-commit-step.md) requires Success to publish exactly
one declaration-grounded classified projection Observation Artifact for that
plan. By [Primary Declaration Lifecycle](primary-declaration-lifecycle.md), that artifact is exactly the sole
member of `POFiber_tau(pi)`. Hence `|POFiber_tau(pi)|=1`. □

The existing phrase “one or more new observation artifacts” is occurrence-level
aggregate multiplicity: when `Proj_a` contains several declarations the occurrence
creates several artifacts, but no admitted projection declaration disappears or
fans out on Success.

## 4. Failure contrast

`DeclaredFailure` commits none of the successful primary declaration fibers. The
theorem is therefore Success-specific and does not turn failure into partial
primary completion.

## 5. Boolean generator-support shadow

The theorem strengthens but does not alter the ratified Boolean support facts:

```text
AuthMut_a != empty  iff  DA_tau != empty on Success;
Proj_a != empty     iff  PO_tau != empty on Success.
```

Boolean support forgets declaration multiplicity and origin. The present theorem
supplies the stronger itemwise statement that Boolean GS did not itself prove.

## 6. Non-results

The theorem does not prove:

```text
one DA contribution per AuthMut declaration;
artifact fields alone reveal their declaration origin;
all generator coordinates form a unique basis;
Boundary Transaction declaration nonvoidness beyond existing boundary contracts.
```

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Primary Declaration Lifecycle](primary-declaration-lifecycle.md) · [Semantic Commit Step](semantic-commit-step.md)

**Used as a prerequisite by**

[Current-Core Generator Support Realizability](current-core-generator-support-realizability.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
