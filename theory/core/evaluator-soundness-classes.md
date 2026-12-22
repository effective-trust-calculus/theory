[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Evaluator Soundness Classes

## 1. Evaluator properties

For an [Obligation Evaluator](obligation-evaluator.md) `W` and obligation schema `O`:

```text
PositiveSound(W,O)   := ∀ w q. W(w,q)=YES -> OblTrue(O,q)
WitnessFaithful(W,O) := ∀ w q. W(w,q)=YES <-> WitValid(w,O,q)
Decisive(W)          := ∀ w q. W(w,q) ∈ {YES,NO}
```

A **faithful deciding evaluator** is decisive and witness-faithful.

## 2. Positive-soundness triviality

```text
W⊥(w,q) := NO
```

is positively sound for every obligation. Consequently the classes below do
not classify mere positive-soundness existence. They classify the structural and actually certified proof routes to a faithful
deciding semantic evaluator. Lawful query access, effective host realization
and actual invocation are separate responsibilities.

## 3. Soundness implications

The global soundness implication is:

```text
S(O) := ∀ w q. WitValid(w,O,q) -> OblTrue(O,q)
```

For a fixed declared deployment configuration `C`, define:

```text
BoundDeployment(q,C) :=
  the deployment snapshot reference of q resolves to C

S_C(O) := ∀ w q.
  BoundDeployment(q,C)
  -> (WitValid(w,O,q) -> OblTrue(O,q))
```

`S_C(O)` is the correct bridge target for deployment-relative obligations. It
does not assert soundness for queries bound to another deployment.

The global implication entails every deployment-relative one:

```text
S(O) -> S_C(O)
```

by weakening.

## 4. Core predicates

Here `□` abbreviates `□¹`, derivability in the v1 kernel `T_ETC¹`. The
certified route and `ℰ_C` are relative to the fixed declaration setting of
[Deployment Certification](deployment-certification.md).

```text
WFO(O) := OblTrue(O,·) ∈ Prop(L_ETC)

DIC(O) := OblTrue(O,q) ≡_def ∃w'. WitValid(w',O,q)

Dec(O) := ∃ f : Witness_O -> QueryContext_O -> Bool.
            □(∀wq. f(w,q)=true <-> WitValid(w,O,q))
```

`Dec(O)` is what makes a witness-faithful decisive evaluator constructible.

## 5. Evaluator-existence conditions

```text
SSE(O) := WFO(O) ∧ □S(O) ∧ Dec(O)
```

Reading: a faithful deciding evaluator exists whose truth bridge is derivable
for every well-formed query context.

For fixed deployment `C`:

```text
CSE_C(O) := WFO(O) ∧ Dec(O)
            ∧ ∃ P_ext : DeploymentConfig -> Prop(L_ETC).
                Cert_C(P_ext)
                ∧ □(P_ext(C) -> S_C(O))
```

Reading: a faithful deciding evaluator exists whose truth bridge is derivable
for query contexts bound to `C`, under a premise certified for `C`.

## 6. Faithful-evaluator boundary

```text
ℰ_C := { O | CSE_C(O) }
```

`ℰ_C` is the class of schemas admitting a faithful deciding semantic evaluator
through the actually supplied certified-premise route in deployment `C`. It is
not the entire structural-or-certified positive region and not the class of
schemas with some positively sound evaluator. The `SSE` route uses no
deployment certification. `CSE_C` requires actual accepted supply, not mere
truth or existence of an accepting certificate.

## 7. Four classes

```text
Class I:    SSE(O) ∧ DIC(O)
Class II:   SSE(O) ∧ ¬DIC(O)
Class III:  CSE_C(O) ∧ ¬SSE(O)
Class IV:   ¬SSE(O) ∧ ¬CSE_C(O)
```

Class IV means neither displayed proof route holds, not that all faithful
deciding semantic evaluators are impossible. The four classes partition the
logical assurance routes; their positive region is `SSE(O) ∨ CSE_C(O)`.
`ℰ_C` remains the literal certificate-dependent region of §6, and need not
contain every structurally sound schema. A premise-free deployment-relative
bridge `□¹S_C(O)` that is not global does not by itself establish either route
without actual certification. Weaker positively sound or partial evaluators
may still exist. These classifications are not effective membership tests.

## 8. Scope

Definitions only. Construction is [Sound Evaluator Construction](sound-evaluator-construction.md); population
results are the formal and deployment fragment completeness theorems.

---

**Declared prerequisites**

[Deployment Certification](deployment-certification.md) · [Obligation Evaluator](obligation-evaluator.md) · [Obligation Provability Frame](obligation-provability-frame.md) · [Obligation Truth Layers](obligation-truth-layers.md)

**Used as a prerequisite by**

[Sound Evaluator Construction](sound-evaluator-construction.md) · [Staged Attestation Groundedness](staged-attestation-groundedness.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
