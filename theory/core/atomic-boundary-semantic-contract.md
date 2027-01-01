[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)


# Atomic Boundary Semantic Contract

> **Scope.** This definition adopts the following schema and interface elements
> from *Atomic Boundary Semantic Representation Naturality* (outside Core).
>
> ```text
> the static Atomic Boundary Semantic Contract;
> boundary execution-input and failure families;
> commit checks / evaluation skeleton / failure resolver;
> boundary capsule/input/result schema;
> contained-action preservation clauses;
> boundary representation-system / closure interface.
> ```
>
> The elements listed here are part of Core. This definition adds no Boundary
> Transaction effect, authority source, generator, or terminal outcome.
> It does **not** adopt the source note's quotient/naturality
> theorems or its blanket-natural-current-boundary-plans claim. Checklist
> provenance is recorded in section 19.

## 1. Purpose

[Boundary Transaction Envelope](boundary-transaction-envelope.md) owns one finite all-or-nothing **successful
effect shape**.

[Realized Execution Problem](realized-execution-problem.md) requires one complete deterministic
`Success/DeclaredFailure` contract for every Atomic group.

This definition supplies the exact static semantic companion that Layer E closes with the boundary capsule.

For one admitted Gate-flat:

```text
BTxnPlan(b),
```

bind exactly one **Atomic Boundary Semantic Contract** to the admitted transaction:

```text
ABSemContract(b).
```

The static companion is keyed by:

```text
BoundaryTxnPlanId b.
```

It is fixed after the Gate body is completely admitted and before Layer E. It may be stored inline with a retained transaction package or by one exact factor-owned reference keyed by `b`; it need not be a field of the `BTxnPlan(b)` tuple.

It is not a successful semantic effect and contributes no primary coordinate.

## 2. Contract

```text
ABSemContract(b)
  =
(
  BExecRef_b,
  BFail_b,
  BSuccRole_b,
  Check_b,
  EvalSkel_b,
  FailResolve_b,
  BSem_b,
  ABRep_b,
  ABRepClosure_b
  ).
```

Every family is finite and fixed before Layer E selects the transaction's Atomic
group.


Its semantic identity is the exact contract bound to that `b`, not a later
lookup by GateKey or endpoint similarity.

## 3. Boundary execution-input references

`BExecRef_b` is the finite family of transaction-level fixed execution-input
references not already owned by one contained ActionSpec.

Every member declares:

```text
identity;
semantic type;
source class;
snapshot / episode rule;
privacy class;
exact use role;
representation support.
```

It may not authorize:

```text
ambient host input;
wall-clock input;
scheduler identity;
retry count;
undeclared service lookup;
mutable external state;
Gate re-query.
```

Contained ActionSpec inputs remain owned by their contained occurrence contracts.

## 4. Boundary failure family

`BFail_b` is the finite typed family of transaction-level declared semantic
failures.

Every class fixes:

```text
one stable transaction-local failure-class role;
one bounded payload schema;
one source-role family;
one source-preserving staged-claim finalization;
one allowed failure event-role family;
privacy / disclosure constraints.
```

Contained ordinary failures remain exact source facts:

```text
(tau,c).
```

The Atomic contract may aggregate or prioritize them only through the declared
boundary failure resolver.

For each:

```text
C in BFail_b,
```

the contract also fixes one finite allowed transaction-native failure-event role
family:

```text
BFailEventRole_b(C).
```

[Commit Contract Event Schema](commit-contract-event-schema.md) supplies the generic Atomic transaction-
failure role type. For boundary group `q_b`, the static event schema instantiates
that type from `BFailEventRole_b(C)`. Each such publication carries exact typed
references to the complete atomic failure-source family of the outcome
([Realized Execution Problem](realized-execution-problem.md) §2.3.1), not a summary. That family is not
recoverable from the class and finalization alone (§2.3.1 clause 6). Those
roles publish only on the matching:

```text
DeclaredFailure(C).
```

They are distinct from ordinary child-local failure roles, source-indexed
descendant BlockRecord roles, and successful boundary record/attestation roles.


## 5. Boundary success roles

`BSuccRole_b` is the complete finite value-bearing success-role family required
to instantiate the successful Boundary Transaction envelope.

