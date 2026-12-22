[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Layer K Contextual Admission Semantics

## 1. Purpose

Pattern-level authority demand is not a syntax-wide set of authority labels. It
is the exact behavior of the current Layer K semantics while the initial
capability state varies and every other admission input remains fixed.

This note derives that object directly from `fold_lift`. It does not introduce a
second requirement interpreter whose constructor rules could drift from the
canonical fold.

## 2. Admission comparison base

An **admission comparison base** for one lifting episode is a partial frame
template:

```text
beta = (
  Sigma_noncap,
  CommittedOutputIndex,
  EvidenceSnapshot = (Artifacts, EvidenceSupport),
  PolicySnapshot,
  VisibilityProfileBinding,
  VerdictInterfaceSnapshot,
  PatternNamespace,
  FreshNameState,
  CanonicalOrders,
  K0
)
```

`Sigma_noncap` is the capability-erased committed admission state of
[Committed Admission State Capability Separation](committed-admission-state-capability-separation.md). It fixes every declared
non-capability committed coordinate while leaving the committed
capability-specific slice open.

A compatible `C_cap` supplies the capability-specific committed facts. The
coherent reconstructed state:

```text
Sigma_noncap[C_cap]
```

then determines `Gamma*` by projection. Thus `beta` denotes a family of valid
[Complete Admission Frame](complete-admission-frame.md) inputs, not a frame formed by varying `Gamma*`
against a fixed reconstructing state.

The base also contains the fixed incoming [Staged Admission Ledger](staged-admission-ledger.md) `K0`.

Fixing `K0` is required. Existing reservations, resource claims, evidence
uses, fresh claims, and transaction membership affect which later contracts may
admit.

The base excludes:

```text
private ActionSpec execution state;
Layer R graph artifacts;
Layer E scheduler or commit state;
ambient host facts;
unmodeled evaluator state.
```

**SQ6-T2 profile-fixed comparison.** `VisibilityProfileBinding=(VProfileRef(P_K),VStatic(P_K,w_K))` is non-capability fixed data in `beta`. A capability-state comparison does not vary this selected static profile, and no resulting profile-independent admission theorem follows from the comparison. The Gate receiving-frame projection also preserves the same selected-profile identity.

## 3. Compatible capability-state instantiations

A committed capability-state instantiation:

```text
C_cap
```

is **compatible with beta** when:

```text
Compat_cap(Sigma_noncap,C_cap);
every pre-existing CapId referenced by K0 exists with the same
  authority, locus, provenance, lifecycle status, and ownership;
C_cap does not collide with any fixed identity or fresh claim in beta;
all non-capability components fixed by beta remain unchanged.
```

The comparison varies committed capability state coherently. It may not silently
vary resource liveness, evidence artifacts, candidate-and-slot evidence support
declarations, policy, selected visibility profile/static witness, verdicts, canonical orders, or the incoming staged claims.

## 4. Capability-instantiated frame

For compatible `C_cap`, define:

```text
F_beta[C_cap]
```

as the unique complete admission frame whose committed state is:

```text
Sigma_noncap[C_cap],
```

whose derived capability field is:

```text
Gamma*(Sigma_noncap[C_cap]),
```

and whose capability-independent components are literally those fixed by
`beta`.

## 5. Layer K admission profile

For Pattern `P`, base `beta` and compatible `C_cap`, use the following definition where the canonical call has a result unique up to the indicated equivalence under Lifting Termination and Decidability §2.

```text
fold_lift(P; F_beta[C_cap], K0)
  = (K, R, K1).
```

The **Layer K admission profile** is:

```text
KProfile(P,beta)(C_cap)
  := [(K,R,K1)]fresh
```

where `[-]fresh` denotes the class under the relevant fixed-input instance of [Typed Admission Equivalence](typed-admission-equivalence.md), including typed procedure-local fresh renaming and the permitted omission or insertion of empty child witnesses.

A compatible slice constructs the frame. The quotient alone does not establish existence or uniqueness. Use §§6–9 on families with these obligations discharged. For a restricted family take all displayed domains relative to it. An unavailable computation supplies no residual, even a nonempty one.

The quotient does not identify:

```text
different selected pre-existing capability tokens;
different structural positions or GateKeys;
different Choice branches;
different exact residuals;
different resource claims or reservation ownership;
different verdict classes or evidence uses.
```

## 6. Full-admission domain

Define:

```text
FullAdm_K(P,beta)
  :=
  { C_cap compatible with beta |
      residual(KProfile(P,beta)(C_cap)) = Empty }.
```

This is the exact current-theory counterpart of contextual Pattern authority
demand.

A member of the domain supplies one coherent committed capability-state
instantiation under which the whole Pattern admits in this one Layer K episode.
The definition does not say that planned outputs have committed or that the
Pattern has executed.

## 7. Exact residual profile

Define:

```text
Residual_K(P,beta,C_cap)
  := R
```

from the canonical result.

Residual behavior is part of admission semantics. Two Patterns may have the same
full-admission domain and still differ materially because they stage different
prefixes or return different exact residuals outside that domain.

## 8. Staged outcome profile

Define:

```text
Stage_K(P,beta,C_cap)
  := [(K,K1)]fresh.
```

It records, up to typed fresh renaming:

```text
admitted source coverage;
selected Ordered Choice branch;
capability reservations and requirement-slot assignments;
resource-use claims;
planned output, authority, projection, and delivery roles;
Gate evaluation and boundary transaction plans;
evidence uses and structural bindings;
success, failure, and abort obligations.
```

`Stage_K` is not a semantic post-state. It is the continuation-relevant staged
contract produced by admission.

## 9. Contextual authority demand

The exact authority-demand object is the complete profile:

```text
ReqCtx_K(P) := (beta |-> KProfile(P,beta)).
```

`FullAdm_K` is its successful-domain projection. `Residual_K` and `Stage_K`
retain information that domain membership alone erases.

Coarse syntax summaries may still be defined for diagnostics:

```text
required_multiset(P)
required_set(P)
```

but neither is an exact characterization of `ReqCtx_K`.

## 10. No general upward closure

No theorem states that extending one compatible committed capability-state
instantiation with additional authority preserves membership in:

```text
FullAdm_K(P,beta).
```

Additional eligible authority may change the least fully admitting Ordered
Choice branch. The newly selected branch may stage a different ledger or leave a
later continuation inadmissible.

Same-view local requirement satisfaction over presented token subfamilies may
be monotone. Whole-Pattern admission under coherent cross-state capability
variation need not be.

## 11. Authority-demand inclusion

For a declared comparison of bases supplied by a substitution interface, write:

```text
P1 >=Req_K P2
```

when the condition below holds. The declared comparison specifies compatible pairs of capability instantiations for each compatible base pair. Require the following implication for **every** such pair `(c1,c2)` at every such base pair.

```text
c1 in FullAdm_K(P1,beta1)  =>  c2 in FullAdm_K(P2,beta2).
```

Equivalently pull both admission sets back to the same family of comparison instances by their respective projections and require inclusion there. For a common capability domain with all and only diagonal pairs this is ordinary set inclusion. For the unrestricted relation require at least one declared partner for every compatible original instantiation of each base pair. Quantify over all partners. Partial coverage establishes only a restricted relation on the declared source subset. The pairing must be fixed independently of the admission outcomes.

This is necessary for authority-safe substitution. It is not sufficient:
continuation compatibility, authority-output compatibility, Gate preservation,
failure, provenance, execution behavior, and disclosure remain separate *Pattern Subsumption* (outside Core)
obligations.

## 12. Implementation invariance target

The implementation invariance target is agreement with an ETC-valid procedure on compatible slices where canonical conformance and procedural agreement are both established. The separate theorem Admission Profile Implementation Invariance §§3–6 states the qualified result. Residuals agree exactly and retained stages agree up to typed fresh renaming. The full-admission sets agree on those slices. To cover the complete profile establish coverage over all compatible slices at every claimed base or supply the missing comparisons independently. No discarded-query agreement follows. This definition itself proves no invariance theorem.

## 13. Scope

This note varies only the initial committed capability-state instantiation for one fixed admission base.
It does not yet compare different Patterns, different resource frames, or
continuations. Those comparisons require [Pattern Substitution Interface](pattern-substitution-interface.md) and
*Continuation-Compatible Admission Refinement* (outside Core).

---

**Declared prerequisites**

[Canonical Lifting Fold](canonical-lifting-fold.md) · [Committed Admission State Capability Separation](committed-admission-state-capability-separation.md) · [Complete Admission Frame](complete-admission-frame.md) · [Exact Pattern Residual](exact-pattern-residual.md) · [Pattern Grammar](pattern-grammar.md) · [Staged Admission Ledger](staged-admission-ledger.md) · [Typed Admission Equivalence](typed-admission-equivalence.md)

**Used as a prerequisite by**

[Layer K Failure and Residual Projection](layer-k-failure-and-residual-projection.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
