[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Committed Admission State Capability Separation

## 1. Purpose

Admission sometimes compares two lawful committed situations that agree on
resource and other non-capability semantics while differing in represented
capability state.

That comparison must not vary `Gamma*` independently of committed semantic
state. [Local Capability Context](local-capability-context.md) derives local available capability context
from committed state:

```text
Gamma_lambda(Sigma)
  =
{ kappa |
  kappa is live,
  state_Sigma(kappa) = Available,
  owns_Sigma(lambda,kappa)
}.
```

This note makes the already-required state separation explicit without requiring
an implementation to store two physical maps.

## 2. Capability-erased committed admission state

For one admission-visible committed semantic state `Sigma`, define:

```text
erase_cap(Sigma) = Sigma_noncap.
```

`Sigma_noncap` retains every admission-visible committed coordinate whose
semantic identity does not depend on the current capability-token slice,
including where applicable:

```text
resource identities, types, current occurrences, and lifecycle state;
resource-owner loci;
admission-visible non-capability structural records;
other committed non-capability facts consumed by Layer K.
```

It erases capability-specific facts sufficient to reconstruct current capability
supply, including:

```text
live capability-token identities and token records;
capability owner loci;
capability use state;
capability-specific provenance/support carried as current-line semantics.
```

The erasure boundary is semantic. A concrete implementation may use any
representation that realizes the same projections.

## 3. Committed capability-state instantiation

Write:

```text
C_cap
```

for one admission-visible committed capability-state instantiation.

`C_cap` contains enough capability-specific information to determine for every
represented current capability line:

```text
CapId;
authority record, scope, constraints, and other token-record fields;
owner locus;
current use state;
capability-specific provenance/support required by the current line.
```

`C_cap` is richer than `Gamma*`. Reserved or otherwise non-Available live tokens
may belong to `C_cap` even though they do not belong to the ordinary available
local context.

## 4. Compatibility

Write:

```text
Compat_cap(Sigma_noncap, C_cap)
```

when the two components jointly satisfy every current ETC typing, ownership,
identity, lifecycle, provenance, and cross-reference condition that the owning
state theory imposes.

Compatibility is not assumed for every Cartesian pair.

In particular, `C_cap` may not:

```text
collide with fixed non-capability identities;
assign contradictory owner facts;
break Unique Ownership;
invent provenance needed by a live capability line;
or contradict a committed cross-reference retained in Sigma_noncap.
```

## 5. Coherent reconstruction

When compatibility holds, write:

```text
Sigma_noncap[C_cap]
```

for the coherent committed semantic state obtained by combining the two
projections.

The round-trip laws are:

```text
erase_cap(Sigma_noncap[C_cap]) = Sigma_noncap;
cap_slice(Sigma_noncap[C_cap]) = C_cap;
```

up to the semantic equality of the owning state theory.

For every lawful committed `Sigma`:

```text
Sigma
  =
erase_cap(Sigma)[cap_slice(Sigma)]
```

up to that same equality.

These laws do not assert a physical storage decomposition.

## 6. Derived capability projection

For coherent:

```text
Sigma = Sigma_noncap[C_cap],
```

the locus-indexed available capability state is derived:

```text
Gamma*(Sigma)
  :=
(lambda |-> Gamma_lambda(Sigma)).
```

Therefore `Gamma*` is not an independently variable semantic input.

If a [Complete Admission Frame](complete-admission-frame.md) retains `Gamma*` as an explicit field, frame
well-formedness requires:

```text
F.Gamma* = Gamma*(F.Sigma_committed).
```

A tuple violating this equation is not a lawful complete admission frame.

## 7. Three authority-state channels remain distinct

This definition separates only **committed capability state**.

Layer K may additionally carry:

```text
incoming staged capability reservations in K0;
transaction-local capability-use permissions inside a Gate transaction.
```

Neither is silently folded into `C_cap`. A comparison that varies either channel
must state that variation separately.

## 8. Scope

This definition does not:

```text
mint, strengthen, move, or consume authority;
define an ETC state transition;
alter resource semantics;
make Gamma* independent state;
or prove any monotonicity property under capability variation.
```

It provides a typed state boundary on which those later comparisons can be
stated.

---

**Declared prerequisites**

[Capability Token](capability-token.md) · [Local Capability Context](local-capability-context.md) · [Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md) · [Unique Ownership](unique-ownership.md)

**Used as a prerequisite by**

[Complete Admission Frame](complete-admission-frame.md) · [Layer K Contextual Admission Semantics](layer-k-contextual-admission-semantics.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