It may include payload roles for:

```text
manifest / carrier validation;
contained Action results;
boundary record / attestation production;
delivery / carriage publication;
transaction-native bounded result roles.
```

It does not create new semantic-effect channels beyond
`Boundary Transaction Envelope` channel exhaustiveness.


### 5.1 Crossing-record value-source fidelity

For each retained member `j` whose `GateRecordObsPlan_b(j)` has
`role_P = GateCrossingRecord`, `BSuccRole_b` contains one corresponding
**value-bearing record publication template**, indexed by the single
`StructuralRecordRoleKey(b,j)` owned by [Commit Contract Event Schema](commit-contract-event-schema.md) §5.1.
The template carries *by value* the exact K-formed role-only grounding
`StructuralRecordRoleKey(b,j)` required by [Bounded Boundary Record](bounded-boundary-record.md) §3.2
(GR-ROLE). If `j` also satisfies the narrow first-scope constructor of Bounded Boundary Record
§3.3, that same template carries the complete finite `CRSpec_b(j)` *by value*.

For precisely these fixed components, the boundary capsule `BInput_b`,
`BCap_E(b)`, committed `Σ_0`, a predecessor or same-step event, an external
registry, and a Layer E-time read are **not** alternative sources. In
particular the still-uncommitted `Crossing(χ)`, `Manifest_χ`,
`BoundaryCrossingRecord(χ)`, and `CommitGround_F(r)` may not appear as
precommit values used to authorize or populate the very Success that creates
them. The retained prospective `χ^plan` and its typed `ManifestOf` designation
are sufficient; publication-status interpretation occurs only on Success.

`CloseBoundaryContract(ABSemContract(b),BCap_E(b))` preserves the exact
record-template values under its declared `ABRepClosure_b` representation
witness; `AtomicClosure(q_b)` does not rederive them. Successful assembly
publishes the values through the Commit Contract Event Schema record role as Bounded Boundary Record's GR-ROLE/GR-CORE
require. Failure publishes no successful record. The source contract owns
the obligation to establish this fidelity; it is not a new runtime check, an
extra failure class, or permission to use an outcome as its own input.

This obligation fixes only role grounding for general crossing records, and
only the full eight-field core for the exactly first-scope record class. It
does **not** require all other record families or optional record fields to be
K-static, reclassify attestations, or discharge the separate admission, G2,
`RTypingCert`, representation, or construction obligations.

### 5.2 Direct boundary capability-output template fidelity

For each statically formed output position `(s,k,i)` of `CapabilityPlan_b`,
`BSuccRole_b` contains exactly one **value-bearing** success template
indexed by `BoundaryDARoleKey(b,s,k,i)` ([Commit Contract Event Schema](commit-contract-event-schema.md)
§§2.1, 3.0). Its values are fixed by the retained Layer K envelope:

```text
Out_e[i] token-record shape (all non-CapId fields);
CapOut^plan_b(s,k,i) : CapId (the GateCapOutClaim_b(s,k,i) value);
exact source token β_xfer^plan(s_e) designated by m_e(i), with its witness;
governing authority frame B_t;
output provenance and terminal source disposition;
receiving ownership locus λ⁺.
```

The output token is formed from that record shape and that supplied
identity **only on Atomic Success**. The name is not a precommit token; no
source is read from the poststate to construct a success output.
`BInput_b`, `BCap_E(b)`, an external registry, a private result, a later
committed event or a Layer E-time lookup cannot replace any K-fixed
field. `CloseBoundaryContract` retains these by-value fields under its
`ABRepClosure_b` witness, and the whole result's matching
`EventSchema(q_b)` publishes exactly those values; it does not add a
success role or select another identity. `EvalSkel_b` §7 does not generate
roles. A failure produces none of these successful output records and
releases their prospective `CapId` claims. This is role/field fidelity,
not a new authority source or additional transaction channel.

## 6. Commit checks

`Check_b` is the finite transaction-level commit-check family.

Every check is classified as:

```text
Prevalidated
```

or:

```text
Outcome.
```

A prevalidated check is fixed before the private atomic evaluation.

