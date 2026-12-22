[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Routing Reification

## Statement

Fix finite typed input and output slot families `I` and `O`, a disposition map
`disp : I -> {Borrow, Advance, Retire}`, and a finite typed incidence relation
`R ⊆ I × O`. The tuple `(I, O, disp, R)` is a **routing interface** when:

```text
R is nonempty;
every output is supported:        for every y in O there is x with (x,y) in R;
every Retire input contributes:   for every x with disp(x) = Retire there is y
                                  with (x,y) in R;
Advance pairing:                  every Advance input x has one designated
                                  output pres(x) of the same type, pres is
                                  injective, and (x, pres(x)) in R; no other
                                  output preserves an input.
```

Fixed finite fanout, merge, data projection, concatenation, regrouping and
pass-through interfaces between represented computation stages are routing
interfaces in this sense when their incidence satisfies these conditions.

A **routing contract** for the interface is a formed finite declaration of a
total deterministic map on the formed content representations of the input types. The value of each output
depends only on the contents of that output's `R`-predecessors. The map is
declared quotient-native over its representations.

**RR-S (schema).** Every routing interface with a routing contract has a
finite well-formed ActionSpec schema `a_R` with:

```text
In = I,  Out = O,  Disp = disp,  Rel = R;
IdPol(pres(x)) = Preserve(x) for every Advance input x, Fresh otherwise;
Evid = AuthMut = Proj = Aux = ExecIn = Fail = empty, FailAuthRule the empty map;
Sem = Success(routing contract, (), ());
and either
  one-slot:        Use = UseAct = {u},  Req = [q],  Roles_q = {u};
  authority-free:  Use = empty,  Req = empty.
```

On successful completion of a lawfully admitted and realized occurrence, its
outputs are uniquely owned and its resource ancestry is recorded by one
finite event-labelled derivation family. The schema by itself publishes neither.

**RR-F (selected formation).** Suppose every content type of the interface has
a formed finite identity-free representation and the input family has a
valid provisionable content tuple (in particular no required input carrier is
uninhabited). The declared routing contract returns a valid output tuple for
each such input. Then there exist a locus `λ`
and a Complete Admission Frame such that `Atom(a_R)` at `λ`:

- fully admits;
- realizes;
- yields a pipeline-derived execution-closed problem with one Independent
  group;
- has a terminating run of that group with semantic outcome Success.

The one-slot schema forms with one Available eligible token from declared
initial provisioning and the selected compatible frame below. For the
authority-free construction choose a policy snapshot permitting authority-free
execution where `Use` is empty; an empty profile alone is not a full admission
judgment. RR-F is
existential over frames and does not claim that every frame admits `a_R`.

**RR-C (classification).** Let `τ` be a successfully completed well-formed
ordinary occurrence, with distinct output roles and injective input bindings,
whose `DA`, `PO` and `DC` coordinates are empty. Then `τ` is pure `LC` exactly
when its incidence is nonempty, every output column is nonempty and every
Retire row is nonempty. Every successful occurrence of `a_R` satisfies these
conditions. Hence [Transform Adequacy](transform-adequacy.md) gives it a canonical Transform
instance.

## Construction

For a routing interface choose each input disposition according to its actual
lifecycle:

```text
Borrow:
  the current occurrence remains live

Retire:
  it ends after contributing to at least one output

Advance:
  it has exactly one preserving successor and may contribute elsewhere
```

Every branch-local output is a distinct output occurrence. It may have a fresh
ResourceId while remaining `LinCont` because it has a `D_res` predecessor.

The schema `a_R` of RR-S is finite static data. Choose a schema name, empty input structural constraints, empty input-,
output- and projection-attached use families, and, in the one-slot case, a
well-formed slot identifier, typed demand and empty restrictions under the
selected authority vocabulary. Fix no additional immutable parameters; the
representation system and quotient-native evaluator are those of the routing
contract. Every authority-use role lies
in exactly one destination family and exactly one requirement slot
([ActionSpec Semantic Contract](actionspec-semantic-contract.md) §10). Every Advance input has exactly one
preserving output and Borrow and Retire inputs have none (§8). `Rel` is typed
and bipartite (§9). `Sem` is deterministic over explicit inputs and
quotient-native (§§15.1–15.4). With `Proj` empty, §15.5 is vacuous. Hence
`a_R` is well formed by §19. It creates no authority.

## Proof

> **Proof**
> **RR-S.** As in the construction. The lawful Success realization of distinct output slots allocates distinct
> occurrences, so ownership is not duplicated ([Unique Ownership](unique-ownership.md)).
>
> **RR-F.** Follow the ordinary construction of
> [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) §§2a and 3, with the
> schema `a_R` in place of a gadget union.
>
> - **Frame.** Choose one locus `λ` and a frame whose committed projection
>   contains one distinct current occurrence of the declared type owned at `λ`
>   for each input, from declared provisioning with its content
>   ([Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md) §§1.1, 5). The frame also has an
>   empty incoming ledger and a typed fresh-name supply covering the occurrence
>   and every Fresh output.
> - **Profile.** Bind the complete point profile `P_•^wit(N_R)`, where `N_R`
>   is the set of resource-type keys of `I ∪ O` together with `B_•`, and
>   `D_vis` is empty. The §2a lawfulness argument consults resource types only
>   through membership in `dom(ResView)`, so it applies to `N_R`.
> - **Authority.** For one-slot, provision one Available token at `λ`
>   eligible for `q` under the fixed comparison vocabulary. For
>   authority-free, fix a policy permitting authority-free execution where
>   `Use` is empty ([Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) §4,
>   [Linear Requirement Profile](linear-requirement-profile.md) §3).
>
> [Canonical Lifting Fold](canonical-lifting-fold.md) §3 then admits:
>
> - every reference resolves to its provisioned occurrence;
> - locality holds on the committed branch;
> - no bound occurrence is already claimed;
> - the requirement has its injective match, or is empty;
> - `Evid` is empty;
> - Fresh outputs, `Rel` and Advance/Preserve pairing validate;
> - `VDeclOK` holds, with V1 and V2 vacuous and V3 because `ResView` is
>   total on `N_R`.
>
> The residual is `Empty`.
>
> [Reference Realization Existence](reference-realization-existence.md) §1 realizes this admitted Gate-free
> result in `RFrame_ref`. Form the remaining assembly input, rather than infer assembly from realization:
>
> - choose `Σ_0` with the same admission-visible committed state as the selected
>   frame and with the provisioned occurrence contents in its admission-erased
>   `Σ_C` coordinate; `Agree_adm` is the coordinatewise agreement, with no plan
>   treated as committed;
> - retain the exact `AFrame,K,KLedger,F,RF,RTypingCert` of the preceding fold
>   and reference realization; use the single capsule containing exactly
>   `Σ_C(β_in(x))` for each input, with no further input values;
> - use empty `AtomicClosure` and the canonical failure contract of
>   [Failure Propagation Contract](failure-propagation-contract.md) (on the one-group quotient there are no
>   strict descendants to block);
> - attach the exact ordinary event schema and staged-claim footprint/finalizations
>   by [Realized Execution Problem](realized-execution-problem.md) §§2.4–2.5. Every E-finalizable claim belongs
>   to the sole group; fresh output publication uses its retained typed claim.
>
> These fields satisfy that owner's §§2.1–2.5 and §4: the reference graph is
> well formed, all inputs are committed, no cross-group dependencies exist, the
> ordinary total value map respects the fixed representation contract, and its
> fixed success envelope has the declared lineage, identity and authority
> accounting. There is no Atomic or prospective binding. This constructs a valid
> `EAIn`, and hence a pipeline-derived problem. It is execution closed by
> [Execution-Closed Realized Problem](execution-closed-realized-problem.md) §§1–2 and prepared by
> [Pipeline Execution Preparedness](pipeline-execution-preparedness.md). The canonical start of
> [Semantic Executor State](semantic-executor-state.md) §1.1 has the sole Independent group Pending with
> its exact outstanding staged claims; it has no predecessor and is Ready.
> `Sem` is total, so
> [Semantic Commit Step](semantic-commit-step.md) §2 gives a terminating Success transition.
> [Local Commit Determinacy](local-commit-determinacy.md) fixes its outcome. On Success, Semantic Commit Step §2.1 registers
> each Fresh output as `(r_y, 0)`, each Preserve output as the next revision,
> owner `λ` and content `out_y`. The reservation, if any, is Spent
> ([Linear Use Discipline](linear-use-discipline.md)).
>
> **RR-C.** [Lineage Contribution Exhaustion](lineage-contribution-exhaustion.md) §§2–5 identify `LS` with the
> outputs whose predecessor family is empty, `LE` with the Retire inputs whose
> successor family is empty, and `LC` with the labelled incidence. A Borrow
> input without a successor contributes nothing. An Advance input carries its
> preserving edge. Reservation and discharge are not `DA`
> ([Primary Effect Projection](primary-effect-projection.md) §8). With `DA`, `PO` and `DC` empty, the
> support is exactly `{LC}` iff the three incidence tests hold. `a_R` has no
> `AuthMut`, `Proj` or crossing. Its `D_τ` equals the image of `R`, which
> satisfies the tests because the interface is a routing interface. □

## Selected instance

One input `x : Bit` with `Borrow`. Two Fresh outputs `y₁, y₂ : Bit`, with
`Rel = {(x,y₁), (x,y₂)}` and the copy contract `v ↦ (v,v)`. One-slot
authority.

On Success from a committed `(r,k)` with content `v`:

- `(r,k)` stays live with content `v`;
- `(r₁,0)` and `(r₂,0)` are new, distinct, owned at `λ`, and both have
  content `v`;
- `D_τ = {((r,k),τ,(r₁,0)), ((r,k),τ,(r₂,0))}`;
- the matched token is Spent.

The support is `{LC}`. Copying a represented bit does not duplicate a linear
resource identity or a token.

## Scope

RR-F is a selected existential formation for one Atom under the point profile.
It does not compile a routing graph, and it does not show that routing Atoms
compose in one episode inside a larger Pattern. A later consumer reads an
earlier output by committed reference only (see
[Pattern Carrier Reference](pattern-carrier-reference.md) §§4–5). A zero-input nonempty-output interface
is `Create` and a Retire-only interface without outputs is `Consume`. Neither
is a routing interface. A relation with both supported and ancestorless
outputs is mixed. Consumers that use routing only structurally depend on
RR-S.

## Corrections to the historical reading

Routing need not consume every input. Borrowed contributing inputs are lawful.

Model parameters are not encoded as capability content. Capabilities authorize
the operation; fixed parameter data belongs in immutable parameter bindings or
explicit resource inputs.

---

**Declared prerequisites**

[ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Event-Labelled Resource Derivation](event-labelled-resource-derivation.md) · [Execution-Closed Realized Problem](execution-closed-realized-problem.md) · [Failure Propagation Contract](failure-propagation-contract.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Lineage Contribution Exhaustion](lineage-contribution-exhaustion.md) · [Linear Requirement Profile](linear-requirement-profile.md) · [Linear Use Discipline](linear-use-discipline.md) · [Local Commit Determinacy](local-commit-determinacy.md) · [Pattern Carrier Reference](pattern-carrier-reference.md) · [Pipeline Execution Preparedness](pipeline-execution-preparedness.md) · [Primary Effect Projection](primary-effect-projection.md) · [Realized Execution Problem](realized-execution-problem.md) · [Reference Realization Existence](reference-realization-existence.md) · [Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md) · [Semantic Commit Step](semantic-commit-step.md) · [Semantic Executor State](semantic-executor-state.md) · [Transform Adequacy](transform-adequacy.md) · [Unique Ownership](unique-ownership.md)

**Used as a prerequisite by**

[Root Commitments Do Not Entail Ontology Closure](root-commitments-do-not-entail-ontology-closure.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
