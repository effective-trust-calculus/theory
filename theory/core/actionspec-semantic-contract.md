[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# ActionSpec Semantic Contract

## 1. Purpose

An ActionSpec is one finite static semantic box.

It is richer than a primitive effect label and smaller than Pattern structure.
It supplies the fixed resource, authority, evidence, and effect interface needed
for one ordinary action proposal without becoming a hidden workflow language.

## 2. Schema, application, and occurrence

Distinguish:

```text
ActionSpec schema a:
  reusable finite static contract

action application template t = a[β_ref, π]:
  schema with typed input references and immutable parameter bindings

resolved closed proposal c = t ⇓_F = a[β_in, π]:
  template after every input reference resolves in one complete frame

Action occurrence τ:
  one successfully admitted dynamic instance of c
```

An application template does not yet contain:

```text
an ActionOccurrenceId
selected capability tokens
selected evidence artifacts
fresh output identities
execution results
committed effects
```

## 3. Abstract schema

An ActionSpec schema is the finite tuple:

```text
a = (
  Name_a,
  In_a,
  Out_a,
  Disp_a,
  IdPol_a,
  Rel_a,
  Use_a,
  UseAct_a,
  Req_a,
  Evid_a,
  AuthMut_a,
  Proj_a,
  Aux_a,
  Sem_a
)
```

where every component is fixed before admission. The additional `UseAct_a`
component is the explicit finite family of Action-wide authority-use sites; it
is a subfamily of `Use_a`, not an additional authority profile.

## 4. Input slots

```text
In_a = <x₁, ..., x_m>
```

is a finite indexed family of typed input slots.

Each input slot declares:

```text
stable schema-local SlotId
required resource type
one disposition in {Borrow, Advance, Retire}
finite structural constraints
a finite set of authority-use roles
```

A slot is not a ResourceId or resource occurrence. Its authority-use roles
are the input-attached destination family `UseIn_a(x)` of §10, not a second
source of authority.

Under the admission-selected profile `P_K`, the **ActionSpec input view** of a
slot `x` with required resource type `T` is `ResView_{P_K}(T)`
([Visibility Profile Selection Contract](visibility-profile-selection-contract.md) §2.2). It is the exact item that
`ResourceAvailability`, `PlannedResourceSupply` and the input form of
`ResourceDerivationPlan` carry for `x` (Action Occurrence Realization §§3, 6;
Canonical Realization §9.1). Check V3 of §13 requires it to be defined. It types
a planned carriage item; it grants no read, availability or disclosure.

## 5. Input references and resolved binding

At application locus `lambda_a`, an application template supplies:

```text
β_ref : In_a -> InputRef
```

using [Pattern Carrier Reference](pattern-carrier-reference.md). The template is **resolved in frame `F`**
when every reference has one type-correct semantic resolution:

```text
β_in(x) = resolve_F(β_ref(x)).
```

The resulting closed proposal records those exact resolved occurrences and
requires the declared input types. Candidate-site resource locality is **not**
part of the denotation map `t downarrow_F`; after closure, the canonical admission
procedure validates each bound occurrence under the applicable
`ResourceLocal_A(rho,lambda_a)` judgment before the occurrence can admit.

By default `β_in` is injective. If one resource serves several conceptual roles,
those roles belong to one slot.

Incoming-ledger claim compatibility is **not** part of `t downarrow_F`: the
closed proposal is formed from the fixed frame and template. The canonical
admission procedure separately rejects a bound occurrence already claimed by an
incompatible staged operation in `K_0`.

An unresolved future-output reference is not a resource occurrence and cannot be
reserved, owned, borrowed, advanced, retired, or used as authority. Unless the
reference carries a prospective binding under §5.1, the Atom remains
unavailable until the producer output has committed.

## 5.1 Prospective input binding

A `FutureOutputRef` whose resolution is `Planned(rho; tau_p, y)`
([Pattern Carrier Reference](pattern-carrier-reference.md) §5.1) gives its slot a **prospective binding**.
A template whose other references all resolve in `F` and which has at least one
prospective binding is **prospectively closed**:

```text
ProsClosed(t; F, B, K) = (
  the closed current bindings of every other slot, exactly as in t downarrow_F;
  for every prospective slot x:
    Planned(rho_x; tau_p, y), its type T and producer locus loc(tau_p)
)
```

A slot may carry a prospective binding only when:

```text
Disp_a(x) = Borrow;
the slot's finite structural constraints are empty;
the slot's authority-use roles are empty, i.e. `UseIn_a(x)` is empty (§10);
IdPol(y) at the producer is Fresh;
the producer output type equals the slot's required type.
```

A prospective binding asserts no liveness, ownership, availability, structural
fact or content of `rho`. Layer K may not evaluate a committed structural
predicate on `rho`, read its content, or satisfy any authority requirement with
a capability the producer will create. The exact input binding
`beta_in(x) = rho` becomes a committed current binding only at Layer E, after
the producer commits Success and the consumer group is Ready
([Ready Commit Group](ready-commit-group.md) §4).

`t downarrow_F` is unchanged for every template without `FutureOutputRef`.
Injectivity of `beta_in` is checked over typed occurrence identity across both
binding forms. Other slot-local conditions, such as authority-bearing or
structurally constrained prospective slots, are outside this binding and would
need a separate extension.

## 6. Input dispositions

```text
Disp_a(x) ∈ {Borrow, Advance, Retire}
```

has the meaning fixed by [Linear Use Discipline](linear-use-discipline.md).

Disposition is schema structure. Private execution content may not choose a
different disposition at runtime.

## 7. Output slots

```text
Out_a = <y₁, ..., y_n>
```

is a finite indexed family of typed output slots.

Each output slot declares:

```text
stable schema-local SlotId
resource type
one identity policy
finite structural constraints
a finite set of authority-use roles
```

A successfully completed occurrence produces exactly one output occurrence for
each output slot.

A declared execution failure may prevent completion. It does not alter the slot
family or create a different output arity. The slot's authority-use roles are
its declared output-attached destination family `UseOut_a(y)` of §10.

**Structural-constraint transport.** The finite structural constraints of an
input slot (§4) or output slot are fixed static declarations. For a fixed
ordinary Action application, let `B` and `B′` be corresponding structurally
typed binding environments. The established-identity correspondence `ι` is
sort-preserving, fixes non-fresh coordinates and declarations, and carries
established represented identities and their exact structural incidences.
For the finite new draw positions, choose on each side any injective assignment
of eligible unused representatives of each declared sort, disjoint from the
established identities. For this constraint test, eligibility means membership in the typed frame supply after fixed unavailability and established claims. An allocation policy may further restrict actual formation. Do not use its output choice or any spelling-dependent subset to restrict the structural-constraint test. Pair the assignments by matching introducing origin
and sort, extending `ι` to `ι̂`. Rebuild the dependent references using this
pairing, keeping fixed all non-name coordinates of the compared declaration
and carrying its represented equality and structural incidence.

The domain of this pairing is established by typed binding formation and
ordinary name-side eligibility independently of any slot constraint being
compared; it includes structurally typed pre-check environments, not just
admitted results. Do not assume preservation of a slot predicate, or of an
arbitrary relation on raw unused supply elements, to decide whether the
pairing is permitted. For every finite slot structural constraint `c`, require

```text
Sat(c, B) = Sat(c, ι̂ B).
```

Exact equality and incidence tests on fixed or transported represented
identities are permitted. A predicate selecting a proper subset of otherwise
eligible unused representatives by their spelling, or by a name-indexed
relation that is not carried from the represented origin/role structure, is
not an ordinary slot structural constraint in this Core. The law also covers
names staged by an earlier admission through the established map. It gives no
permission to inspect an uncommitted carrier, to choose a new authority match,
or to evaluate a constraint at an unauthorized stage. An input slot's current
binding is a committed occurrence, and a prospective slot carries no finite
structural constraints (§5.1). The separate Gate transfer-slot
`binding_constraints` coordinate is not governed by this ordinary-slot law.

## 8. Output identity policy

```text
IdPol_a(y) ∈ {Fresh, Preserve(x)}
```

### Fresh

A Fresh output receives a fresh ResourceId and its initial internal occurrence.
Fresh identity does not imply ancestorlessness.

### Preserve

If:

```text
IdPol_a(y) = Preserve(x)
```

then:

```text
Disp_a(x) = Advance
type(y) = type(x)
(x,y) ∈ Rel_a
```

and `y` is the unique output preserving `x`.

On successful completion:

```text
β_in(x) = (r,k)
β_out(y) = (r,k+1)
(r,k) V (r,k+1)
```

Every Advance input has exactly one preserving output.
Borrow and Retire inputs have none.

## 9. Derivation schema

The finite relation:

```text
Rel_a ⊆ In_a × Out_a
```

is the static input-output semantic-incidence schema.

For a successfully completed occurrence `τ`:

```text
D_τ = {
  (β_in(x), τ, β_out(y))
  |
  (x,y) ∈ Rel_a
}
```

The shared occurrence label preserves fanout, merge, and many-to-many coherence.

Control-flow order, same-locus adjacency, and private content similarity do not
create derivation incidences absent from `Rel_a`.

## 10. Authority-use sites and requirement profile

`Use_a` is a finite family of distinct, schema-local semantic authority-use
site identities. There are **two independent exact partitions** of that family.

**Destination partition (ownership).** Let `UseIn_a(x)` and `UseOut_a(y)` be
the authority-use role sets explicitly declared on input and output slots, and
`UseProj_a(pi)` the role set explicitly declared on projection declaration
`pi`. `UseAct_a` is the additional explicitly declared finite Action-wide
use-site family in the ActionSpec tuple. Well-formedness requires:

```text
Use_a = (disjoint_union_{x in In_a} UseIn_a(x))
      disjoint_union (disjoint_union_{y in Out_a} UseOut_a(y))
      disjoint_union (disjoint_union_{pi in Proj_a} UseProj_a(pi))
      disjoint_union UseAct_a.
```

Every use site occurs in exactly one indexed destination family. Each
family may be empty. The **derived target** is the total, functional
schema-local role:

```text
UseTarget_a(v) =
  Input(x)      iff v in UseIn_a(x);
  Output(y)     iff v in UseOut_a(y);
  Projection(pi) iff v in UseProj_a(pi);
  Action       iff v in UseAct_a.
```

These are typed semantic destination roles, not FlowGraph `NodeId`s and not
a promise that the output, projection, or Action has committed. No independent
modifiable `UseTarget` map exists. A site needing two destinations must be
represented by two distinct use-site identities, each declared at its own
destination. The `Action` alternative is never inferred merely because an
attachment was omitted.

`UseTarget_a(v)` names where a use is directed. It is unrelated to the
token-local operational restriction "exact declared target" of
[Linear Requirement Profile](linear-requirement-profile.md) §1, which constrains which capability token may
discharge a slot.

**Requirement-slot partition (authorization).** `Req_a` is a [Linear Requirement Profile](linear-requirement-profile.md). Its requirement-slot role assignment must satisfy:

```text
{Roles_q | q in Req_a} is a partition of Use_a.
```

Every use site is assigned to exactly one requirement slot. Slot role families
are nonempty by [Linear Requirement Profile](linear-requirement-profile.md), so the partition condition already
forces coverage. If one conceptual operation needs two independent authority
lines, the schema declares two distinct authority-use role identifiers and assigns
them to distinct slots.

The requirement-slot partition does not determine `UseTarget_a(v)` and
does not merge sites with the same destination. Conversely, the destination
partition does not allocate tokens or add requirement slots.

One matched token may discharge several related use sites within one slot.
Distinct slots require distinct tokens. Every token-eligibility condition for the
assigned roles appears in the slot's structural demand or operational
restrictions.

The profile may be empty only when `Use_a` is empty and every other admission rule
permits authority-free execution.

## 11. Evidence predicates

`Evid_a` is a finite family of declared predicates over explicit admission-time
evidence artifacts. Each predicate occupies one stable evidence-use slot `u`.

Every predicate declares:

```text
accepted artifact types;
source or locus constraints;
positive or non-positive polarity;
snapshot semantics;
a finite payload predicate.
```

For candidate position `p` at locus `lambda`, an artifact `e` may be selected at
slot `u` only when:

```text
EvidenceSupport_F(e,p,lambda,u)
```

holds in the fixed Complete Admission Frame and the declared predicate succeeds
on `e`.

The support relation permits citation. Source constraints and the payload
predicate decide whether the supported artifact satisfies the slot. Locus
prefixhood, artifact membership, and post-commit local view availability do not
replace either check.

Positive predicates obey [Positive Evidence Stability](positive-evidence-stability.md).

Evidence predicates and support declarations do not reserve capability tokens,
do not substitute for `Req_a`, and do not themselves produce Observation
Artifacts, Base facts, or DeliveryCommitments.

## 12. Primary authority-mutation declarations

`AuthMut_a` is a finite family of planned **local** capability-state transformations beyond ordinary reservation and discharge.

Each member `m in AuthMut_a` denotes one finite Authority-Conservation transformation contract. It is not a free-standing constraint later pooled with other declarations into one occurrence-wide transform.

For each declaration define the schema-local transforming-source family:

```text
TransformSrcSlots(m)
```

as exactly the requirement slots whose selected tokens instantiate that declaration's `Src` family in [Authority Conservation](authority-conservation.md). These are the linear authority lines assigned to justify the declaration's created outputs. A different requirement slot may contribute to the **Action-wide admission conditions** through its own §10 structural demand and operational restrictions, or have an explicitly declared §10 authority-use site whose destination is determined by the existing exact partition, without becoming a transforming source of `m`. This does **not** introduce a declaration-specific side-condition citation, an `AuthMut(m)` use-site destination or a new relation from that slot to `m`. Such participation is not an additional ordinary output-to-source provenance citation. In current ordinary Core, only slots of `TransformSrcSlots(m)` may be ordinary output-provenance sources (PROV-SRC, NT-CITE); no separate `CiteProv(m)` family is declared.

`AuthMut_a` introduces no fifth authority-use destination family. Every use
site in `Roles_q` for `q in TransformSrcSlots(m)` has exactly the destination
its own declaration gives it under §10; membership in `TransformSrcSlots(m)`
neither determines nor implies a destination. A use site that justifies the
transformation and is not declared on an input slot, output slot or projection
declaration must therefore be listed in `UseAct_a`. If it is listed nowhere,
the §10 destination partition fails and the schema is ill-formed; it is not
placed in `UseAct_a` by default, and Layer R does not create it. The
source-slot family and §10's two use-site partitions remain distinct; their
conjunction does not allocate another token or commit another use.

The declaration fixes before admission:

```text
TransformSrcSlots(m);
source disposition for those transforming sources;
a finite nonempty indexed planned output-capability family AuthOut_a(m);
for each output: capability type, scope, and constraints;
fresh output-token allocation policy;
output-to-source provenance relation `Prov_m`;
one governing Authority-Conservation frame;
one schema-position domination pairing
  dom_m : Index(AuthOut_a(m)) -> TransformSrcSlots(m).
```

Let `Index(AuthOut_a(m))` be the fixed schema-position family of the declaration's outputs. `dom_m` is part of the declaration's finite transformation contract, not a witness chosen retrospectively after commitment. Admission instantiates its source side through the occurrence capability match, and every successful output must satisfy Authority Conservation with the selected token at `dom_m(j)` envelope-dominating output position `j`.

In current ordinary Core `dom_m` is a **bijection**. **The separately declared provenance relation is fixed, not inferred after execution:**

```text
J_m := Index(AuthOut_a(m))
T_m := TransformSrcSlots(m)
Prov_m = { (j, dom_m(j)) | j ∈ J_m } ⊆ J_m × T_m.
```

This is PROV-EQ. It deliberately disallows extra within-`Src` ancestry pairs such as `(j1,q2)` where `dom_m(j1) != q2`, even when `q2 ∈ T_m`. It does not restrict the more general Authority-Conservation or boundary-`Derive` provenance language. The pair `(j,dom_m(j))` is one recorded ancestry fact, not an additional authority-use, source disposition, or independent authority justification.

 Injectivity is the Authority-Conservation no-duplication rule. Surjectivity is the declaration-level ownership commitment: every transforming source slot backs exactly one declared output, so an `AuthMut` may not retire or otherwise dispose an extra transforming source that backs no output. Other requirement slots may have §10 authorization use sites and Action-wide eligibility/side-condition restrictions without entering `TransformSrcSlots(m)`; these constraints do not create an `AuthMut`-scoped citation or use destination; they do not thereby become ordinary output-provenance sources. No output may combine dimensions from several individually weaker sources into an implicit capability join.

Therefore:

```text
|AuthOut_a(m)| = |TransformSrcSlots(m)| >= 1.
```

For distinct declarations `m != m'`:

```text
TransformSrcSlots(m) intersect TransformSrcSlots(m') = empty.
```

The occurrence capability match is injective, so disjoint transforming-source slot families induce disjoint selected transforming-source tokens. Repeated reference to one requirement slot is lawful only in a non-transforming support/citation role that does not claim a second successful disposition of that token.

`AuthOut_a(m)` is nonempty. Therefore a spend-only or bare-retirement declaration with no created output authority is **not** an `AuthMut` declaration in current Core. Ordinary admission-cost spending/discharge remains outside `DA`. Source retirement may occur as the successful disposition of a transforming source that backs its unique `dom_m`-paired output capability; that retirement belongs to the transformation envelope and is not a separate primary contribution.

Every created output capability receives a fresh `CapId` in the current root. Ordinary `AuthMut` has no cross-locus relocation mode and no receiving-locus field: an ordinary Action occurrence has one locus. Cross-locus capability relocation is owned by [Boundary Transaction Envelope](boundary-transaction-envelope.md) `CapabilityPlan_b` and, on successful boundary commitment, contributes the separately typed `DA + DC` facts fixed by [Primary Effect Projection](primary-effect-projection.md).

## 13. Projection declarations

`Proj_a` is a finite indexed family of planned classified projection artifacts.

Each member `pi in Proj_a` is one planned primary projection artifact. If an
occurrence commits Success, that declaration produces **exactly one** new
classified projection Observation Artifact conforming to its fixed projection
contract. Thus an ActionSpec with several projection declarations may produce
several artifacts, but one schema-local declaration is not a hidden
runtime-selected family. Payload values may depend on `Sem_a`; whether that
declared artifact exists on Success may not.

Each declaration identifies at least:

```text
source binding or admitted source reference
projection schema and fixed source-to-payload projection function
classification
authority-use roles (the declaration's `UseProj_a(pi)` family of §10)
producer locus
intended local recipient scope
```

A selected visibility profile may permit one projection declaration to contain a
finite family of **local delivery subdeclarations**. Such a subdeclaration is
fixed before admission and may refer only to the artifact, payload, or metadata
view produced by that projection declaration. It names a destination view
schema, one profile-authorized transformation, recipient policy, and required
support role.

The family is indexed by a finite schema-local index set `LocalDel_a(pi)`.
Distinct indices are distinct subdeclarations even when their contents
coincide, and the index set belongs to the fixed `Proj_a` shape (§16). For
`delta in LocalDel_a(pi)`, the fields the subdeclaration fixes are written:

```text
srcview_a(pi,delta)      the artifact, payload or metadata view of pi it delivers
destschema_a(pi,delta)   its destination view schema
transform_a(pi,delta)    its one profile-authorized transformation, declared as a
                         finite sequence of profile-authorized steps
recipient_a(pi,delta)    its recipient policy, an eligibility constraint
supprole_a(pi,delta)     its required support role
```

Under the selected profile `P`, write `⟦transform_a(pi,delta)⟧_P` for the
denotation of the declared step sequence, a map on views. The step sequence is
part of the declaration. It is not chosen after admission, and it is the
witness that a delivery made under the subdeclaration records. A subdeclaration
is valid only when, for every view `v` of `srcview_a(pi,delta)`:

```text
⟦transform_a(pi,delta)⟧_P(v) is a view of schema destschema_a(pi,delta)
⟦transform_a(pi,delta)⟧_P(v) ≼_P v
```

The second condition is the non-amplification law of [Typed Delivery](typed-delivery.md) §5.

**Local means producer-local.** A local delivery subdeclaration delivers at the
producer locus of its projection declaration, which is the Action occurrence
locus (§18). Its recipient policy must admit that locus; otherwise the
subdeclaration is ill-formed. A delivery whose receiving locus differs from the
producer locus is not a local delivery. Such a delivery is declared through a
Gate `Deliver` slot and realized as Gate delivery
([Boundary Transaction Envelope](boundary-transaction-envelope.md) §8).

A local delivery subdeclaration is prospective contract structure. It does not
assert that the projection has been produced, that its source view is available,
that support has been realized, or that a DeliveryCommitment has committed. A
profile that does not supply such a declaration language treats the family as
empty.

This definition treats the artifact and delivery-declaration vocabulary abstractly. The active visibility profile defines exact schemas and the
post-commit delivery semantics.

Automatic structural records, derivation facts, and implementation logs do not
enter `Proj_a` merely because they are recorded.

For a projection declaration `pi`, any notation `ReqObserve(pi)` denotes only
the role-restricted view of this same `Req_a` induced by `pi`'s authority-use
roles, as defined by [Classified Projection Observation](classified-projection-observation.md). It is not a second
independent Linear Requirement Profile. The projection-local occurrence match is
likewise the corresponding restriction of the one occurrence match `mu_tau`.

**Static realizability typing under the selected profile.** The selected visibility profile `P` of this section is exactly the immutable `P_K` of the Complete Admission Frame binding ([Visibility Profile Selection Contract](visibility-profile-selection-contract.md)). The schema-local `LocalDel_a(π)` family and every field of every subdeclaration are fixed before admission. Admission requires the source-owned predicate:

```text
VDeclOK(P_K, a, w_K)  :=  V1 ∧ V2 ∧ V3

V1  projection schema formation
    for every π ∈ Proj_a: the projection schema of π is a schema of
    ObservationSchema_{P_K}, and the declared classification of π is
    Compatible_{P_K} with that schema;

V2  local-delivery subdeclaration typing
    for every π ∈ Proj_a and δ ∈ LocalDel_a(π): srcview_a(π,δ) is formed in
    View_{P_K} and destschema_a(π,δ) is a schema of DeliverySchema_{P_K};
    transform_a(π,δ) is a finite sequence of authorized steps of
    DeliveryTransform_{P_K} whose typed domains compose on every view of
    srcview_a(π,δ) and land in destschema_a(π,δ); recipient_a(π,δ) admits
    the producer locus; supprole_a(π,δ) is the declared support role; and
    the support item's view
      ItemView_{P_K}(LocalDeliverySupport, destschema_a(π,δ),
                     classification of π)
    is defined;

V3  input-view ingress
    for every input slot x ∈ In_a with required resource type T:
    ResView_{P_K}(T) is defined.
```

V2 implies the two validity conditions stated above for every view `v` of `srcview_a(π,δ)`. The first is the composition clause. The second, non-amplification, follows from static law S4 and Lemma SEQ-NA of [Visibility Profile Selection Contract](visibility-profile-selection-contract.md) §2.3. The quantifier over source views therefore reduces to a finite schema composition. V1 covers every projection declaration, with or without local delivery; it fixes the commit-time `P_R` typing of the classified projection artifact (Observation Artifact §1.1; owner choice OC-4, adopted in the scoped Option A decision). The last clause of V2 gives the local-delivery-support item of Action Occurrence Realization §7 its one exact view; the source view family, transform and destination schema remain fields of that item, not its view. V3 makes every mandatory resource-input carriage item typable. With `P_K ∈ FinStat`, each of V1–V3 is a finite table check, and the first failing check in the order V1, V2, V3 is well defined.

This is a **source-owned admission predicate**, not a consequence of merely naming `P_K`. A realizer cannot accept an ActionSpec admitted under `P_K` and type its carriage with an independently selected `Q`. It adds no runtime delivery choice, no execution read, no Gate-owned transfer and no output-slot carriage: planned outputs carry only contract-licensed items (FlowGraph Edge Semantics §3.5.1), so no output-view ingress is required. A distinct profile needs new admission; no admission-preserving profile transport is established here.

## 14. Auxiliary record declarations

`Aux_a` is a finite indexed family of typed **local semantic record
declarations**. An auxiliary record is non-primary: successful publication may
add the declared bounded record to semantic history, but it does not itself
mutate a primary resource, authority, projection, or boundary carrier.

Each declaration `z in Aux_a` fixes before admission:

```text
a stable schema-local AuxSlotId z
a finite record schema RecordSchema_z and record class
a bounded payload schema PayloadSchema_z
one distinguished record field/role AuxPayloadRole_z : PayloadSchema_z
the ordinary producer locus, equal to the Action occurrence locus
any finite static metadata needed to interpret the record
```

`RecordSchema_z` contains `AuxPayloadRole_z` as its distinguished payload field/role, typed exactly by `PayloadSchema_z`. Any remaining
fields of `RecordSchema_z` are fixed static metadata or fixed structural fields.
Thus the successful payload has one declared place in the record; record shape
and payload schema are not independent narrators.

`AuxSlotId` is schema-local, like an input or output slot. It is not a globally
fresh dynamic identifier. For occurrence `tau`, the dynamic auxiliary-record
reference is structurally determined by:

```text
AuxRef(tau,z) := (tau,z).
```

Distinct auxiliary declarations have distinct `AuxSlotId`s, and distinct Action
Occurrences therefore induce distinct `AuxRef`s even when they instantiate the
same ActionSpec.

The family has fixed cardinality and shape. One successful occurrence may
publish exactly one auxiliary record for each declared `z`. A contract needing
a variable logical collection must encode that collection inside one bounded
fixed-schema payload or declare a finite indexed family statically; private
execution may not vary the auxiliary-record family itself.

An auxiliary declaration may not hide:

```text
resource creation, retirement, or derivation
capability creation, relocation, attenuation, or independent authority use
classified projection or automatic observer availability
boundary crossing or carrier delivery
nested Pattern structure
ambient side effect
an independent primary semantic postcondition
```

If an item requires any such postcondition, it belongs in the corresponding
primary declaration, delivery/boundary contract, or an explicit theory extension
rather than `Aux_a`.

Auxiliary publication alone creates no capability, resource occurrence,
Observation Artifact, Base introduction, DeliveryCommitment, or Successful Gate
Crossing.

It does not thereby bypass the selected visibility profile. Whether an auxiliary
record's existence or payload becomes available to an observer is governed by the
ordinary visibility and delivery rules, exactly as for any other committed
semantic material. Non-primary publication is neither automatic disclosure nor
implied invisibility.

## 15. Private execution semantics

`Sem_a` is the finite private semantic contract for one ordinary ActionSpec. For
notational continuity, `Sem_a(iota)` denotes its deterministic partial evaluator,
but the declaration fixes more than the evaluator alone.

It contains or names the finite substructure:

```text
ExecIn_a
  the declared local execution-input family;

Fail_a
  the declared typed execution-failure family;

FailAuthRule_a
  the declared failure authority rule;

Rep_a
  the semantic representation system for its value-bearing input and result
  presentations;

Eval_a
  the deterministic partial evaluator, written Sem_a(iota);

Nat_a
  the representation-naturality witness, or a declaration that Eval_a is
  quotient-native.
```

### 15.1 Declared input family

The complete value-bearing input capsule contains only:

```text
bound private input contents indexed by In_a;
immutable declared parameters;
values supplied through ExecIn_a.
```

Every member of `ExecIn_a` has a stable schema-local role and a declared semantic
type and source class. `Sem_a` may not discover another input by enumerating host
state, following an undeclared opaque handle, inspecting scheduler state, or
consulting a mutable ambient service.

This clause makes explicit the family previously referred to by the phrase
`explicit local execution inputs`; it does not create a new ambient input channel.

### 15.2 Declared failure family

`Fail_a` is the finite family of typed failures that `Sem_a` may return. Every
member has a stable schema-local failure class and bounded payload schema.

For every declared failure class `c in Fail_a`, the **declared failure
authority rule** is one total finite map:

```text
FailAuthRule_a(c) : Req_a -> {Spend, Release}.
```

It is fixed before admission. `Spend` means that, if `DeclaredFailure(c)`
semantically commits, the capability reservation selected for that requirement
slot is consumed exactly once; `Release` means that reservation returns to
`Available` without becoming a successful authority use. If `Req_a` is empty,
the rule is the unique empty map. The rule is indexed by failure class,
not by failure payload: if two failure cases require different failure authority rules, they are distinct declared failure classes.

`FailAuthRule_a` is declarative contract metadata, not hidden execution payload.
Layer K may preserve and instantiate it without evaluating `Sem_a` or inspecting
private contents. It selects no capability token and grants no authority. A
dynamic Action Occurrence instantiates it only after Layer K has fixed the exact
requirement-slot assignment. Non-capability staged claims that do not commit on
a declared failure are released by the downstream direct-failure cleanup; this
rule governs only the selected authority reservations.

Private execution may choose among the declared members as a function of its
semantic input. It may not invent a new failure class at runtime or choose a
different failure authority rule for the same class. Representation change may not
turn Success into failure, failure into Success, or one declared failure class
into another.

### 15.3 Result family

`Sem_a` returns either one successful declared payload family:

```text
Success(
  output contents indexed by Out_a,
  projection payloads indexed by Proj_a,
  auxiliary payloads indexed by Aux_a
)
```

or one member of:

```text
DeclaredFailure(Fail_a).
```

Operational abort is not a third semantic result unless a separate contract
represents it as one declared failure.

### 15.4 Semantic representation naturality

`Rep_a` supplies exact representation equivalences on the complete input capsule
and on the successful/failure result family. `Nat_a` must establish:

```text
iota ~=_Rep_a iota'

  =>

(iota in Dom(Sem_a) iff iota' in Dom(Sem_a))

  and, when defined,

Sem_a(iota) ~=_Result_a Sem_a(iota').
```

The result correspondence preserves:

```text
Success versus DeclaredFailure;
declared failure class;
every declared failure-payload role;
every output/projection/Aux payload role;
all semantic support and incidence attached to those roles.
```

Because `FailAuthRule_a` is fixed by declared failure class, preserving that class
also preserves its failure authority rule; representation transport may
not change `Spend` into `Release` or conversely.

An ActionSpec may satisfy this law by defining its private semantics directly on
the quotient or by supplying a checked representation-naturality certificate as
defined by [Semantic Representation Naturality](semantic-representation-naturality.md).

A raw identifier spelling, serialization layout, map order, pointer value, or
other presentation detail may affect `Sem_a` only when that detail is semantic at
the ActionSpec input boundary and is therefore excluded from `Rep_a`'s applicable
representation quotient.

A contract may not both branch on a presentation detail and ask ETC to erase
that detail as representation-only variation.

This permission does **not** permit post-quotient promotion. If an upstream lawful
ETC representation equivalence or typed correspondence has already erased that
presentation distinction, the ActionSpec may not recover one representative and
treat the erased distinction as semantic input. A detail intended to remain
semantic must be represented as semantic data before the applicable quotient, or
must be supplied independently through a separately declared semantic input
whose meaning does not depend on recovering the erased representation.

This restriction concerns the erased presentation, not the semantic identity or
facts it represented. Identity equality, provenance, origin, ownership incidence
and other preserved semantic data remain available according to their declared
contracts.

### 15.5 Projection and auxiliary coherence

For every projection declaration `pi`, let `SourceView_pi(iota)` be the exact
declared source view presented by successful execution input `iota`, and let
`projection_function_pi` be the fixed projection function declared by `pi`. The
success result must satisfy the coherence law:

```text
Payload_pi(Sem_a(iota))
  = projection_function_pi(SourceView_pi(iota)).
```

Thus `Sem_a` executes the private deterministic semantics and returns the
projection payload, while the projection declaration fixes which source-to-view
transformation that payload must realize. There is no second projection-payload
semantics and no freedom for `Sem_a` to return a different view.

For every auxiliary declaration `z`, the successful auxiliary payload occupies
exactly the distinguished `AuxPayloadRole_z : PayloadSchema_z` inside
`RecordSchema_z`. `Sem_a` is therefore the unique private content-producing
semantics for auxiliary records; `Aux_a` does not introduce a second hidden
payload function.

Layer K admission does not evaluate private contents or execute `Sem_a`.

## 16. Shape invariance

Private execution may determine payload values and success versus a declared
failure.

It may not change:

```text
input or output arity
input dispositions
output identity policies
Rel_a
Use_a and UseAct_a, including the exact destination partition and its derived targets
Req_a
Evid_a
AuthMut_a shape, including every declaration's TransformSrcSlots and AuthOut_a output arity
Proj_a shape, including any delivery subdeclarations
Aux_a shape, record schemas, distinguished payload fields/roles, and payload schemas
ExecIn_a and Fail_a families
FailAuthRule_a failure authority rule
Rep_a semantic representation system
application locus
Pattern structure
```

Those belong to the admitted structural contract.

## 17. No hidden Pattern language

An ActionSpec contains no semantically visible nested:

```text
Sequence
Parallel
Choice
Repeat
Gate
runtime-generated sub-action graph
```

If internal steps need ETC-visible identity, failure, authority, observation, or
causal structure, they belong in Pattern or in a separately proved expansion.

## 18. Locality

An ordinary ActionSpec occurrence has one locus.

At admission, each resolved bound resource input must satisfy:

```text
ResourceLocal_A(rho,lambda_a)
```

for the [Ordinary Resource Locality](ordinary-resource-locality.md) judgment in the local admission view that
governs the candidate.

For an ordinary committed candidate this reduces to the exact current occurrence
owned at `lambda_a`. Inside an accepted Gate probe it may instead be an exact
transaction-local receiving binding whose destination ownership has not yet
committed.

For a prospective binding (§5.1) the governing judgment is the prospective
branch `ResourceLocal_A^plan` of [Ordinary Resource Locality](ordinary-resource-locality.md) §2.3. It
requires the producer locus to equal `lambda_a` and asserts no current
ownership.

The ActionSpec itself does not move the resource across loci. Cross-boundary
movement remains a Gate/Boundary Transaction effect; this section only states
which represented local view may lawfully bind the resource to the ordinary
Action.

## 19. Well-formedness summary

An ActionSpec is well-formed only when:

```text
all families are finite;
slot identifiers are distinct within their sorts;
bindings and policies are typed;
Advance and Preserve are bijectively paired;
Rel_a is typed;
the four destination families partition Use_a exactly and determine one UseTarget_a(v) per site, with no inferred Action-wide default;
the independent nonempty requirement-slot role families partition Use_a exactly;
evidence predicates are declared and bounded;
authority mutations are local, provenance-safe per declaration, have nonempty fixed output-capability families, allocate fresh output tokens, and have pairwise-disjoint transforming-source slot families;
projections and any profile-supplied local delivery subdeclarations are explicit and satisfy VDeclOK(P_K,a,w_K) of §13 under the admission-selected profile, each family indexed by its LocalDel_a(pi), each subdeclaration producer-local with a recipient policy admitting the producer locus and a declared non-amplifying step-sequence transform into its destination schema, and every projection declaration produces exactly one classified projection artifact on Success;
Aux_a is a fixed finite family of non-primary local record declarations and hides no primary effect;
every successful auxiliary payload is indexed by its declared Aux payload role;
every successful projection payload equals its declared projection function applied to its declared source view (§15.5);
Sem_a is deterministic over explicit inputs;
Sem_a is representation-natural under Rep_a by quotient-native construction or Nat_a certificate;
all execution-input and failure roles used by Sem_a belong to ExecIn_a and Fail_a;
Layer K can admit without inspecting private runtime content.
```

## 20. Generator neutrality

An ActionSpec need not carry a manually asserted generator label.

Its completed occurrence is classified by [Primary Effect Projection](primary-effect-projection.md).
One occurrence may have several nonempty primary coordinates.
---

---

**Declared prerequisites**

[Admission Determinism](admission-determinism.md) · [Authority Conservation](authority-conservation.md) · [Declared Admission Evidence Support](declared-admission-evidence-support.md) · [Event-Labelled Resource Derivation](event-labelled-resource-derivation.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Linear Requirement Profile](linear-requirement-profile.md) · [Linear Use Discipline](linear-use-discipline.md) · [Locus](locus.md) · [Ordinary Resource Locality](ordinary-resource-locality.md) · [Pattern Carrier Reference](pattern-carrier-reference.md) · [Positive Evidence Stability](positive-evidence-stability.md) · [Resource Identity](resource-identity.md) · [Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md) · [Semantic Representation Naturality](semantic-representation-naturality.md) · [Unique Ownership](unique-ownership.md) · [Version Succession](version-succession.md) · [Visibility Profile Selection Contract](visibility-profile-selection-contract.md)

**Used as a prerequisite by**

[Action Occurrence](action-occurrence.md) · [Action Semantic Quotient Factorization](action-semantic-quotient-factorization.md) · [Atom](atom.md) · [Atomic Boundary Semantic Contract](atomic-boundary-semantic-contract.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Classified Projection Observation](classified-projection-observation.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Execution-Closed Realized Problem](execution-closed-realized-problem.md) · [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) · [Local Commit Determinacy](local-commit-determinacy.md) · [Local Delivery Declaration Fiber](local-delivery-declaration-fiber.md) · [Pattern Substitution Interface](pattern-substitution-interface.md) · [Pipeline Independence Completeness](pipeline-independence-completeness.md) · [Primary Declaration Lifecycle](primary-declaration-lifecycle.md) · [Primary Effect Projection](primary-effect-projection.md) · [Prospective Atom Admission Determinacy](prospective-atom-admission-determinacy.md) · [Realized Execution Problem](realized-execution-problem.md) · [Routing Reification](routing-reification.md) · [Sortwise Fresh-Name Eligibility](sortwise-fresh-name-eligibility.md) · [Successful Primary Declaration Nonvoidness](successful-primary-declaration-nonvoidness.md) · [Transform Adequacy](transform-adequacy.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
