[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Obligation Provability Frame

The **Obligation Provability Frame** is the fixed proof environment consisting of
the proposition language, enumerated kernel, derivability/metatheorem discipline,
soundness policy, ratification firewall, and certified-extension rule defined
below. It indexes what a `□¹φ` claim means; it is not a semantic Gate frame or a
deployment-certification object.

## 1. Language

`L_ETC¹` is a typed total language containing:

```text
Bool, Nat, finite enumerations, products, sums, records
finite dependent sums and products
FinSet and finite maps
opaque identifier sorts used by current ETC records
Authority values and declared evidence-record types
GateKey, ObligationId, SnapshotId, VerdictRef
attestation references and bounded attested-fact records
DeploymentConfig and DeploymentSnapshotId
closed total function types over these objects
```

Identifier sorts have decidable equality. Physical persons, intentions, and
unmodeled external events are absent.

## 2. Candidate kernel `T_ETC¹`

The complete v1 kernel contains only the following rule or axiom schemas:

```text
K1  Classical typed first-order logic with equality.
K2  Introduction, elimination, beta/eta, and definitional equality
    for products, sums, records, and total function terms.
K3  Peano natural-number constructors, primitive recursion, and induction.
K4  Finite enumeration, FinSet, and finite-map computation rules,
    including decidable equality and finite fold induction,
    subject to the fold availability condition in section 2.1.
K5  Definitional equations for each explicitly declared closed total
    checker term used by an obligation schema, subject to the package
    admissibility condition in section 2.2.
K6  Extensional rewriting of equal declared records and identifier values.
```

There are **no domain-semantic ETC axioms in v1**. In particular, Authority
Conservation, Gate soundness, ownership laws, and other Current Theory propositions do not
enter `T_ETC¹` as axioms. Obligation-specific soundness statements are proved
from definitions or supplied as explicit derivability hypotheses.

Opaque checker symbols such as `verify` or `zkverify` may be total Boolean
function symbols. `T_ETC¹` proves only propositions following from their
explicit defining equations; it does not infer cryptographic or real-world
soundness.

## 2.1 K4 fold availability

`FinSet(A)` carries no order. A fold over `FinSet(A)` is therefore a kernel
operation only when its declaration supplies one of:

```text
ORD   a declared linear order on A, fixing one canonical traversal;
ALG   a declared proof that the folded operation is associative,
      commutative, and unit-respecting on its result type.
```

A fold over an ordered finite structure — a list, or a finite map under a
declared canonical key order — is available without a further condition.

Neither branch is a new schema. Both restrict when the existing K4 fold entry
may be used, so that the entry denotes one determined operation. An undeclared
unordered fold is not a `T_ETC¹` term.

One available construction for the finite-conjunction certification interface of
*Deployment Fragment Completeness* (outside Core) §3 is to fold `∧` over the declared finite
range, using `ALG` when its hypotheses are proved. Ordered enumeration and formed
finite conjunctions are also available under their applicable kernel rules. The
range-coverage derivation and actual aggregate certificate supply remain separate.

`T_ETC¹` does **not** derive permutation invariance, order erasure, or
commutativity of a fold that was declared under `ORD`.

## 2.2 K5 checker categories and package admissibility

Two distinct things are called checkers, and only the second one has K5
entries:

```text
opaque total checker symbol
  a declared symbol of a closed total function type;
  no defining equations;
  its declaration supplies typing alone and no checker-specific law;
  verify, zkverify, and tpm_verify are of this kind.

declared checker term with an equation package
  a symbol accompanied by an explicitly declared finite equation package;
  those equations are the K5 entries for that symbol.
```

A K5 equation package is **admissible** only when some total function of the
declared type satisfies every equation in it. A package presented as the
orienting computation equations of a closed total term of `L_ETC¹` is
admissible by that term's own denotation; any other package must be shown
satisfiable when it is declared.

Admissibility is a declaration-time condition, not a theorem. An unsatisfiable
package imposed as equations would empty the intended model class without
refuting the universal soundness implication. Missing declaration evidence
alone does not prove unsatisfiability.

**Scope of the witness.** Satisfaction is evaluated in one interpretation
of the shared signature. The denotation argument uses the same meanings of
all referenced symbols as the equations being witnessed. Closure in term
variables alone does not establish independence from declared constants.
Separate existence assertions do not by themselves justify simultaneous
choice for interacting packages. Any use claiming nonemptiness must justify
compatibility in the chosen interpretation. This observation concerns model
construction only. It supplies no declaration syntax, forward-reference
permission, new restriction on kernel entries or exception to §5.

## 3. Derivability notation

```text
□¹φ  means  T_ETC¹ ⊢ φ
```

When the version is unambiguous, notes may write `□φ`. The box is meta-level
notation, not an internal modality; nested boxes are not formulas of `L_ETC¹`.

Used metatheorems:

```text
MT-MP    derivability is closed under modus ponens
MT-Comp  derivable implications compose by cut
MT-Nec   exhibiting a T_ETC¹ derivation establishes □¹
MT-Wk    derivability persists under explicit premise extension
```

## 4. Soundness policy

`T-Sound¹` is the statement that every `T_ETC¹` theorem holds in every intended
model interpreting its types and closed total function symbols according to
their definitions.

**Policy decision:** `T-Sound¹` is not an axiom of `T_ETC¹`, not a Gate premise,
and not a permanent unexplained assumption. It is the separate model-theoretic
obligation *T_ETC v1 Soundness Obligation* (outside Core).

That obligation is **discharged for the exact v1 kernel** by
[T_ETC v1 Derivation Soundness](t_etc-v1-derivation-soundness.md).

What the discharge licenses:

```text
T_ETC¹ ⊢ φ   =>   φ is true in every v1 kernel model.
```

What it does not license:

```text
truth of φ about a physical deployment, a cryptographic primitive,
a hardware root, an issuer, or any other unrepresented external system.
```

A v1 kernel model is a mathematical structure. Reading a model-theoretic
conclusion as a claim about a running system additionally requires that the
intended model faithfully represent that system, which is a separate reliance
question and is not established here.

Semantic conclusions drawn in an explicit premise extension additionally
require the added premises to hold; see §6.

A `□φ` claim that does not cite its kernel version is not covered by this
discharge. `T-Sound¹` is the soundness of `T_ETC¹` and of nothing else.

## 5. Ratification firewall

```text
1. Kernel versions are explicit.
2. Every kernel entry is enumerated above.
3. Current Theory residence never confers kernel membership or axiomhood.
4. Derived ETC theorems are not imported as kernel axioms.
5. New base types, eliminators, checker equations, or axiom schemas
   require conservative-extension review and a version increment.
6. Every □ claim cites the kernel version used.
```

## 6. Certified extensions

`T_ETC¹ + {P}` adds one explicit premise `P`. Derivability in the extension does
not imply semantic truth unless `P` holds and `T-Sound¹` is discharged.

## 7. Scope

This frame supports the current obligation construction and certification
proofs. Internal provability logic remains an open, separate design question.

---

**Declared prerequisites**

[Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Gate Schema](gate-schema.md) · [Pattern Structural Identity](pattern-structural-identity.md)

**Used as a prerequisite by**

[Boxed Implication Composition](boxed-implication-composition.md) · [Deployment Certification](deployment-certification.md) · [Evaluator Soundness Classes](evaluator-soundness-classes.md) · [Obligation Evaluator](obligation-evaluator.md) · [Sound Evaluator Construction](sound-evaluator-construction.md) · [T_ETC v1 Derivation Soundness](t_etc-v1-derivation-soundness.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