An Outcome check evaluates only exact declared capsule values and returns either:

```text
Pass
```

or one declared bounded candidate failure source.

## 7. Atomic evaluation skeleton

`EvalSkel_b` is one finite semantic coordinator over:

```text
contained ActionSpec evaluators;
boundary primitives;
Outcome checks;
failure-source collection;
failure resolution;
success assembly.
```

It may not introduce:

```text
new Pattern structure;
new Gate;
new Action Occurrence;
new transfer slot;
new authority requirement;
new output role;
undeclared query;
scheduler-dependent semantic choice.
```

## 8. Failure resolver

Let:

```text
CandFail_b
```

be the complete finite candidate failure-source family produced by one evaluation.

`FailResolve_b` is total and deterministic on every nonempty candidate family:

```text
FailResolve_b
  : NonEmptyFinite(CandFail_b)
    ->
    BFail_b.
```

It preserves:

```text
source roles;
contained (tau,c) meaning;
failure class;
bounded payload semantics;
privacy;
staged-claim disposition.
```

Runtime discovery order is not semantic input.

## 9. Boundary semantic input and result

Let:

```text
BInput_b
```

be the exact boundary execution capsule presentation containing:

```text
manifest values;
carrier views;
contained occurrence capsules;
boundary execution-input values;
check inputs;
bounded typed references.
```

Define:

```text
BResult_b
  =
BoundarySuccess(BSuccess_b)
  +
BoundaryDeclaredFailure(BFailure_b).
```

No constructor exists for:

```text
partial commit;
crossing-only;
receiver-only;
some contained Success;
operational abort.
```

## 10. Transaction private semantics

```text
BSem_b
  : BInput_b
    partial->
    BResult_b.
```

It:

```text
evaluates only EvalSkel_b;
uses the fixed upstream Gate verdict;
collects the complete candidate failure family;
uses FailResolve_b whenever that family is nonempty;
otherwise assembles every declared success role.
```

Partiality is not itself a semantic failure.

## 11. Contained-action preservation

For every contained occurrence `tau`:

```text
the evaluator is exactly Sem_{a_tau};
the capsule is its exact declared restriction;
Success agrees with its declared result roles;
contained DeclaredFailure contributes one exact candidate source;
no contained successful effect commits on Atomic failure;
ActionOccurrenceId and locus remain distinct;
local derivation remains local;
one contained result cannot be reassigned to another origin.
```

Atomic enclosure does not rewrite contained semantics.

## 12. Boundary semantic representation system

`ABRep_b` is one finite typed semantic representation system over:

```text
manifest;
carrier;
contained capsule;
boundary input;
check input;
bounded reference;
success result;
failure result.
```

It preserves:

```text
Gate / evaluation role;
transfer slots and modes;
endpoints;
ownership effect;
authority provenance shape;
projection classification;
record scope;
contained Action representation systems;
success/failure disjointness;
failure class/source roles;
Atomic group identity;
no-proper-prefix publication.
```

It is exact semantic representation equivalence, not approximate behavioral
similarity.

## 13. Boundary representation-closure witness

`ABRepClosure_b` is one tagged representation-closure witness:

```text
ABRepClosure_b
  in
NaturalityCertificate(ABNat_b)
  +
QuotientNativeBoundary(ABQuot_b).
```

### 13.1 Naturality-certificate form

`NaturalityCertificate(ABNat_b)` certifies representation naturality of:

```text
BSem_b;
boundary primitives;
Outcome checks;
FailResolve_b;
success assembly;
EvalSkel_b;
capsule extraction;
no-proper-prefix publication.
```

The certificate is bound to the exact schema versions and retained transaction
contract. A schema change invalidates it unless transported by a separate
theorem.

### 13.2 Quotient-native form

`QuotientNativeBoundary(ABQuot_b)` declares that the boundary semantic operator
is already defined on the chosen semantic quotient interface and therefore does
not require a separately encoded naturality certificate.

The quotient-native declaration must still expose enough typed structure to
check:

```text
success/failure non-collapse;
failure-class/source preservation;
contained-action origin preservation;
no-proper-prefix publication;
no undeclared read or effect channel.
```

