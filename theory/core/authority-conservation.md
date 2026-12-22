[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Authority Conservation

## 1. Axiom

Every live capability token in committed ETC state has explicit represented
authority provenance. It originates only through:

```text
declared initial provisioning;
successful boundary receipt;
explicit capability transformation from source tokens under one lawful exclusive staged source disposition.
```

No ambient fact creates, strengthens, relocates, or duplicates authority.

## 2. Ambient authority is forbidden

Wall-clock time, host or process identity, machine location, user proximity,
hidden policy, evaluator identity, and unrepresented runtime state contribute no
authority unless represented by an explicit ETC object and rule.

## 3. Source-backed capability transformation

This section governs every explicit capability transformation from represented source tokens, including purely local transformations, boundary `Derive` transformations, and coordinated multi-locus transformations. Sections 4–6 provide an additional theorem-backed endpoint characterization only for the purely local case.

For a purely local transformation the source tokens are held by the ordinary
authority-reservation discipline. A boundary `Derive` or other coordinated
source-backed transformation may instead use the exact exclusive source-carrier
staging discipline of its boundary contract. Either way, one source token may
participate in at most one incompatible outstanding staged use, and the
transformation fixes its successful source disposition before commitment.

A transformation declares:

```text
finite source-token family Src;
finite output-token family Out;
output-to-source provenance;
envelope transformation contract;
linear source disposition;
fresh output-token allocation;
a reference to governing frame B_t.
```

`B_t` is referenced, not authored by the transformation. Under
[Authority Comparison Frame](authority-comparison-frame.md), every governing `B_t` is structurally valid,
language-sound, and probe-complete.

Every created output capability has a fresh `CapId`. A movement contract may
relocate the same live token, but movement is excluded from the local
transformation clause below. No same-identity capability revision is defined.

### Linear multiplicity

One source token is one represented linear authority line. Distinct independently
usable outputs require distinct represented source lines. Shared provenance
ancestry does not justify duplicated authority.

### No implicit capability join

Every committed output authority line must be envelope-dominated by one distinct
source line under the governing frame. Every source line assigned to justify a
new independently usable output is terminally disposed as the old independent
authority line on that commit; retaining the same source line for independent use
while also publishing its backed output would be duplication. A transformation
may cite several source tokens for provenance, transaction authorization, side
conditions, or production of several outputs, but it may not combine dimensions
from several individually weaker sources into one output envelope.

Such an **implicit capability join** is not a lawful current-root transformation,
even when the output family has smaller cardinality than the source family. A
future capability-join extension requires its own represented operator and
conservation theorem.

## 4. Endpoint envelope families

The **endpoint envelope family** at one committed local endpoint is the finite
indexed family of records of the live capability tokens in that endpoint's
[Local Capability Context](local-capability-context.md), obtained by forgetting current owner, liveness,
availability, and reservation state in the same manner as
`records_A` from [Local Admission Comparison View](local-admission-comparison-view.md).

Spent source tokens are absent from the post-endpoint family. Fresh outputs are
absent from the pre-endpoint family. Untouched tokens may occur as one literally
shared indexed subfamily in both endpoint families.

For one committed purely local internal transformation:

```text
Gamma_pre^env  = U ⊎ Src
Gamma_post^env = U ⊎ Out,
```

where `U` is the literally shared untouched indexed token family, `Src` is
lawfully reserved and disposed, and `Out` is the fresh committed output-token
family.

## 5. Local non-amplification

For every finite role-free conservation demand profile `P` under governing frame
`B_t`:

```text
Gamma_post^env |=env[B_t] P
  =>
Gamma_pre^env  |=env[B_t] P.
```

The full pre-family is available to the comparison. Untouched tokens justify
their continuing lines by identity; output provenance remains rooted in `Src`
through the independently represented provenance relation.

## 6. Consequences

A profile of `n` universal slots tests raw line count, so §5 entails:

```text
|Out| <= |Src|.
```

[Internal Transformation Embedding Contractiveness](internal-transformation-embedding-contractiveness.md) combines §5 with
the probe completeness of governing frames to derive:

```text
Gamma_post^env ⪯ctx_env[B_t] Gamma_pre^env.
```

Normalization then fixes the shared family `U` and yields an injection from
`Out` into `Src`. Therefore, **for the purely local case governed by §§4–6**, the no-implicit-join rule of §3 is theorem-backed rather than merely stipulated. Boundary and coordinated source-backed transformations remain directly governed by §3 and must carry their own typed source/output conservation witness.

## 7. Movement between loci

Destination authority at a distinct locus requires an explicit represented movement contract. The source and destination may not both retain independent use unless separately justified tokens exist. In current Core, ordinary Action contracts provide no cross-locus movement mode; the installed boundary-transaction capability plan is the represented mechanism that instantiates this requirement. Any future non-boundary movement mechanism would be an explicit theory extension and would remain subject to this axiom.

## 8. Admission cost is not mutation

Reservation and discharge used merely to authorize an ordinary effect are not a
Delegate contribution, relocation, or new token.

## 9. Boundary receipt

Boundary receipt is a permitted origin category but is defined by Gate and
transfer theory.

## 10. Conservation is not monotonicity

Conservation constrains one lawful transition. It does not assert monotonic
behavior of a transformation over ordered input contexts.

## 11. Relation to exact use

[Linear Use Discipline](linear-use-discipline.md) prevents silent reuse. Authority Conservation prevents
unrepresented or amplified authority. Neither is derived from the other.

## 12. Exclusions

The local profile clause of §§4–6 excludes boundary receipt, movement, ordinary admission discharge, aborted reservations, and coordinated multi-locus transformations. This exclusion does **not** remove those transformations from §3's general source-backed conservation and no-implicit-join law.

---

**Declared prerequisites**

[Authority Comparison Frame](authority-comparison-frame.md) · [Capability Envelope Dominance](capability-envelope-dominance.md) · [Capability Token](capability-token.md) · [Demand Profile Satisfaction](demand-profile-satisfaction.md) · [Linear Demand Profile](linear-demand-profile.md) · [Linear Use Discipline](linear-use-discipline.md) · [Local Admission Comparison View](local-admission-comparison-view.md) · [Local Capability Context](local-capability-context.md)

**Used as a prerequisite by**

[ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Boundary Transfer Contract](boundary-transfer-contract.md) · [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Delegate Adequacy](delegate-adequacy.md) · [Deployment Certification](deployment-certification.md) · [ETC-Valid Executor](etc-valid-executor.md) · [FlowGraph Edge Semantics](flowgraph-edge-semantics.md) · [Gate Attestation](gate-attestation.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Internal Transformation Embedding Contractiveness](internal-transformation-embedding-contractiveness.md) · [No Cross-Episode Authority Laundering](no-cross-episode-authority-laundering.md) · [Obligation Evaluator](obligation-evaluator.md) · [Primary Effect Projection](primary-effect-projection.md) · [Root Commitments Do Not Entail Ontology Closure](root-commitments-do-not-entail-ontology-closure.md) · [Transform Adequacy](transform-adequacy.md) · [Verdict Interface Necessity](verdict-interface-necessity.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
