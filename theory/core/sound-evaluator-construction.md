[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Sound Evaluator Construction

## 1. Purpose

For the positive evaluator classes, the strong evaluator Gates want is the
witness decision procedure wrapped as a verdict function: it accepts exactly
valid witnesses, never abstains, and has a derivable or certified truth bridge.

## 2. Structural case

If `SSE(O)` holds, there exists a closed pure total `L_ETC` term `W` such that:

```text
Decisive(W)
□(∀wq. W(w,q)=YES <-> WitValid(w,O,q))
□(∀wq. W(w,q)=YES -> OblTrue(O,q))
```

Under `T-Sound¹`, discharged by [T_ETC v1 Derivation Soundness](t_etc-v1-derivation-soundness.md), positive
verdicts are true in every v1 kernel model. That is a model-theoretic
conclusion; it is not a claim about an external system the model may or may not
faithfully represent.

## 3. Conditional deployment case

If `CSE_C(O)` holds through `P_ext`, there exists the same faithful deciding
`W` and:

```text
□(P_ext(C) ->
    ∀wq. BoundDeployment(q,C)
          -> (W(w,q)=YES -> OblTrue(O,q)))
```

Equivalently:

```text
□(P_ext(C) -> S_C^W(O))
```

where `S_C^W(O)` is the positive-verdict form of deployment-relative soundness.
In `T_ETC¹ + {P_ext(C)}`, the antecedent is discharged by derivability weakening
and modus ponens.

## 4. Construction and proof

> **Proof**
> Fix `f` witnessing `Dec(O)`:
>
> ```text
> H_dec : □(∀wq. f(w,q)=true <-> WitValid(w,O,q)).
> ```
>
> Define the closed pure total term:
>
> ```text
> W(w,q) := if f(w,q)=true then YES else NO.
> ```
>
> `Decisive(W)` is immediate. Definitional reduction gives:
>
> ```text
> □(∀wq. W(w,q)=YES <-> f(w,q)=true).
> ```
>
> Compose both directions with `H_dec` to obtain witness faithfulness:
>
> ```text
> □(∀wq. W(w,q)=YES <-> WitValid(w,O,q)).
> ```
>
> For the structural case, compose the positive direction with `□S(O)`:
>
> ```text
> □(∀wq. W(w,q)=YES -> OblTrue(O,q)).
> ```
>
> For the conditional case, `CSE_C(O)` supplies:
>
> ```text
> □(P_ext(C) -> S_C(O)).
> ```
>
> Compose witness faithfulness with that bridge inside the `P_ext(C)` scope:
>
> ```text
> □(P_ext(C) ->
>     ∀wq. BoundDeployment(q,C)
>           -> (W(w,q)=YES -> OblTrue(O,q))).
> ```
>
> By (MT-Wk), the derivation remains available in
> `T_ETC¹ + {P_ext(C)}`; because `P_ext(C)` is an axiom of that extension,
> (MT-MP) discharges the antecedent. Every semantic reading of the resulting
> derivability statement is conditional on `T-Sound¹` and, in the conditional
> case, on the certified premise actually holding. □

## 5. Fault wrapping and stability

A deployment wrapper may map **declared deterministic** failure conditions to
`UNKNOWN`. This shrinks the positive class and preserves positive soundness and
interface conformance.

An unstable wrapper whose result depends on ambient operational conditions may
remain positively sound but is not interface-conforming; Admission Determinism,
Verdict Interface Necessity, and Evaluator Erasure no longer apply.

An exception mapped to `YES` is a direct soundness violation.

## 6. Guarantee boundary

ETC does not certify `P_ext`. A deployer supplies the certificate; ETC preserves
its declared consequences. The evaluator does not acquire authority from the
certificate or from its own identity.

## 7. Scope

The theorem constructs faithful deciding evaluators. It does not decide which
obligations satisfy `SSE` or `CSE_C`, or internalize evaluator host behavior.
`T-Sound¹` is supplied externally by [T_ETC v1 Derivation Soundness](t_etc-v1-derivation-soundness.md) and is
not proved here. No later kernel version inherits it.

---

**Declared prerequisites**

[Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Boxed Implication Composition](boxed-implication-composition.md) · [Deployment Certification](deployment-certification.md) · [Evaluator Soundness Classes](evaluator-soundness-classes.md) · [Obligation Evaluator](obligation-evaluator.md) · [Obligation Provability Frame](obligation-provability-frame.md) · [Obligation Truth Layers](obligation-truth-layers.md)

**Used as a prerequisite by**

[Staged Attestation Groundedness](staged-attestation-groundedness.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
