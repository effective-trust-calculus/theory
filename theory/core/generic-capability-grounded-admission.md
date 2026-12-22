[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Generic Capability-Grounded Admission

## 1. Axiom

Every ETC semantic operation component that requires authority declares a finite
[Linear Requirement Profile](linear-requirement-profile.md) at the locus where that authority must be
possessed.

For one local component `x@λ`, let `A_{x@λ}` be its local admission comparison
view and let:

```text
Gamma_{A_{x@lambda}}^avail
  =
Gamma_lambda(Sigma_{A_{x@lambda}}).
```

Its authority precondition succeeds exactly when:

```text
Gamma_{A_{x@lambda}}^avail ⊨adm[A_{x@λ}] Req(x@λ).
```

Full admission additionally requires every declared non-authority precondition.
No evidence item, observation, attestation, verdict, environmental fact, or
implementation identity substitutes for a missing capability match.

A token already in `Reserved` state is not available to a new aggregate match.
If a previously selected footprint is later checked while reserved, that is a
downstream retained-match validation problem and does not reopen admission.

## 2. Local admission component

A **local admission component** `x@λ` supplies at least:

```text
one presenting locus λ
one finite structural contract
one linear requirement profile Req(x@λ)
one finite local resource-use declaration
one finite non-authority condition family Cond(x@λ)
one declared fresh-name demand
one declared planned local postcondition shape
one derived local admission comparison view
```

An ordinary Action application is one local component.

A boundary operation may contain several local components coordinated by one
higher-level transaction contract.

## 3. Coordinated admission proposal

A **coordinated admission proposal** is a finite family:

```text
X = <x₁@λ₁, ..., xₙ@λₙ>
```

plus one finite coordination contract specifying:

```text
which local components must succeed together
which reservation footprints are mutually exclusive
which fresh names belong to the same transaction
which planned effects commit atomically
which failure outcome applies if one component fails
```

Each component is freshly matched against its own Available local context:

```text
Gamma_{A_i}^avail ⊨adm[A_i] Req(x_i@lambda_i).
```

No global unlocated capability context is constructed by pooling tokens from
several loci.

A Gate admission is the primary coordinated multi-locus admission example:
presenting-side and receiving-side authority profiles are freshly checked
locally, then their selected footprints are coordinated and reserved
transactionally.

## 4. Authority precondition

For one local component, let `A_{x@λ}` be its derived
[Local Admission Comparison View](local-admission-comparison-view.md). The derivation fixes `B_{A_{x@λ}}` from
the complete frame's locus, episode, and `PolicySnapshot` together with the
candidate's represented requirement terms.

The fixed policy interpretation supplies the authority preorder, structural
signature and demand language, represented-data valuation/defaults,
operational-predicate interpretation, and effective comparison-anchor
resolution. The candidate chooses well-formed demand atoms and restrictions
inside those fixed languages; it does not author the yardstick by which its own
authority demand is judged.

```text
AuthOK(x@λ)
  iff
Gamma_{A_{x@lambda}}^avail ⊨adm[A_{x@λ}] Req(x@λ).
```

For a coordinated proposal:

```text
AuthOK(X)
  iff
forall i . Gamma_{A_i}^avail ⊨adm[A_i] Req(x_i@lambda_i)
```

and the selected footprints are jointly compatible with the coordination
contract.

A satisfying context may admit several feasible aggregate matches. Selection of
one match is governed by [Admission Determinism](admission-determinism.md), not by this axiom.

The empty profile is permitted for a component whose declared semantics requires
no capability authority at that locus.

## 5. Non-authority preconditions

The finite family `Cond(x@λ)` may include declared predicates over:

```text
resource identity, type, lifecycle, and current occurrence
ordinary resource admission locality
input-disposition compatibility
fresh-name availability
declared observation or evidence artifacts
static scope or target constraints
conservation and provenance obligations
other explicitly modeled structural facts
```

It may not inspect:

```text
undeclared ambient state
hidden witness internals
private runtime content unavailable at admission
scheduler choice
implementation-local caches
host or process identity
```

unless the relevant item is itself represented as a declared ETC input.



**S29 non-authority precondition confinement.** Within a Gate body, `Cond(x@λ)` may test an exact transaction-presented carrier only through that component's own resolved, declared input or other explicitly authorized binding. It cannot query unrelated `Ovl_g` slots or other components' carrier roles as ambient state. It gains neither new evidence support nor fresh authority supply. These are conditions on lawful current-Core policy readings and may not be bypassed through a policy-owned comparison anchor.
## 6. Full local admissibility

Write:

```text
Admissible(x@λ; F_λ)
```

for one component under complete local admission frame `F_λ`.

Full local admissibility requires all of:

```text
1. x@λ is structurally well-formed;
2. every bound resource occurrence satisfies
   ResourceLocal_{A_{x@lambda}}(rho,lambda) in the local admission view;
3. the declared resource dispositions are jointly compatible;
4. Gamma_{A_{x@lambda}}^avail ⊨adm[A_{x@lambda}] Req(x@lambda);
5. every declared non-authority predicate succeeds;
6. planned fresh identities can be allocated without collision;
7. every planned authority mutation satisfies Authority Conservation;
8. no undeclared primary effect is hidden in auxiliary structure.
```

Authority satisfaction alone is not full admission.

Under [Ordinary Resource Locality](ordinary-resource-locality.md), clause 2 is indexed by the same
[Local Admission Comparison View](local-admission-comparison-view.md) already governing the local authority
judgment. In an ordinary committed view it reduces to the exact current
occurrence at its unique owner locus. Inside an accepted Gate probe it may
instead be satisfied by an exact transaction-local receiving binding scoped to
the same atomic Boundary Transaction before destination ownership commits.

Clause 2 therefore adds no independently mutable **committed** resource-placement
coordinate. It also does not imply Semantic View availability or capability
authority.

## 7. Full coordinated admissibility

A coordinated proposal `X` is fully admissible only when:

```text
every local component is fully admissible;
every selected local reservation footprint is exclusive;
all cross-component bindings satisfy the coordination contract;
all fresh identifiers are globally collision-free within the episode;
all planned authority and ownership changes preserve the root laws;
the complete transaction has one determinate commit or non-commit outcome.
```

A partial set of successful components is not a successful coordinated
admission.

## 8. Staged admission

Admission is evaluated transactionally.

A candidate evaluation may stage:

```text
complete aggregate capability matches
induced authority-use role-discharge maps
local capability reservation footprints
fresh typed identifiers
planned resource-output bindings
planned authority-output bindings
evidence-use references
local occurrence contracts
a coordinated transaction contract
```

Staging is not publication.

Before successful admission completes, a staged candidate contributes no semantic
resource effect, no authority mutation, no classified projection, and no
boundary crossing.

## 9. Successful admission

If all conditions succeed, the admission step may publish exactly the declared
admitted contract containing:

```text
the selected aggregate matches and their role-discharge maps
the exclusive local reservation footprints
the fixed structural contract
the planned effect envelope
the evidence references actually used
the fresh typed names allocated to the contract
```

The matched capability tokens become Reserved under [Linear Use Discipline](linear-use-discipline.md).
They are not yet counted as a primary authority mutation.

Whether a reserved token becomes Spent on successful semantic completion, on a
declared failure commitment, or under another ratified execution policy belongs
to downstream execution semantics. It may never be silently reused.

## 10. Rejection or coordinated non-admission

If any required condition fails:

```text
no successful contract is published for the failed proposal;
no successful semantic occurrence identity is created;
no capability reservation remains outstanding;
no planned output is registered as live;
no primary semantic effect occurs.
```

For a coordinated proposal, all provisional reservations and fresh names are
released according to the coordination contract.

A diagnostic reason may be returned. A diagnostic is not authority and is not a
successful semantic occurrence.

## 11. Evidence does not grant authority

The following implication is invalid:

```text
evidence predicate or Gate verdict succeeds
  =>
authority precondition succeeds.
```

---

**Declared prerequisites**

[Authority Conservation](authority-conservation.md) · [Linear Requirement Profile](linear-requirement-profile.md) · [Linear Use Discipline](linear-use-discipline.md) · [Local Admission Comparison View](local-admission-comparison-view.md) · [Local Capability Context](local-capability-context.md) · [Locus](locus.md) · [Ordinary Resource Locality](ordinary-resource-locality.md) · [Requirement Satisfaction](requirement-satisfaction.md) · [Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md) · [Unique Ownership](unique-ownership.md)

**Used as a prerequisite by**

[Action Occurrence](action-occurrence.md) · [ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Admission Determinism](admission-determinism.md) · [Atomic Admission Determinacy](atomic-admission-determinacy.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Classified Projection Observation](classified-projection-observation.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Declared Admission Evidence Support](declared-admission-evidence-support.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Local Potential Query Envelope](local-potential-query-envelope.md) · [Observe Adequacy](observe-adequacy.md) · [Positive Evidence Stability](positive-evidence-stability.md) · [Prospective Atom Admission Determinacy](prospective-atom-admission-determinacy.md) · [Root Commitments Do Not Entail Ontology Closure](root-commitments-do-not-entail-ontology-closure.md) · [Routing Reification](routing-reification.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
