[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Committed Carriage Support

## 1. Purpose and layer split

[Typed Semantic Carriage](typed-semantic-carriage.md) owns prospective typed carriage in a realized
FlowGraph. This note owns the semantic interface used once some of that planned
support has received semantic commit grounding, together with the later
representation interface by which a visibility profile may present that already
committed support.

The split is strict:

```text
realized support object
  -> semantic commitment
  -> support-presentation-neutral committed support anchor and semantic core, relative to the already-fixed carriage/view typing of F
  -> profile-relative finite support presentation
```

A visibility profile may choose how an already committed support is represented.
It does not create the support anchor, make it committed, or change its semantic
core.

This note does not define an executor, a Visibility Snapshot, local availability,
or cross-pattern disclosure refinement.

**SQ6-T2 certificate scope.** A pipeline-derived committed core has an exact realized-graph origin under `EAIn.RTypingCert`. Presentation invariance remains a claim about the immutable anchor/core and lawful profile-relative presentations; it does not prove `Q≠P_R` can retype a used `CarriageItem_(P_R)`. No general `Q` reuse constructor is introduced.

## 2. Exact support-anchor references

Fix one realized carriage context `F`.

A **committed support-anchor reference** is an exact finite reference to one
realized support object that a later semantic commit role may publish. It is
support-presentation-neutral.

The current core admits two forms:

```text
PathSupportRef_F(
  (e1,gamma1), ... , (en,gamman)
)

CompactSupportRef_F(c,gamma_c)
```

### 2.1 Path reference

A path reference contains one finite ordered nonempty list of exact planned
carriage incidences satisfying:

```text
Carries_F(ej,gammaj)
```

for every step and the prospective carrier-exactness conditions of
[Typed Semantic Carriage](typed-semantic-carriage.md). The list is part of the reference. A later commit
role may not recover a possibly different path merely from a role name, endpoint
pair, or graph-reachability query.

### 2.2 Compact reference

A compact reference names one actual compact realized support factor and the
exact semantic support item carried by that factor.

A compact reference is an actual realized support object. It is not shorthand
for a second ordinary path that need not exist in the same FlowGraph.

## 3. Committed support anchor and incidence

For one exact support-anchor reference `r` in `F`, a **committed support
grounding** is an abstract finite typed witness:

```text
g : CommitGround_F(r)
```

certifying that the semantic support-publication role associated with that exact
reference committed under the committing semantics that supplies the handoff.
This note does not construct `g`, define an executor, or infer commitment from
realization alone. A concrete committing theory that claims to supply committed
carriage support must construct this witness from its own normative commit
record.

A **committed support anchor** is the typed pair:

```text
a = (r,g) : CommittedSupportAnchor(F).
```

Its exact realized carriage-incidence family is determined by the referenced
realized support object, not by the encoding of the commit witness:

```text
Inc_F(a) = Inc_F(r).
```

For a path anchor this is the ordered incidence list named by its reference. For
a compact anchor it is the exact realized compact-factor incidence carried by
that support object.

A **committed carriage incidence** is any `(e,gamma)` belonging to `Inc_F(a)` for
one committed support anchor `a`.

## 4. Support-presentation-neutral semantic core

Every committed support anchor has exactly one **carriage-support semantic core**:

```text
CarrySuppCore(F,a).
```

The core contains the complete semantic support meaning that presentation changes
are forbidden to erase. It includes, as typed fields where applicable:

```text
the carried semantic subject/view role;
source and receiving locus incidence;
semantic origin and commit role;
transformation role/meaning;
support kind;
one exact protected support-kind payload;
protected pre-existing semantic identities.
```

The **protected support-kind payload** is the typed payload supplied by the
anchor's own support kind. A support kind may therefore protect additional
fields without this generic interface naming those downstream fields itself.
Those fields remain part of `CarrySuppCore(F,a)` and must be preserved by every
lawful representation transport.

The core is determined by `(F,a)`. The realized context `F` already fixes the
lawful carriage/view typing used by the anchor. Layer E introduces no further
support-presentation or visibility-profile choice, and the core does not depend
on which finite witness later presents it.

A **committed carriage support** is:

```text
CommittedCarrySupport(F,a)
  :=
(a, CarrySuppCore(F,a)).
```

### 4.1 Gate compact support-core fields

For a Gate `Deliver` declaration `d=DeliveryDeclarationId(b,s)` the
K-level structural support role `sup(b,d)` is realized as the exact compact
support factor permitted by Boundary Transaction Realization §7. A compact
`CarrySuppCore` for that role must retain one exact carried source identity,
its admitted selected source view `v_s` where required by its subject kind,
and the declared finite transformation meaning `(steps_s,v_s,w_s)`.
The item-view typing `ItemView_P(GateDeliverySupport,destschema_s,class(s))`
remains a distinct descriptor and must not be substituted for the delivered
source or receiving view. The corresponding committed support anchor requires
actual Layer R/Lawful CarriageSupportPresentation and `ExpandCarry` evidence
where the profile demands it; the plan field alone does not make a support
presentation exist or make a DeliveryCommitment effective.

**O3-A F-determined meaning.** The committed Gate compact support core reads the exact source identity and `(steps_s,v_s,w_s)` from the F-resident reference fields of the anchored realized support item ([Boundary Transaction Realization](boundary-transaction-realization.md) §7). It never dereferences that source identity or reads an admission ledger, realization certificate, committed `DeliveryCommitment`, E template or later visibility interpretation to construct its meaning. The committing witness grounds the anchor but does not permit the delivery to self-certify its own type.

## 5. Support-presentation-neutral committed carriage handoff

A finite **committed carriage handoff** is:

```text
H = (F, A_H)
```

where `A_H` is a finite family of committed support anchors.

The support cores and committed carriage incidences are derived, not separately
supplied:

```text
Core_H(a) = CarrySuppCore(F,a)

X_H = union { Inc_F(a) | a in A_H }.
```

Write:

```text
CommittedCarry_H(e,gamma)
```

iff `(e,gamma) in X_H`.

A lawful handoff satisfies:

```text
H-PLAN
  CommittedCarry_H(e,gamma) => Carries_F(e,gamma);

H-COMMIT
  every anchor carries one finite typed `CommitGround_F(r)` witness;

H-GROUP
  atomic commit-group support contributions are represented all-or-none;

H-NOINVENT
  H contains no anchor absent from the realized plan and its declared semantic
  commit contract.
```

`H` is an interface value, not a second semantic executor state.

## 6. Profile-relative support presentations

Now fix one support-presentation profile parameter `P` satisfying the laws below.
A lawful visibility interpretation later supplies such a concrete profile
instance; no dependency on visibility theory is needed to state the interface.

**SQ6-A+ interpretation boundary.** The symbol `P` in the
following support-presentation language is a *presentation parameter*. It
may coincide with the `P_R` that typed prospective `Carries_F`, but
`CarrySuppPres_P(F,a)` does **not** itself establish that an arbitrary
`Q ≠ P_R` may assign new carriage-item meanings to `Inc_F(a)`. Any
claimed distinct-`Q` use of the same anchor must preserve its exact
`CarrySuppCore(F,a)` including views, subject, roles, loci, transformation
meaning, protected support-kind payload and Gate restrictions, and provide
the required Q-typed presentation/expansion witnesses. This is a necessary
boundary, not an all-Q existence or translation theorem. The identity case
`Q=P_R` still requires a lawful presentation when an actual consumer needs
one.

A **committed carriage-support presentation** is finite typed evidence presenting
the already-fixed semantic core of one committed support anchor:

```text
s : CarrySuppPres_P(F,a).
```

By type, every lawful `s` presents exactly:

```text
CarrySuppCore(F,a).
```

A presentation may store the actual path/factor directly, reconstruct finite
evidence from its realized contract, or use another profile-authorized witness
form. Presentation choice does not create new committed graph structure and does
not choose a different semantic core.

## 7. Carrier-exact support descriptions

A **carrier-exact support description** is a finite typed path-shaped semantic
description sufficient to present the same support-presentation-neutral support core that a
carrier-exact committed path would expose.

Write:

```text
pi_hat : CarryExactDesc_P(F,a).
```

Every description carries:

```text
one finite ordered path-shaped carriage account;
and the complete CarrySuppCore(F,a).
```

When the actual anchor is a path, its incidence list supplies a canonical
description. For a compact anchor, a description may be supplied by a
support-level expansion witness even when no corresponding ordinary path is
materialized in the same FlowGraph.

A carrier-exact support description is evidence. It is not itself an edge,
carriage incidence, DeliveryCommitment, or availability fact.

For one carriage-support representation frame `R` from section 9, define
**carrier-exact support-description equivalence**:

```text
pi_hat ~=carry-desc[P,R] rho_hat
```

as a typed path-description correspondence that follows `R` and preserves the
complete support core. In particular, any protected support-kind payload field
must survive the correspondence even when that field is not encoded as an
ordinary path vertex or edge.

Identity, typed inverse, and typed composition of description correspondences
follow the corresponding arrows of `R`. In the identity frame of one `(F,a)`,
`~=carry-desc[P,id_(F,a)]` is therefore an equivalence relation on lawful
carrier-exact support descriptions of that anchor.

## 8. Expansion witness and coherence

A **carriage-support expansion witness**:

```text
ExpandCarry_P(s,pi_hat)
```

states that:

```text
s      : CarrySuppPres_P(F,a)
pi_hat : CarryExactDesc_P(F,a)
```

present the same `CarrySuppCore(F,a)`.

The witness is a support-level semantic comparison. It does not assert that
`pi_hat` is a second materialized path in `F`.

**Expansion Coherence** is mandatory. For one presentation `s`, if:

```text
ExpandCarry_P(s,pi_hat)
ExpandCarry_P(s,rho_hat)
```

then under the identity representation frame of `(F,a)`:

```text
pi_hat ~=carry-desc[P,id_(F,a)] rho_hat.
```

More generally, lawful representation transport of an expansion witness must
produce an expansion witness of the transported presentation and transported
support description.

## 9. Carriage-support representation frame

A **carriage-support representation frame** `R` is a finite typed family of
already-lawful representation correspondences among committed support contexts.
Each arrow:

```text
r : (F,a) -> (F',a')
```

is supplied by the surrounding realization/execution representation theory and
preserves:

```text
support-anchor kind and incidence up to the permitted realized correspondence;
CarrySuppCore(F,a) as the same semantic support core;
protected support-kind payload;
all protected pre-existing semantic identities.
```

The frame is closed under:

```text
identity arrows;
typed inverse arrows;
typed composition of composable arrows.
```

This note does not manufacture a cross-context anchor correspondence from
presentation similarity. It consumes one that the surrounding semantic
representation theory has already licensed.

## 10. Semantic Representation Naturality instance

For one support-presentation parameter `P` and one carriage-support
representation frame `R`, define:

```text
I_Carry(P,R).
```

Its four fields from [Semantic Representation Naturality](semantic-representation-naturality.md) are:

```text
Val_I
  = typed triples (F,a,s)
    with (F,a) in R
    and s : CarrySuppPres_P(F,a);

Supp_I(F,a,s)
  = CarrySuppCore(F,a);

Transport_I((F,a,s),(F',a',t); r)
  = one carriage-support representation transport following
    r : (F,a) -> (F',a') and preserving:
      the complete support core;
      presentation typing;
      any carrier-exact descriptions;
      any expansion witnesses;

~=_I
  = the typed relation witnessed by Transport_I.
```

The transport family has explicit algebra:

```text
CS-TR-ID
  every value has an identity transport over id_(F,a);

CS-TR-INV
  every transport over r has a typed inverse transport over r^-1;

CS-TR-COMP
  transports over composable r12 and r23 compose to one transport over
  r23 o r12.
```

Therefore `~=_I` is a typed equivalence relation on the value family of the
fixed frame `R`.

Write the witnessing relation with its load-bearing indices visible:

```text
s ~=carry[P,R] t.
```

When the surrounding context is literally one fixed `(F,a)`, `R=id` and the
notation may be shortened locally only after that fact has been stated.

## 11. Expansion/equivalence bridge

Suppose:

```text
s      : CarrySuppPres_P(F,a)
t      : CarrySuppPres_P(F',a')
r      : (F,a) -> (F',a') in R

ExpandCarry_P(s,pi_hat)
ExpandCarry_P(t,rho_hat)
pi_hat ~=carry-desc[P,R] rho_hat.
```

Then the corresponding presentation transport is admissible:

```text
s ~=carry[P,R] t.
```

Conversely, a representation transport may not identify two presentations whose
support descriptions or protected support-kind payloads fail to correspond under
`R`.

Because `Supp_I` is `CarrySuppCore(F,a)` rather than a function of the witness
presentation, two lawful presentations of one anchor cannot assign different
semantic support meanings to that anchor.

## 12. Current consumer obligations

For the current theory, representation compatibility is required at the
following bounded consumers:

```text
Abstract Visibility Interpretation profile conformance;
Typed Delivery support-witness validation;
Visibility Snapshot construction;
Visibility Snapshot Equivalence;
Visibility Snapshot Support-Presentation Invariance;
Visibility Snapshot Invariance;
Local View Availability representation independence;
Per-Locus Observable Slice Equivalence witness qualification.
```

Each consumer must either preserve the selected presentation literally or use a
transport in the applicable `I_Carry(P,R)` frame.

Future consumers are not silently covered by this list. A future semantic
operation that inspects a carriage-support presentation must establish its own
[Semantic Representation Naturality](semantic-representation-naturality.md) compatibility before quotienting witness
variation.

## 13. Scope and non-identifications

This interface is deliberately side-local and representation-level.

It does not supply:

```text
cross-pattern disclosure-support refinement;
a cross-profile semantic comparison merely because two profiles use similar
  witness syntax;
permission to create an unrepresented FlowGraph path;
permission to erase protected support-kind payload;
permission to replace an actual committed support anchor by a merely similar
  anchor without a surrounding representation correspondence.
```

In particular:

```text
committed support anchor != support presentation;
committed support core   != visibility-profile encoding;
semantic expansion       != graph materialization;
representation equivalence != disclosure refinement.
```

---

**Declared prerequisites**

[Semantic Representation Naturality](semantic-representation-naturality.md) · [Typed Semantic Carriage](typed-semantic-carriage.md)

**Used as a prerequisite by**

[Abstract Visibility Interpretation](abstract-visibility-interpretation.md) · [Causal Execution Trace Equivalence](causal-execution-trace-equivalence.md) · [Commit Contract Event Schema](commit-contract-event-schema.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Dynamic Visibility by Typed Reachability](dynamic-visibility-by-typed-reachability.md) · [Layer E Carriage-Support Handoff](layer-e-carriage-support-handoff.md) · [Local View Availability](local-view-availability.md) · [Per-Locus Observable Slice Equivalence](per-locus-observable-slice-equivalence.md) · [Semantic Execution Trace](semantic-execution-trace.md) · [Typed Delivery](typed-delivery.md) · [Visibility Snapshot](visibility-snapshot.md) · [Visibility Snapshot Equivalence](visibility-snapshot-equivalence.md) · [Visibility Snapshot Invariance](visibility-snapshot-invariance.md) · [Visibility Snapshot Support-Presentation Invariance](visibility-snapshot-support-presentation-invariance.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
