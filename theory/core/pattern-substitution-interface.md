[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Pattern Substitution Interface

## 1. Purpose

Different Patterns may use different Atom positions, internal carriers,
realization nodes, commit groups, and fresh identifiers while implementing the
same declared replacement contract.

A comparison therefore needs an explicit statement of which roles count at the
replacement boundary.

The current interface is provisional. It is deliberately isolated as one
parameter so a future contextual or universal construction may replace it
without rewriting the complete subsumption theory.

## 2. Abstract replacement contract

An **abstract replacement contract** is a finite typed contract:

```text
I = (
  ImportRoles,
  ExportRoles,
  AuthorityRoles,
  BoundaryRoles,
  ProvenanceRoles,
  ObservationRoles,
  OutcomeRoles,
  RoleTyping,
  RoleLoci,
  Classification,
  Incidence,
  RequiredOrder
).
```

The role families have the following readings.

### Import roles

Declared committed inputs that the surrounding context may supply:

```text
resource-occurrence roles;
parameter and evidence roles;
capability-use roles;
attestation or bounded-record references;
explicit external facts.
```

### Export roles

Declared results that the surrounding context may consume:

```text
resource and revision roles;
primary authority-output roles;
classified projection roles;
bounded record and attestation roles;
public result carriers.
```

### Boundary roles

Gate-facing contract roles:

```text
GateKey or declared Gate compatibility class;
ObligationId;
presenting and receiving loci;
transfer-manifest slots;
atomic crossing/result roles.
```

### Provenance roles

Externally relied-upon derivation and authority facts:

```text
resource ancestry obligations;
capability provenance obligations;
observation origin class;
attestation source-reference obligations.
```

### Observation roles

Locus-indexed semantic views and bounded artifacts whose availability is part of
the replacement contract.

### Outcome roles

Declared success, direct-failure, blocked, refusal, abort, and residual classes
that the surrounding context may distinguish.

### Protected abstract interface roles

Define the **abstract interface role family** as the tagged many-sorted union:

```text
ProtRole(I)
  :=
  ImportRoles(I)
  ⊎ ExportRoles(I)
  ⊎ AuthorityRoles(I)
  ⊎ BoundaryRoles(I)
  ⊎ ProvenanceRoles(I)
  ⊎ ObservationRoles(I)
  ⊎ OutcomeRoles(I).
```

A **protected abstract interface role** is exactly an element `r ∈ ProtRole(I)`.
At this abstract level, protected means that the role belongs to the declared
replacement contract and therefore may not be silently dropped, invented,
fused, rematched, or moved outside the component-specific refinement law that
governs its role sort.

This does not require raw side-local identifier equality or equality of every
semantic field. It does not collapse directional refinement into equivalence,
and it is distinct from both carrier-level `Π_pre,χ` protection and the
representation/fresh-name notion of a protected semantic identity.

Every abstract role is interface-present. Only concrete Pattern roles outside
`image(ρ_P)` are interface-hidden implementation roles.

## 3. Interface realization

For Pattern `P`, an **interface realization**:

```text
rho_P : I -> Roles(P)
```

is a many-sorted injective assignment from every abstract role to one concrete
structural or contract role of `P`.

It preserves:

```text
role sort and declared type;
source or recipient locus where fixed;
resource and capability linearity class;
GateKey, ObligationId, or an explicitly declared compatibility witness;
classification and permitted projection refinement;
incidence among imports, exports, provenance, and boundaries;
required causal or boundary order.
```

Injectivity prevents two distinct external obligations from being silently fused.
A later certified aggregation theorem may permit controlled fusion through a
separate witness; it is not implicit here.

## 4. Pattern substitution interface

A **Pattern substitution interface** from `P1` to `P2` is:

```text
chi = (I, rho_1, rho_2)
```

where both Patterns realize one common abstract replacement contract.

This factorization replaces a direct collection of unrelated pairwise maps:

```text
I
 |\
 | \
rho1 rho2
 |     \
P1     P2
```

The abstract role contract says what the environment is entitled to rely on.
Each realization says where that role lives in the concrete Pattern.

## 5. Hidden implementation roles

A concrete role of `P` outside the image of `rho_P` is an **interface-hidden
implementation role**.

The adjective **interface-hidden** applies only to such concrete Pattern roles.
An abstract role of `I` is never itself interface-hidden.

Hidden does not mean semantically irrelevant. Hidden roles remain governed by:

```text
linearity and ownership;
authority conservation;
Gate mediation;
realization well-formedness;
execution closure;
privacy and failure discipline.
```

It means only that the surrounding replacement contract does not demand
one-for-one preservation of that role. Later refinement clauses must prove that
hiding, adding, deleting, or reorganizing it cannot alter the abstract replacement contract.

## 6. Interface well-formedness

A substitution interface is well formed only when:

```text
every abstract role has its total static assignment on both sides, including
  roles of alternatives not selected on a particular input;
all imports and exports have compatible types;
no linear role is duplicated or fused;
Gate and obligation roles preserve required identity or carry an
  explicit compatibility proof;
classification never weakens on the replacement side;
observer loci remain explicit;
outcome distinctions relied upon by I are retained;
incidence and required order are type-correct.
```

The interface itself does not prove behavioral equivalence, authority
non-increase, or disclosure safety. It only fixes the proposition those later
proofs must establish.

## 7. Identity interface

For any Pattern `P` and any selected abstract replacement contract realized in `P`, the two
identical realization maps define an identity interface.

This supplies the static interface component of self-comparison. It supplies
neither a realized occurrence for an unselected alternative nor a diagonal
refinement witness. In particular, the actual realization projection can
separate the endpoints of a control edge even when the two maps coincide.

## 8. Interface composition

Suppose:

```text
chi12 = (I12, rho1, rho2)
chi23 = (I23, sigma2, sigma3).
```

They are composable when the two abstract contracts are related by a typed role
isomorphism:

```text
alpha : I12 ~= I23
```

and `rho2` agrees with `sigma2 o alpha` on the concrete roles of `P2` required
by the composed contract.

The composite interface is obtained by transporting to one common abstract
replacement contract and retaining the outer realizations.

Composition must preserve role typing, Gate compatibility, classification,
locus labels, incidence, and required order. It does not compose the later
behavioral or refinement proofs automatically; their own composition theorems
remain required.

## 8.1 Interface-presented Patterns

A realization pair does not by itself create a global relation on bare Pattern
syntax. The unified theory treats:

```text
(P,rho : I -> Roles(P))
```

as an interface-presented Pattern inside a fixed Pattern Subsumption comparison setting. Preorder
composition is proved only after both certificates share one abstract replacement contract
and one literal middle semantic family.

## 9. Why the object is provisional

The interface is an explicit declaration of the environment-facing contract.
It is not yet an intrinsic boundary extracted from Pattern semantics.

The intended future theorem shape is contextual:

```text
P1 subsumes P2
iff
every context in the future explicitly defined admissible context class using
P1 may use P2 without stronger requirements or weaker guarantees.
```

Such a theorem may induce the external replacement interface as a universal property or
logical relation and eliminate manual interface declaration.

*Pattern Subsumption* (outside Core) does not assume that result in advance. Instead it confines the manual
interface declaration to this one object and makes every later theorem parametric in `chi`.

## 10. Scope

This definition does not yet establish `P1 >=sub_F P2`. Pattern Subsumption
requires continuation-compatible admission, realization and execution
refinement, provenance and boundary compatibility, authority non-increase,
failure compatibility, and disclosure non-expansion.

---

**Declared prerequisites**

[ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Gate Schema](gate-schema.md) · [Pattern Grammar](pattern-grammar.md) · [Pattern Structural Identity](pattern-structural-identity.md) · [Primary Effect Projection](primary-effect-projection.md) · [Semantic View and Disclosure Class](semantic-view-and-disclosure-class.md) · [Typed Semantic Carriage](typed-semantic-carriage.md)

**Used as a prerequisite by**

[Layer K Failure and Residual Projection](layer-k-failure-and-residual-projection.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
