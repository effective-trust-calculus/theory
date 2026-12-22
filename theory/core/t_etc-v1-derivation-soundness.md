[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# T_ETC v1 Derivation Soundness

> **Theorem scope.**
>
> This note discharges the model-theoretic soundness obligation for the exact
> `T_ETC¹` kernel of [Obligation Provability Frame](obligation-provability-frame.md).
> It does not enlarge that kernel, internalize provability, or validate any
> external cryptographic, hardware, deployment, Gate, authority, or application
> premise.

## 1. Purpose

[Obligation Provability Frame](obligation-provability-frame.md) defines:

```text
□¹ φ  :=  T_ETC¹ ⊢ φ
```

and, before this theorem, kept every semantic use of that notation relative to
the external obligation:

```text
T-Sound¹:
  T_ETC¹ ⊢ φ
  =>
  φ holds in every intended model.
```

The exact v1 kernel contains only:

```text
K1  classical typed first-order logic with equality;

K2  products, sums, records, total function terms,
    introduction/elimination, beta/eta, and definitional equality;

K3  Peano natural-number constructors, primitive recursion, and induction;

K4  finite enumeration, FinSet, and finite-map computation rules,
    decidable equality, and finite fold induction,
    subject to the fold availability condition of Frame §2.1;

K5  definitional equations for explicitly declared closed total checker terms,
    subject to the package admissibility condition of Frame §2.2;

K6  extensional rewriting of equal declared records and identifier values.
```

There are no domain-semantic ETC axioms in the v1 kernel.

This note proves the stronger open-context derivation theorem and obtains
`T-Sound¹` as its closed corollary.

## 2. v1 kernel models

A **v1 kernel model** `M` is a typed interpretation of `L_ETC¹` satisfying the
following clauses.

### 2.1 Propositions, predicates, and equality

`Prop` is interpreted classically with two-valued truth. Every typed equality
symbol is interpreted as actual equality in the corresponding semantic carrier.
Logical connectives and quantifiers receive their ordinary classical semantics.

Current theory writes predicate abstractions such as:

```text
P : DeploymentConfig -> Prop        (Deployment Certification §1)
Approved_O := λ(C,u). u ∈ C.TrustAnchorSet
                                    (trust-anchor membership example)
```

See [Deployment Certification](deployment-certification.md).

Two readings are available, and this theorem fixes the second:

```text
FOL-SUGAR
  P is a formula with a declared free parameter;
  A -> Prop is notation, not a K2 function type.

PROP-TYPE
  Prop is a carrier and A -> Prop is a K2 total function type,
  so K2 lambda abstraction is comprehension over Prop.
```

Under `PROP-TYPE`, §2.5's full set-theoretic function space validates
comprehension, so soundness holds either way. The reading is recorded because
`PROP-TYPE` means the kernel described by K1 as "classical typed first-order
logic" is in fact a full second-order structure at the `Prop`-valued function
types, and a later completeness, conservativity, or proof-theoretic-strength
claim about `T_ETC¹` must not quietly assume the `FOL-SUGAR` reading.

Nothing else in this theorem depends on the choice.

### 2.2 Booleans and naturals

```text
Bool_M = {false,true}
Nat_M  = ℕ
0_M       = 0
succ_M(n) = n + 1
```

Primitive-recursive terms receive their standard total functions on `ℕ`.

Fixing the standard naturals is part of the intended v1 interpretation. Two
consequences are recorded rather than hidden. First, this theorem claims no
completeness over nonstandard first-order models of arithmetic. Second, the
narrowness of the model class weakens the theorem as a non-derivability tool:
exhibiting a v1 kernel model in which `φ` fails is a proof that `φ` is not
derivable, and the narrower the class the fewer such counter-models exist.

### 2.3 Finite enumerations

A declared finite enumeration is interpreted by exactly its declared finite
family of distinct tagged constructors. Case analysis and its computation rules
use that finite carrier.

### 2.4 Products, sums, records, and dependent finite structure

For interpreted types `A` and `B`:

```text
⟦A × B⟧_M = ⟦A⟧_M × ⟦B⟧_M;
⟦A + B⟧_M = the tagged disjoint union of ⟦A⟧_M and ⟦B⟧_M.
```

A record is interpreted as its labeled typed product. Finite dependent sums and
products receive their ordinary finite set-theoretic interpretation.

Record equality is equality of the corresponding labeled tuple; no additional
semantic identification is introduced. This is extensionality: a declared record
carries no identity beyond its field values, so any record family whose
instances must remain distinct under equal payloads carries a declared
identifier field. The current record vocabulary satisfies this — for example
`Attest(a)` carries `AttestationId(a)` ([Gate Attestation](gate-attestation.md) §1), so two
attestations agreeing on every attested fact remain distinct artifacts.

### 2.5 Total function types

For every declared total function type:

```text
⟦A -> B⟧_M = { f | f : ⟦A⟧_M -> ⟦B⟧_M total }.
```

Lambda abstraction and application receive their ordinary extensional
interpretation. The theorem needs only an extensional total-function
interpretation satisfying the declared computation rules; the full
set-theoretic function space is the canonical v1 model construction.

### 2.6 Finite sets, finite maps, and folds

```text
⟦FinSet(A)⟧_M
```

is the family of finite subsets of `⟦A⟧_M`. Finite maps are interpreted as
finite typed partial maps with the declared lookup, insertion, update,
deletion, membership, and finite traversal operations.

A fold is interpreted according to the availability branch under which it was
declared, per [Obligation Provability Frame](obligation-provability-frame.md) §2.1:

```text
ORD  the declared linear order fixes one canonical enumeration of the
     finite carrier, and the fold denotes the iterated application of the
     folded operation along that enumeration;

ALG  the declared associativity, commutativity, and unit hypotheses make the
     iterated application independent of enumeration, and the fold denotes
     that common value.
```

Under `ORD` the denotation is well defined because the enumeration is unique.
Under `ALG` it is well defined because any two enumerations of a finite set
differ by a permutation, and a commutative monoid operation is invariant under
permutation of its finite argument multiset.

An undeclared unordered fold has no denotation and is not a `T_ETC¹` term. This
theorem infers no order-independence for a fold declared under `ORD`.

### 2.7 Opaque identifier and ETC record sorts

Opaque identifier sorts, including as applicable:

```text
GateKey
ObligationId
SnapshotId
VerdictRef
DeploymentSnapshotId
attestation references
other declared ETC identifier sorts
```

are interpreted as typed carriers with the equality discipline declared by the
language. Where the language declares an equality decider `eq_S` on an
identifier sort `S`, it is interpreted by the characteristic function of
equality on `⟦S⟧_M`, so `eq_S(x,y)` denotes `true` exactly when `x` and `y`
denote the same inhabitant.

`Authority`, declared evidence records, bounded attested-fact records,
`DeploymentConfig`, and other inert record vocabulary receive their declared
typed carriers and record structure.

No semantic law is inferred merely from the name of one of these sorts. In
particular, the model interpretation does not turn:

```text
an identifier into authority;
an Authority value into a live capability;
a GateKey into a successful crossing;
an attestation reference into source truth;
a deployment record into a certified premise.
```

### 2.8 Checker symbols

`L_ETC¹` contains two distinct kinds of checker, and only the second carries K5
entries.

**Opaque total checker symbols.** A symbol declared only by its closed total
function type, with no declared equations. Its declaration imposes only that
its interpretation be a total function of that type. A v1 kernel model must
also satisfy every other applicable clause and equation; opacity alone does
not guarantee freedom to vary the symbol while preserving those clauses.
The example checkers `verify`, `zkverify` and `tpm_verify` are opaque here. No defining equations for them are declared in this setting.

**Declared checker terms with an equation package.** A symbol accompanied by an
explicitly declared finite equation package. A v1 kernel model must interpret
such a symbol by a total function of the declared type satisfying every
equation in its package. Frame §2.2 requires package evidence. For model
construction, its interpretation of every symbol used in the equations must
agree with the common interpretation on the relevant data. The model clause
does not construct a joint interpretation.

The distinction matters because the two cases have different justifications. For
a package presented as the computation equations of a closed total `L_ETC¹`
term over an already interpreted signature, assigning its denotation
to a fresh symbol witnesses those equations by unfolding. A simultaneous
presentation would still have to justify its denotations together. For any
other package the required satisfiability evidence is supplied at declaration
time under Frame §2.2; separate evidence need not supply a common
interpretation. An opaque declaration contributes no checker-specific
equations of its own.

In neither case does the model validate cryptographic, institutional, hardware,
issuance, or real-world soundness. It validates a formal Boolean function.

## 3. Satisfaction and typed valuations

Let `rho` be a valuation assigning each free variable an element of its declared
type carrier. Write:

```text
M,rho |= phi
```

for the ordinary compositional satisfaction relation. For a context `Gamma`:

```text
M,rho |= Gamma
```

means every assumption in `Gamma` is satisfied under `rho`.

## 4. Preliminary semantic lemmas

### Lemma 4.1 — typed term interpretation

If `Gamma |- t : A`, then `⟦t⟧_(M,rho) ∈ ⟦A⟧_M`.

### Lemma 4.2 — substitution

For a well-typed substitution `s` for `x`:

```text
⟦t[s/x]⟧_(M,rho) = ⟦t⟧_(M,rho[x := ⟦s⟧_(M,rho)]).
```

The analogous formula-substitution property holds for satisfaction.

### Lemma 4.3 — equality congruence

If `⟦s⟧_(M,rho) = ⟦t⟧_(M,rho)`, then replacing `s` by `t` in any well-typed
extensional term or formula preserves denotation or truth.

Proofs are by the ordinary induction on typed term/formula construction.

## 5. Main theorem — open-context derivation soundness

> **Theorem 5.1 — T_ETC¹ Derivation Soundness.**
>
> For every v1 kernel model `M`, typed valuation `rho`, assumption context
> `Gamma`, and `L_ETC¹` proposition `phi`:
>
> ```text
> T_ETC¹ ; Gamma |- phi
> and
> M,rho |= Gamma
> ----------------------
> M,rho |= phi.
> ```

### Proof

Induct on the final rule of the finite `T_ETC¹ ; Gamma |- phi` derivation. By
the Frame §5 firewall, the final rule belongs to one of K1–K6.

**K1 — classical typed first-order logic with equality.**
The classical propositional and quantifier rules preserve satisfaction under the
ordinary two-valued semantics:

```text
modus ponens:
  M,rho |= P ;  M,rho |= P -> Q   =>   M,rho |= Q;

universal elimination:
  M,rho |= forall x:A. P(x)       =>   M,rho |= P(t);

existential introduction:
  M,rho |= P(t)                   =>   M,rho |= exists x:A. P(x).
```

Universal introduction, existential elimination, classical reasoning, and
equality introduction/elimination follow from Lemmas 4.1–4.3.

**K2 — products, sums, records, and total functions.**
Every K2 introduction/elimination rule is interpreted by the corresponding
mathematical constructor or projection: `pi_1(<a,b>) = a` holds by the product
interpretation; beta holds by Lemma 4.2; eta holds because `lambda x. f(x)` and
`f` denote the same total function under §2.5; the sum and record rules follow
from their tagged-union and labeled-product interpretations. Under the
`PROP-TYPE` reading of §2.1, abstraction at a `Prop`-valued function type is
validated by the full function space.

**K3 — naturals, primitive recursion, and induction.**
The constructor and primitive-recursion equations hold by the standard
interpretation on `ℕ`. For induction, the induction hypotheses give
`M,rho |= P(0)` and `M,rho |= forall n. P(n) -> P(succ n)`; since `Nat_M = ℕ`,
ordinary mathematical induction yields `M,rho |= forall n. P(n)`.

**K4 — finite structures.**
Finite-enumeration computation is sound by exhaustive interpretation over the
declared finite constructor family. `FinSet` and finite-map equations hold by
their standard finite interpretations. Declared equality deciders are sound by
§2.6 and §2.7: they return `true` exactly when the interpreted values are equal.
Finite structural induction follows by induction on the corresponding finite
construction.

Fold computation and fold induction are sound by §2.6. Under `ORD` the rule
computes along the unique declared enumeration. Under `ALG` the rule computes a
value invariant under enumeration, and the declared hypotheses are exactly what
that invariance requires. No permutation-invariance or order-erasure principle
is obtained for a fold declared under `ORD`.

**K5 — checker equations.**
Let the final step use a declared equation for a checker term `c` with equation
package `E_c`. By §2.8, every v1 kernel model interprets `c` by a total function
satisfying every equation of `E_c`. Therefore the equation is true in `M`.

An opaque total checker symbol has no K5 entries of its own. Its
declaration alone furnishes no checker-specific correctness principle.

This proves only the formal equation. A formal fact:

```text
verify(pk,sigma,msg) = true
```

does not by this rule entail that the key is uncompromised, that the signer
intended the message, that the primitive is secure, or that the issuer is
honest. Any such bridge requires its own represented premise or theorem.

**K6 — extensional rewriting.**
By §2.4, §2.7, and Lemma 4.3, equal record values are the same labeled typed
tuple and equal identifier values are the same inhabitant of their opaque typed
carrier, so replacing equal denotations preserves denotation and truth. K6 does
not identify merely equivalent but unequal typed identities; it does not infer:

```text
equal authority envelope -> equal CapId;
same obligation result   -> equal ObligationId;
same payload value       -> equal ResourceId.
```

Every possible final derivation rule has been covered. Therefore
`M,rho |= Gamma` implies `M,rho |= phi`. □

## 6. Closed soundness corollary

> **Corollary 6.1 — T-Sound¹.**
>
> If `T_ETC¹ |- phi`, then `M |= phi` for every v1 kernel model `M`.

Apply Theorem 5.1 with the empty assumption context. □

This discharges the external model-theoretic premise named `T-Sound¹` by
[Obligation Provability Frame](obligation-provability-frame.md).

## 7. Explicit-premise extension corollary

> **Corollary 7.1 — sound explicit premise extension.**
>
> If `T_ETC¹ + {P_1,...,P_n} |- phi` and a v1 kernel model satisfies
> `M |= P_1 ∧ ... ∧ P_n`, then `M |= phi`.

Treat the explicit premise family as the assumption context `Gamma` in
Theorem 5.1. □

This is the semantic form used by [Deployment Certification](deployment-certification.md) §4, which
transports base derivations into `T_ETC¹ + {P(C)}` by `MT-Wk` and discharges
consequences by `MT-MP`. It does not prove that a deployment proposition is
true; it proves that a derivation from a true explicit premise is
truth-preserving.

## 8. Non-vacuity of the intended v1 interpretation

Theorem 5.1 quantifies over models. Nonemptiness is a separate result.

**Opaque Boolean case.** For the signature described by the dated inventory
below, take the standard interpretation of §§2.1–2.7, including the declared
record carriers and operations, standard naturals, full total function
spaces and actual equality on nonempty opaque identifier carriers. Respect
the fold availability conditions of §2.6. Give each opaque Boolean checker
the constantly false function on its own input carrier. These are total even
on empty inputs. With no K5 packages there are no further equations to meet,
so this exhibits a model and makes Corollary 6.1 nonvacuous for that case.
Use on another inventory requires checking that inventory.

**Scope of generalization.** Over a fixed lawful base, a finite list of
fresh symbols with computation equations of closed total terms over the
base and earlier symbols has a simultaneous interpretation. At each step
interpret the term in the structure already obtained, assign its denotation
to the fresh symbol and unfold. Earlier equations are preserved since they
mention only unchanged symbols. More generally the same induction works for
finite blocks if at each reached step the supplied block assignment satisfies
its equations over that very prefix and earlier truth is preserved. Either
argument needs compatible assignments, not independent existential witnesses
with unspecified ambient interpretations. Neither argument admits a package or
authorizes any reference pattern. Extension over each old model, together with
the old-model reduct property for expanded models, establishes old-language
semantic conservativity; existence over one chosen base does not. Neither
construction by itself establishes proof-theoretic conservativity or
authorizes a kernel extension. See §11.

New checker equations fall under §11.

## 9. Adequacy gaps that are not soundness gaps

Two constructs are named by the language but reached by no kernel rule. Neither
threatens Theorem 5.1 — with no rule there is nothing to derive, and soundness
is preserved trivially — but both bound what the kernel can be used for, and
neither should be discovered later by a failed proof.

```text
DEPENDENT ELIMINATORS
  Frame §1 lists finite dependent sums and products, and §2.4 above
  interprets them, but K2 enumerates introduction/elimination only for
  products, sums, records, and total function terms. No rule schema covers
  a dependent eliminator. Dependent structure is therefore present as
  carriers and absent as reasoning.

IDENTIFIER EQUALITY DECISION
  Frame §1 states that identifier sorts have decidable equality, and §2.7
  above interprets the decider, but K4's decidable-equality entry scopes to
  finite enumeration, FinSet, and finite maps. No rule connects an
  identifier-sort decider's Boolean result to the equality proposition.
```

Either gap is closed by a rule addition, which is a kernel extension and
therefore requires conservative-extension review, a version increment, and a
re-proved or transported soundness theorem under Frame §5 item 5. Closing them
is not in scope here.

## 10. Non-results and firewalls

This theorem does **not** prove:

```text
cryptographic soundness of verify, zkverify, or another checker;
truth of deployment approval lists;
integrity of an external proof checker or proof artifact;
truth of a deployment-certified premise merely from certificate presence;
soundness or completeness of a particular obligation evaluator;
Gate correctness or Successful Gate Crossing;
Authority Conservation;
ownership or capability law;
physical side-channel security;
an internal reflection rule □¹phi -> phi;
an internal modal logic for □¹;
soundness of a future T_ETC kernel version.
```

The conclusion is model-theoretic and version-indexed:

```text
derivability in the exact T_ETC¹ kernel
  =>
truth in every v1 kernel model.
```

**The residual gap after discharge.** A v1 kernel model is a mathematical
structure. [Deployment Certification](deployment-certification.md) §3 reads `Cert_C(P) -> P(C)` as
conditional on `T-Sound¹`; after this discharge that reading becomes a
statement holding in every v1 kernel model, and **not** a statement that the
physical deployment `C` has property `P`. The remaining distance is the fidelity
of the intended model to the deployment it purports to describe, which is a
separate reliance question this theorem neither raises nor settles. A promotion
that reports `T-Sound¹` as discharged without carrying this sentence converts a
model-theoretic result into a deployment-assurance claim.

## 11. Conservative-extension boundary

[Obligation Provability Frame](obligation-provability-frame.md) §5 requires a version increment and
conservative-extension review for new base types, eliminators, checker
equations, or axiom schemas. Accordingly this theorem proves only `T-Sound¹`.

A future `T_ETC²` or other kernel revision requires either a new soundness
theorem or a conservative-extension theorem transporting the v1 result. No later
kernel inherits soundness merely by retaining the name `T_ETC`. Any `□` claim
that does not cite its kernel version is not covered.

## 12. Soundness proof checklist

The proof discharges four obligations for this kernel.

```text
[met]  explicit model interpretation for every current L_ETC¹ carrier family
       — §2, with the FinSet fold clause now resting on a declared
       availability condition rather than on an undeclared operation contract,
       and with the two constructs of §9 named as interpreted-but-unreachable;

[met]  derivation-induction proof covering K1-K6 — §5;

[met]  dated checker-equation audit and external-truth firewall — §2.8, §5 K5, §8, §10;

[met]  one theorem establishing T-Sound¹ — Corollary 6.1.
```

---

**Declared prerequisites**

[Obligation Provability Frame](obligation-provability-frame.md)

**Used as a prerequisite by**

None declared

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
