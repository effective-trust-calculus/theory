[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Capability Token

## 1. Definition

A **capability token** is an identity-bearing, linearly controlled authorization
object:

```text
κ =
(
  CapId,
  authority,
  scope,
  constraints,
  provenance_origin
)
```

The token record does not encode its current owner or availability state. Those
are semantic-state relations.

## 2. Token identity

`CapId` is unique and opaque within the represented authority history.

Two capability tokens with equal authority and scope remain distinct when their
`CapId`s differ.

Multiplicity is therefore represented by distinct tokens, not by repeated use of
one token.

## 2.1 Transformation identity discipline

The current root defines no capability-version sequence analogous to resource
occurrences `(r,k)`. A capability token that is spent is not revised into a new
live token with the same `CapId`.

Therefore:

```text
an internal transformation that creates a distinct output capability
allocates a fresh CapId for that output;

a capability relocation may preserve the same token identity only when the
same live token changes owner under an explicit movement contract;

source-to-output continuity is represented by provenance, not by reusing the
source CapId.
```

A future capability-version theory could extend this rule, but it would have to
revise token lifecycle, ownership, provenance, and execution together. No such
extension exists in the current root.

Fresh output identity is semantic only as token individuation. Raw spelling may
be transported by a lawful typed fresh-name isomorphism.

## 3. Authority vocabulary

Capability authority is drawn from a typed vocabulary equipped with a declared
preorder:

```text
α₁ ⊑_A α₂
```

read:

```text
α₂ subsumes α₁
```

The relation is explicit semantic structure. Authority labels do not acquire an
intrinsic rank from their names.

## 4. Scope

A capability scope declares where and for what class of semantic use the token
may be eligible.

Scope may include dimensions such as:

```text
effect class
resource type or identity region
ordinary or boundary use
source or destination locus constraints
delegation target constraints
episode or time bounds represented explicitly in ETC state
```

The current root does not reduce scope to a single `Execution` versus `Routing`
enum.

## 5. Constraints

Constraints are declared eligibility predicates over represented ETC data.

They may not inspect undeclared ambient facts.

A constraint that depends on external evidence must receive that evidence through
a later declared observation or Gate interface.

## 6. Provenance origin

Every token has a provenance origin identifying one of:

```text
declared initial provisioning
later boundary receipt
explicit capability transformation from source tokens
```

The full provenance graph is defined later. The origin field prevents a token
from being treated as authority without a represented source category.

## 7. Capability state

At a committed or staged authority state, a live token has one use state:

```text
Available
Reserved(reservation_id)
Spent
```

`Spent` tokens may remain in historical provenance records but are not locally
available authority.

The legal state transitions are governed by [Linear Use Discipline](linear-use-discipline.md).

## 8. Token substitution

One token may substitute for another required role only when all relevant
properties are compatible:

```text
authority subsumption
scope
constraints
liveness
availability
provenance restrictions
locality
```

Authority-label dominance alone is insufficient.

## 9. Capability is not verdict or evidence

A capability token represents possessed authority.

It is not:

```text
an oracle verdict
an observation
an attestation
a proof artifact
a Gate occurrence
a resource-derivation edge
```

Those objects may affect admission through declared rules. They do not become
capabilities merely by being persuasive.

---

**Declared prerequisites**

[Locus](locus.md)

**Used as a prerequisite by**

[Authority Comparison Frame](authority-comparison-frame.md) · [Authority Conservation](authority-conservation.md) · [Boundary Transfer Contract](boundary-transfer-contract.md) · [Capability Envelope Dominance](capability-envelope-dominance.md) · [Committed Admission State Capability Separation](committed-admission-state-capability-separation.md) · [Delegate Adequacy](delegate-adequacy.md) · [Internal Transformation Embedding Contractiveness](internal-transformation-embedding-contractiveness.md) · [Linear Capability Context Embedding](linear-capability-context-embedding.md) · [Linear Demand Profile](linear-demand-profile.md) · [Linear Requirement Profile](linear-requirement-profile.md) · [Linear Use Discipline](linear-use-discipline.md) · [Local Admission Comparison View](local-admission-comparison-view.md) · [Local Capability Context](local-capability-context.md) · [Presentable Semantic Carrier](presentable-semantic-carrier.md) · [Root Commitments Do Not Entail Ontology Closure](root-commitments-do-not-entail-ontology-closure.md) · [Semantic Executor State](semantic-executor-state.md) · [Typed Semantic Carriage](typed-semantic-carriage.md) · [Unique Ownership](unique-ownership.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
