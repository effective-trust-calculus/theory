[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Root Commitments Do Not Entail Ontology Closure

## 1. Statement

A **root model** is a many-sorted structure `M` that interprets the declared
current ETC root-law vocabulary (the eight root laws with their typed
readouts), excluding any declaration of primary-effect closure. Here we
consider a represented operation language, not every possible current-Core
ActionSpec. Write `S` for the complete old committed state domain of that
language. It contains the old state coordinates, including capability use
status and all represented history, rather than just a tuple of primary
effects. The model also includes the local proposal, staging, rejection and
noncommit judgments used to define lawful transitions.

A **lawful cost transition** of `M` is a partial old transition
`d : S ⇀ S` with nonempty domain. It is the successful completion of one
admitted old component that matches one requirement profile, reserves and
discharges its footprint, and has empty old primary projection
(`LS = LE = LC = DA = PO = DC = ∅`).

**RC-I (independence).** There exist a root model `M` with nonempty state
domain and a lawful cost transition `d` of `M` such that the extension `M_Q^d`
of §§2–4:

```text
projects onto the old committed transition system by a surjective
  projection commuting with the lifted old transitions and the old
  component of Flip_Q;
preserves the eight root laws on the selected extended operation language;
adds one finite primary state carrier Q;
adds one capability-grounded deterministic operation Flip_Q whose old
  component is d and whose primary contribution is one QFlip;
and no finite trace of lifted old operations reproduces any Flip_Q step.
```

Therefore the current roots do not entail that no additional primary carrier or
generator coordinate can exist.

**RC-C (conditional general form).** The same construction works for a root
model and lawful cost transition when its root readouts and applicable
proposal/commit laws admit the coordinatewise interpretation of §§2–5:
all old typed data and old-coordinate constraints are retained, old reads
and old predicates in the extended operation language factor through the
old projection, and the independent `Q` declaration does not introduce a new old-state
read or authority, evidence, Gate or disclosure precondition. In particular
old complete-input comparison is extended by the explicit `Q` declaration
and its typed value where relevant, not by an unmodeled ambient fact. The
claim does not quantify over arbitrary expansions of the old first-order
language or arbitrary full-state-sensitive additional laws.

## 2. Construction

Let:

```text
Q = {0,1}
S_Q = S × Q
pi_old(s,q) = s.
```

For every existing operation `f`, define:

```text
f_Q(s,q) = (f(s),q)
```

with the same definedness as `f`. Thus every existing operation preserves `Q`,
and `pi_old ∘ f_Q = f ∘ pi_old`.

Keep the old typed sorts, functions and relations on the old data unchanged;
use the product as a distinct extended full-state sort. Interpret each
old-coordinate read on that sort by composition with `pi_old`, each old
admission/effect relation on projected data by its old interpretation, and
each lifted transition by the displayed product rule. Full extended-state
equality includes `Q`; it is not identified with equality of projections.
In particular this is a **projection-conservative product extension** (of
the represented transition system and root readouts), not a claim that a
surjective transition homomorphism reflects all old first-order formulas or
establishes a general logical conservative extension after replacing the
old state sort.

## 3. New authority requirement

`Flip_Q` uses exactly the requirement profile of the component whose completion
is `d`. The new proposal has a declared `Q`-update contract and otherwise retains
all the old component's modeled admission data, non-authority preconditions,
matching judgment, canonical orders, exact claims and fresh-name supply. The
admission judgment is the old component's judgment under the projection,
with the added typed `Q` declaration valid by construction. In particular
an injective match alone does not suffice for admission. The matched
footprint is reserved and discharged under [Linear Use Discipline](linear-use-discipline.md), exactly
as for `d`. At a rejected, aborted or noncommitting old proposal, retain `Q`
unchanged and use the old rejection/cleanup judgment. No ambient authority
is introduced. Only the successful terminal transition below flips `Q`.

## 4. New operation

Define, on `dom(d) × Q`:

```text
Flip_Q(s,q) = (d(s), 1-q)
```

with primary contribution:

```text
QFlip(q,1-q).
```

Its old component is `d`, so `pi_old ∘ Flip_Q = d ∘ pi_old`. Admission-cost
reservation and discharge are not primary contributions
([Closed ETC Primary Effect Signature](closed-etc-primary-effect-signature.md) §6, [Primary Effect Projection](primary-effect-projection.md) §8),
so the old primary projection of `Flip_Q` is empty. `Q` is a new primary state
carrier declared as an extension ([Closed ETC Primary Effect Signature](closed-etc-primary-effect-signature.md) §11).

## 5. Preservation of old commitments

For lifted old operations, every relevant old root-law readout is the
unchanged old readout on projected inputs, claims and results. For the new
operation the exact old proposal, staging, terminal and cleanup behavior is
that of the cost component, with the `Q` effect confined to the declared
successful terminal update. Check the eight root laws directly on these
operations, not by a general homomorphism-preservation assertion:

```text
resource identity, lifecycle and ownership:      untouched by Flip_Q;
capability token use:                            d's reserve/discharge, no revival;
authority conservation:                          no authority created or strengthened;
local aggregate admission:                       d's matching judgment;
admission determinism:                           d's canonical match, deterministic;
evidence stability:                              no evidence predicate;
Gate obligation opacity, witness boundary:       no new Gate or witness surface;
Gate and observation semantics on old objects:   unchanged.
```

For Admission Determinism, the complete new proposal includes the declared
new operation and its typed `Q` input; the fixed old matching and deterministic
new update give a determinate result up to the same old typed fresh-name
correspondence, extended identically on `Q`. Unique Ownership and Authority
Conservation apply to the unchanged ownable sorts and exact old effects;
`Q` is not declared an ownable resource or authority token. For
[Gate Obligation Opacity](gate-obligation-opacity.md) and [Witness Boundary Minimality](witness-boundary-minimality.md), neither the
new proposal nor its effect exposes a Gate body or witness surface. Positive
Evidence Stability keeps the old support relation and predicates (or has
no active predicate in the selected instance). The new carrier is explicitly
primary by its separately declared semantic mutation contract. No old
closure axiom is used to infer that it is an existing primary effect.

## 6. Irreducibility relative to lifted old traces

Every finite trace of lifted old operations preserves `q`, by induction on
length, because each lifted old operation acts as the identity on `Q`.

`Flip_Q` changes `q` while its old component is the old transition `d`.
Therefore no finite trace of lifted old operations from `(s,q)` reaches
`Flip_Q(s,q)`. The statement concerns traces of lifted old operations. It
makes no claim about other new operations whose old-coordinate labels are
empty.

## 7. A formed root model (proof of RC-I)

Fix one locus `L`, one resource identity `r` of type `Bit` provisioned at a
declared revision with owner `L`, and one Available token at `L` from
declared initial provisioning with one common authority label. Fix a policy
whose comparison vocabulary is the corresponding threshold demand and the
complete point profile of [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md)
§2a over `{Bit, B_•}` with empty visibility declarations.

Let `a_cost` be the ordinary schema with:

```text
Use = UseAct = {u},  Req = [q],  Roles_q = {u};
In = Out = Evid = AuthMut = Proj = Aux = ExecIn = Fail = empty;
Rel = empty, IdPol = the empty map, FailAuthRule = the empty map;
Sem = Success((),(),()).
```

Let `a_neg` be the ordinary schema with one Advance input `x : Bit`, its
Preserve output, `Rel = {(x,y)}`, negation, and the same one-slot profile.
Choose the exact slot demand and empty restrictions as in the selected
one-slot routing construction, and a finite typed fresh supply for each
selected episode. For `a_cost` the CCGSR ordinary construction with the added
Action-wide use and match has no resource, mutation, projection, or other
primary publication role; adapt the complete ordinary assembly construction from RR-F (without
invoking its nonempty-incidence theorem), with empty private capsule, fixed failure contract and one
Independent group. Its sole success spends its exact reserved token and
publishes no old primary contribution. `a_neg` is the Advance/Preserve
instance of [Routing Reification](routing-reification.md) RR-F with a valid Bit content and the
same one-slot profile. These are actual selected ordinary formation routes,
not inferences from the empty or singleton primary projection alone.

Let `S` be the full committed endpoints of the selected finite runs from the
initial state, retaining actual revision, occurrence and history identities.
The old operation language selects the two alternative one-Atom proposals
at the initial frame. Each successful branch spends the sole token and
terminates. Thus no next-frame formation or carry theorem is needed. The
model contains the actual initial state, both selected successful endpoints
and the represented staging/noncommit transitions; no token is revived or
reprovisioned. The model retains the corresponding exact admission/reservation, success and
rejection/noncommit paths, not merely an Available-to-Spent shortcut. Take
`T_cost` and `T_neg` to be the resulting partial committed transitions on
this selected language, defined at those actual endpoints where their complete
frames and successful proposals are formed. Rejections and noncommit cleanup
are old judgments, not successful transitions. Gates are absent, and no
evidence predicate or visibility source is declared. The represented local
admission, identity, conservation and use laws are satisfied by these formed
ordinary instances; the Gate and evidence surface laws add no nonvacuous
constraint on this language.

Take `d = T_cost`. Its domain contains the initial state. On Success it
spends exactly one token ([Linear Use Discipline](linear-use-discipline.md)), and its primary support
is empty, by the support calculation of that note's §4 for the empty
coordinate set together with [Primary Effect Projection](primary-effect-projection.md) §8. Hence `d` is a
lawful cost transition, and §§2–6 give RC-I.

## 8. Remark: the authority-free variant

[Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) §4 permits the empty requirement
profile for a component whose declared semantics requires no capability
authority. The variant `Flip⁰_Q(s,q) = (s,1-q)` with an empty profile is an
additional construction for models admitting the same coordinatewise
extension and a lawful empty-use component with no other restricting
preconditions. The authority-free proposal is then total on the selected
admissible state domain. It does not establish the universal capability-grounded
claim or a universal extension theorem for arbitrary model languages.

## 9. Conclusion

`M_Q^d` is a projection-conservative product extension, in the precise
transition/readout sense of §2, of the formed root model with a
seventh irreducible primary contribution family.

Hence:

```text
root commitments alone
  do not entail
ontology closure or six-coordinate exhaustion.
```

□

## 10. Scope

This proposition does not show that ETC Core should add `Q`, that the six current
coordinates are badly chosen, or that they are redundant. `Flip_Q` is not a
current-Core ActionSpec effect: extending the primary signature is the point
of the construction.

It shows only that the closure of the current semantic ontology must be declared
or separately derived.

---

**Declared prerequisites**

[Admission Determinism](admission-determinism.md) · [Authority Conservation](authority-conservation.md) · [Capability Token](capability-token.md) · [Closed ETC Primary Effect Signature](closed-etc-primary-effect-signature.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Gate Obligation Opacity](gate-obligation-opacity.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Linear Use Discipline](linear-use-discipline.md) · [Positive Evidence Stability](positive-evidence-stability.md) · [Primary Effect Projection](primary-effect-projection.md) · [Resource Identity](resource-identity.md) · [Routing Reification](routing-reification.md) · [Unique Ownership](unique-ownership.md) · [Witness Boundary Minimality](witness-boundary-minimality.md)

**Used as a prerequisite by**

[Closed-Signature Generator Role Exhaustion](closed-signature-generator-role-exhaustion.md) · [Generator Theory Boundary](generator-theory-boundary.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
