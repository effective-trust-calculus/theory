[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Linear Demand Profile

## 1. Purpose

A linear demand profile is a role-free mathematical probe of represented
authority capacity. It proposes no effect, reserves no token, and is not the full
operational language of admission.

## 2. Probe atoms

Fix a structurally valid frame `B`. A probe atom `d in AtomLang_B` is a typed
predicate over `Env_B(kappa)`.

A probe atom is **well formed** iff it is upward-closed under envelope dominance:

```text
kappa_1 ⪯env[B] kappa_2 and kappa_1 |=env[B] d
  => kappa_2 |=env[B] d.
```

A language-sound frame proves this condition for every atom it admits. Exact
`CapId` tests and anti-monotone upper-bound restrictions are not probe atoms.
They may occur as operational restrictions under [Linear Requirement Profile](linear-requirement-profile.md).

## 3. Canonical lower-bound basis

Every probe-complete frame contains the canonical atoms defined by
[Authority Comparison Frame](authority-comparison-frame.md):

```text
Top_B
AuthAtLeast_B(alpha)
ScopeAllows_B(u)
ConstraintAllows_B(u)
UseBudgetAtLeast_B(n)
DelegationDepthAtLeast_B(d)
ValidAt_B(a)
RetentionModeAllowed_B(r)
IndependentTargetAllowed_B(t)
LocalityAllowed_B(lambda).
```

Each is well formed. Threshold atoms use scalar preorder transitivity;
membership atoms use set inclusion; `Top_B` is immediate.

The current use-budget atom family is semantically degenerate because every
current token has budget one. It remains typed and sound.

Additional atoms may be supplied by policy only under a proof of their upward
closure.

## 4. Demand slots and profiles

A demand slot is:

```text
p = (DemandSlotId, Demands_p)
```

where `Demands_p` is a finite nonempty conjunction of well-formed probe atoms.

```text
EnvEligible[B](kappa,p)
```

holds when `kappa` satisfies every atom in the conjunction.

The slot language is closed under finite conjunction. A linear demand profile is
a finite ordered family of slots with distinct identifiers; the empty profile is
permitted.

## 5. Test soundness

If:

```text
kappa_1 ⪯env[B] kappa_2
and EnvEligible[B](kappa_1,p),
```

then:

```text
EnvEligible[B](kappa_2,p).
```

Each atom is upward-closed and finite conjunction preserves upward closure.

## 6. Envelope matches

For an envelope family `Delta`, a complete match is an injection:

```text
mu : Slots(P) -> Index(Delta)
```

with:

```text
EnvEligible[B](Delta[mu(p)],p)
```

for every slot.

Injectivity preserves linear multiplicity. Tagged disjoint unions distinguish
family entries only for bookkeeping and never alter atom satisfaction.

## 7. Universal demand

The profile of `n` distinct slots each containing only `Top_B` is the universal
`n`-line demand profile:

```text
P_n.
```

It tests cardinality and no other envelope property.

## 8. Relationship to operational requirements

Operational requirement slots contain:

```text
a structural demand slot;
additional operational restrictions;
declared authority-use roles.
```

The projection `probe_projection(Q)` from [Linear Requirement Profile](linear-requirement-profile.md) forgets
operational restrictions and role assignment. It is a forgetful projection, not
a semantic equivalence or profile subsumption.

---

**Declared prerequisites**

[Authority Comparison Frame](authority-comparison-frame.md) · [Capability Envelope Dominance](capability-envelope-dominance.md) · [Capability Token](capability-token.md)

**Used as a prerequisite by**

[Authority Conservation](authority-conservation.md) · [Canonical Probe Basis Separates Capability Envelopes](canonical-probe-basis-separates-capability-envelopes.md) · [Demand Profile Satisfaction](demand-profile-satisfaction.md) · [Hall-Defect Separation Characterizes Capability Envelope Embedding](hall-defect-separation-characterizes-capability-envelope-embedding.md) · [Internal Transformation Embedding Contractiveness](internal-transformation-embedding-contractiveness.md) · [Linear Requirement Profile](linear-requirement-profile.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
