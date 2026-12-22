[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Authority Comparison Frame

## 1. Purpose

Two token records that never coexist may still be compared as represented
authority lines. The comparison must use one common interpretation of authority,
scope, constraints, use budget, delegation depth, validity, retention, target
freedom, and locality.

The frame is a yardstick. It is not a semantic state and does not assert that the
compared tokens coexist.

Complete capability provenance is intentionally not compressed into this root
record-level envelope. It remains governed by [Authority Conservation](authority-conservation.md),
`CAP-PROV`, `AP-ROOT`, and `AP-NOLAUNDER`.

## 2. Definition

An **authority comparison frame** is:

```text
B = (
  lambda_B,
  episode_B,
  policy_snapshot_B,
  comparison_anchor_B,
  Sig_B,
  AtomLang_B
).
```

No field may consult undeclared ambient state.

`policy_snapshot_B` supplies all typed data needed to interpret the envelope and
probe language, including:

```text
the authority preorder carrier;
the represented candidate-use universe;
the budget and delegation-depth carriers and preorders;
the anchor universe;
the retention-mode universe;
the independent-target universe;
the locality universe;
the valuation of represented ETC data read by constraint predicates;
default decodings for dimensions on which a token record is silent.
```

The decoding of every envelope component is a function of the token record and
this snapshot alone.

`comparison_anchor_B` is the represented reference point at which relative
scope, episode, or time windows are resolved into the absolute anchor set used by
`validity_B`.

## 3. Structural envelope signature and interpretation

The **structural envelope signature** `Sig_B` declares the following nine
record-level dimensions and one total typed interpretation:

```text
Env_B(kappa) = (
  auth_B(kappa),
  scope_B(kappa),
  constraint_permits_B(kappa),
  use_budget_B(kappa),
  delegation_depth_B(kappa),
  validity_B(kappa),
  retention_modes_B(kappa),
  independent_targets_B(kappa),
  localities_B(kappa)
).
```

The components have the following sorts.

```text
auth_B(kappa)
  lies in the declared authority preorder;

scope_B(kappa)
  is the set of represented candidate uses permitted by the token's scope;

constraint_permits_B(kappa)
  is the set of represented candidate uses admitted by the token's declared
  constraint predicate under policy_snapshot_B's represented-data valuation;

use_budget_B(kappa)
  lies in the declared budget preorder;

delegation_depth_B(kappa)
  lies in the declared depth preorder;

validity_B(kappa)
  is the set of represented anchors at which the envelope is valid after
  resolving relative bounds against comparison_anchor_B;

retention_modes_B(kappa)
  is the set of represented retention modes permitted by the envelope;

independent_targets_B(kappa)
  is the set of represented independent targets permitted by the envelope;

localities_B(kappa)
  is the set of semantic loci at which the envelope permits use.
```

These components may be stored fields or policy-derived views of `authority`,
`scope`, and `constraints`. The theory does not require one implementation
layout. It does require every named dimension to denote a total typed
mathematical object.

For a record silent about a dimension, `policy_snapshot_B` supplies the default
interpretation. A default may be empty, universal, or another declared value,
but it is fixed before comparison and may not be chosen by the transformation.

### Current-root use budget

Under the current [Capability Token](capability-token.md) and [Linear Use Discipline](linear-use-discipline.md) root:

```text
use_budget_B(kappa) = 1
```

for every capability token record. The dimension is retained for alignment with
cross-Pattern refinement, but it is degenerate in the current root. A reusable or
multi-spend token extension must revise token lifecycle before assigning another
value.

### Provenance boundary

The current five-field token record contains an immediate `provenance_origin`
tag, while the full support graph is defined downstream. Neither object supplies
a bounded positive provenance-guarantee set that is simultaneously:

```text
record-derived;
nonvacuous;
conserved by every lawful internal transformation;
and entailed by CAP-PROV.
```

Therefore provenance is not a dimension of `Env_B` in the current root.

## 4. Structural frame validity

A frame is **structurally valid** when:

```text
all nine component interpretations are total and typed;
the authority, budget, and depth relations are reflexive and transitive;
all set-valued components use the fixed universes of policy_snapshot_B;
the represented-data valuation makes every constraint predicate denotational;
comparison_anchor_B is represented and typed;
all interpretations use one policy snapshot, locus, and episode account.
```

Structural validity does not depend on any probe-language soundness theorem.
[Capability Envelope Dominance](capability-envelope-dominance.md) is defined from `Env_B` over a structurally
valid frame.

## 5. Canonical conservation probe basis

For every structurally valid frame, the **canonical lower-bound atoms** are:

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
LocalityAllowed_B(lambda)
```

with parameters ranging over their typed frame universes.

Their denotations are fixed by `Env_B`:

```text
kappa |= Top_B

kappa |= AuthAtLeast_B(alpha)
  iff alpha ⊑_A auth_B(kappa)

kappa |= ScopeAllows_B(u)
  iff u in scope_B(kappa)

kappa |= ConstraintAllows_B(u)
  iff u in constraint_permits_B(kappa)

kappa |= UseBudgetAtLeast_B(n)
  iff n <=budget use_budget_B(kappa)

kappa |= DelegationDepthAtLeast_B(d)
  iff d <=depth delegation_depth_B(kappa)

kappa |= ValidAt_B(a)
  iff a in validity_B(kappa)

kappa |= RetentionModeAllowed_B(r)
  iff r in retention_modes_B(kappa)

kappa |= IndependentTargetAllowed_B(t)
  iff t in independent_targets_B(kappa)

kappa |= LocalityAllowed_B(lambda)
  iff lambda in localities_B(kappa).
```

`AtomLang_B` may contain additional declared lower-bound atoms.

## 6. Language soundness and probe completeness

A structurally valid frame is **language-sound** when every atom in
`AtomLang_B` is upward-closed under `⪯env[B]` in the sense of
[Linear Demand Profile](linear-demand-profile.md).

A structurally valid, language-sound frame is **probe-complete** when
`AtomLang_B` contains the entire canonical basis of §5 with exactly those
denotations.

The order of definition is deliberate:

```text
total typed Env_B
  -> envelope dominance
  -> atom-language soundness
  -> probe completeness
  -> finite separation.
```

Probe completeness is a vocabulary condition, not a theorem that refers back to
itself. [Canonical Probe Basis Separates Capability Envelopes](canonical-probe-basis-separates-capability-envelopes.md) proves the
resulting finite Hall separation.

## 7. Governing frames

A frame used to state committed authority conservation is **governing**. It is
supplied by the locus, episode, deployment policy, transformation kind, and
represented policy snapshot in force.

Every current ETC governing frame must be:

```text
structurally valid;
language-sound;
probe-complete.
```

A transformation references the applicable `B_t`. It may not author or narrow:

```text
Sig_B;
the canonical probe basis;
the authority preorder;
the comparison anchor;
the policy valuation or default decoding.
```

Additional sound atoms may be supplied by deployment policy. Any frame
refinement requires a separate conservative-refinement proof.

Structurally valid but probe-incomplete frames remain useful for operationally
restricted comparisons, mathematical counterexamples, and vocabulary audits.
They are not governing conservation frames in the current core.

### 7.1 Operational admission-frame ownership

A structurally valid, language-sound frame may also be used inside one
[Local Admission Comparison View](local-admission-comparison-view.md) for operational requirement matching. Such a
frame need not be probe-complete unless it is simultaneously used as a governing
conservation or complete structural-comparison frame.

For an operational admission frame `B_A`, the fixed deployment/policy
interpretation owns the yardstick:

```text
the authority preorder and envelope interpretation;
Sig_B and AtomLang_B;
the represented-data valuation and default decodings;
the anchor universe and the rule resolving the effective comparison anchor.
```

The candidate contributes its represented requirement atoms and operational
restriction terms, all of which must be well typed in those fixed languages. It
does **not** redefine the language, preorder, valuation, defaults, or the meaning
of the anchor against which its own demand is judged.

The current [ActionSpec Semantic Contract](actionspec-semantic-contract.md) and [Gate Schema](gate-schema.md) core tuples do
not contain a comparison-anchor field. Accordingly, in the current core the
effective admission anchor is derived from represented frame/policy inputs. A
future extension may add a candidate `AnchorRef` only as an explicit represented
contract field interpreted through a policy-owned resolver; supplying the
reference does not supply its semantics.

## 8. Identity boundary

`CapId` is not an envelope-strength dimension and is excluded from `Env_B`.
Different fresh token identities may carry equivalent envelopes while remaining
distinct linear tokens.

## 9. Open

```text
OPEN-B1
  characterize conservative governing-frame refinement;

OPEN-B2
  relate <=cap witnesses to ⪯env[B] under an explicit aligned interface frame;

OPEN-B3
  determine which parts of Sig_B are derived from token structure and which
  remain deployment declarations;

OPEN-B4
  add a structural provenance-guarantee dimension only together with a bounded
  token-level guarantee field and a transformation rule bounding every output's
  guarantees by those of one dominating source.
```

---

**Declared prerequisites**

[Capability Token](capability-token.md) · [Linear Use Discipline](linear-use-discipline.md) · [Locus](locus.md)

**Used as a prerequisite by**

[Authority Conservation](authority-conservation.md) · [Boundary Transfer Contract](boundary-transfer-contract.md) · [Canonical Probe Basis Separates Capability Envelopes](canonical-probe-basis-separates-capability-envelopes.md) · [Capability Envelope Dominance](capability-envelope-dominance.md) · [Complete Admission Frame](complete-admission-frame.md) · [Demand Profile Satisfaction](demand-profile-satisfaction.md) · [Hall-Defect Separation Characterizes Capability Envelope Embedding](hall-defect-separation-characterizes-capability-envelope-embedding.md) · [Internal Transformation Embedding Contractiveness](internal-transformation-embedding-contractiveness.md) · [Linear Demand Profile](linear-demand-profile.md) · [Local Admission Comparison View](local-admission-comparison-view.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
