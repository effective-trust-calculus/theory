[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Semantic Representation Naturality

## 1. Purpose

ETC permits some differences of representation to be semantically irrelevant.
Fresh identifier spelling, serialization layout, implementation object identity,
and other presentation choices may therefore be quotiented only when semantic
operations respect that quotient.

Determinism alone is insufficient. A deterministic function may branch on a
pointer value, map iteration order, an arbitrary fresh-name spelling, or another
presentation detail and thereby distinguish two representations that ETC has
otherwise declared equivalent.

This definition fixes the missing discipline:

> **If ETC quotients a representation difference, every semantic operation that
> may inspect that representation must be natural under the same quotient.**

If a computation intentionally branches on a value, that value is semantic data
and must be represented as such; it may not simultaneously be erased as
representation-only variation.

## 2. Semantic representation system

For one finite value-bearing semantic interface `I`, a **semantic
representation system** supplies:

```text
Val_I        the typed presentation family;
~=_I         a typed equivalence relation on presentations;
Supp_I       the semantic support carried by each presentation;
Transport_I  the support-preserving typed correspondences witnessing ~=_I.
```

The equivalence may identify only representation choices whose erasure is
already permitted by the owning semantic contract.

It must preserve, where applicable:

```text
semantic type and role;
protected pre-existing identities;
resource identity, revision, and derivation incidence;
capability authority, provenance, and locus incidence;
Gate, evaluation, BoundaryTxnPlan, crossing, record, and attestation roles;
projection, carriage, delivery, and observation roles;
failure class and failure-source incidence;
semantic event role;
cardinality of independently usable semantic identities.
```

A raw spelling may be renamed only when these support relations remain intact.

## 3. Representation-only variation

A field is **representation-only** relative to one semantic interface when its
variation is admitted by `~=_I`.

Representative examples include, when the owning contract permits them:

```text
fresh identifier spelling;
map or record field storage order;
serialization byte layout;
implementation object identity;
cache or arena position;
worker or allocator identity.
```

A field ceases to be representation-only if semantic behavior is permitted to
branch on it. In that case the field must enter the declared semantic input and
is fixed or compared as semantic data.

## 4. Commit-contract representation naturality

Fix one executable commit group `q` and its complete normative contract
`Theta(q)`.

Let:

```text
Cap_q       be the complete represented outcome-relevant input capsule;
Result_q    be the terminal semantic result family;
~=_Cap_q    be the declared capsule representation equivalence;
~=_Res_q    be the declared result representation equivalence.
```

`Theta(q)` is **representation-natural** when, for all well-formed capsules
`c,c'`:

```text
c ~=_Cap_q c'
```

implies both:

```text
c is in Dom(Theta(q))  iff  c' is in Dom(Theta(q));
```

and, whenever defined:

```text
Theta(q)(c) ~=_Res_q Theta(q)(c').
```

The result equivalence preserves the terminal outcome class:

```text
Success                corresponds only to Success;
DeclaredFailure(k)     corresponds only to DeclaredFailure(k)
                       for the same declared failure class k.
```

It also preserves every structural publication role fixed by the contract. Any
new permitted fresh support in the two corresponding results must admit one
finite typed **result-support extension** of the input correspondence.

Thus naturality includes both value equivalence and the ability to extend the
support map across the semantic publication step.

## 5. Two conformance routes

A semantic contract may establish naturality in either of two ways.

### 5.1 Quotient-native semantics

The evaluator is defined directly on semantic equivalence classes. Raw
presentations are decoded to the quotient before semantic evaluation.

### 5.2 Representation-naturality certificate

The evaluator acts on concrete presentations but carries a checked witness that
representation-equivalent inputs have equivalent definedness and results,
including the required support extension.

These routes are semantically interchangeable. ETC does not require a canonical
representative.

## 6. Composition and binding boundary

A value-bearing semantic binding from interface `I` to interface `J` is
**representation compatible** when its declared transport respects the two
representation systems. For a direct binding `B`:

```text
v ~=_I v'
  =>
B(v) ~=_J B(v').
```

For a declared transformation, the same square must commute under the exact
source and receiving equivalences. A producer may therefore quotient a raw
presentation detail only when every downstream semantic binding either preserves
that quotient or explicitly promotes the detail to semantic data before the
quotient is taken.

This compatibility requirement is what permits a support correspondence created
by one commit to remain meaningful to later consumers. It forbids one contract
from calling two values equivalent while a downstream contract silently treats
the erased spelling as semantic input.

A compound contract is natural only when its complete value-bearing semantic
coordinator is natural. Naturality of individual contained components does not,
by itself, establish naturality of:

```text
transaction-level commit checks;
several-failure resolution;
success assembly;
atomic publication coordination;
other value-dependent group-level logic.
```

A Boundary Transaction may therefore use natural contained ActionSpecs and still
need a separate group-level naturality witness for its complete `Theta(q)`.

## 7. Anti-collapse laws

```text
deterministic                    != representation-natural;
fresh-name support stability     != transition equivariance;
trace equivalence                != permission to branch on erased spelling;
opaque implementation            != exemption from the declared semantic quotient;
representation equivalence       != approximate semantic similarity.
```

The relation used here is the exact semantic representation equivalence declared
by the owning contract.

## 8. Conformance consequence

Once a semantic contract declares a representation quotient, downstream Layer E
reasoning may treat corresponding presentations as interchangeable only through
a proved naturality witness. [Layer E Typed-Renaming Transition Equivariance](layer-e-typed-renaming-transition-equivariance.md)
extracts the resulting transition congruence for one fixed execution problem.

---

**Declared prerequisites**

None declared

**Used as a prerequisite by**

[Action Semantic Quotient Factorization](action-semantic-quotient-factorization.md) · [ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Atomic Boundary Semantic Contract](atomic-boundary-semantic-contract.md) · [Committed Carriage Support](committed-carriage-support.md) · [Execution-Closed Realized Problem](execution-closed-realized-problem.md) · [Independent Commit Commutation](independent-commit-commutation.md) · [Layer E Typed-Renaming Transition Equivariance](layer-e-typed-renaming-transition-equivariance.md) · [Realized Execution Problem](realized-execution-problem.md) · [Typed Semantic Executor State Equivalence](typed-semantic-executor-state-equivalence.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