This is the boundary specialization of [Semantic Representation Naturality](semantic-representation-naturality.md);
it is not a weaker representation discipline.

## 14. Closure into Layer E

Let:

```text
BCap_E(b)
```

be the exact boundary capsule supplied at the R-to-E handoff.

Define:

```text
CloseBoundaryContract(
  ABSemContract(b),
  BCap_E(b)
)
  =
AtomicClosure(q_b).
```

The resulting closed contract is the exact Atomic contract supplied downstream to Layer E. A consuming execution-problem definition is valid only when this closure satisfies the following intrinsic boundary-Atomic clauses:

```text
has exactly b and its contained occurrences as semantic origins;
reads no undeclared value;
has one deterministic finite Success/DeclaredFailure semantics;
fixes the complete Atomic failure-source family;
fixes source-preserving failure claim finalization;
publishes the complete transaction envelope on Success;
publishes no successful envelope effect on DeclaredFailure;
carries the exact ABRepClosure_b representation-closure witness;
introduces no undeclared semantic channel.
```

## 15. Publication law

On:

```text
BoundarySuccess,
```

the contract publishes exactly one complete Boundary Transaction success delta.

On:

```text
BoundaryDeclaredFailure,
```

it publishes:

```text
one Atomic Failed result;
the exact BFailEventRole_b(C)-indexed bounded transaction failure event family;
the source-preserving direct-failure claim finalization;
the downstream failure-propagation delta;
```

and no successful boundary or child effect.

No proper successful prefix is a semantic transition.

## 16. Relationship to Boundary Transaction Envelope

The envelope remains the owner of:

```text
successful effect shape;
transfer plans;
crossing role;
child occurrence family;
records;
delivery plans;
commit conditions.
```

`ABSemContract(b)` owns:

```text
transaction-level private execution inputs;
transaction-level failure/result semantics;
failure resolution;
value-level atomic coordination;
representation closure.
```

Neither owner substitutes for the other.

## 17. Commit / NonCommit terminology

At the envelope successful-effect layer:

```text
Commit
```

means the complete success envelope publishes.

```text
NonCommit
```

means none of the successful envelope publishes.

At Layer E:

```text
Success
  -> Commit;

DeclaredFailure(C)
  -> NonCommit.
```

An operational abort before semantic commitment produces no Layer E terminal
result and no envelope Commit.

`NonCommit` is not a third semantic terminal outcome.

## 18. No generator change

This contract contributes no primary effect merely by existing.

It does not alter:

```text
LS;
LE;
LC;
DA;
PO;
DC.
```

Its successful effects are exactly the effects already classified by
[Primary Effect Projection](primary-effect-projection.md).

## 19. Certification boundary

Installing this definition does not certify every concrete boundary contract.
The intrinsic Current-Theory validity conditions for one closed Atomic contract
are the clauses of section 14 together with the consuming requirements of
[Realized Execution Problem](realized-execution-problem.md).

*Atomic Boundary Semantic Representation Naturality* (outside Core) section 40 supplies
Research provenance and an audit checklist:

```text
R1      discharged by this canonical Current-Theory home;
R2-R14  per-contract audit criteria for one concrete ABSemContract(b);
R15-R16 standing obligations of the surrounding Research program,
        not per-instance validity conditions;
R17     the standing Gate-flat / no-nested-transaction scope restriction.
```

The checklist is provenance and audit guidance. It creates no Current-Theory
dependency and does not add to or override the validity clauses of section 14.

## 20. Scope

Current version:

```text
Gate-flat only;
one Atomic group;
no nested Boundary Transaction;
no physical distributed-transaction requirement;
no totality theorem;
no new direct boundary PO channel.
```

---

**Declared prerequisites**

[ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Boundary Transaction Realization](boundary-transaction-realization.md) · [Bounded Boundary Record](bounded-boundary-record.md) · [Commit Contract Event Schema](commit-contract-event-schema.md) · [Failure Propagation Contract](failure-propagation-contract.md) · [Semantic Representation Naturality](semantic-representation-naturality.md)

**Used as a prerequisite by**

[Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Local Commit Determinacy](local-commit-determinacy.md) · [Realized Execution Problem](realized-execution-problem.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
