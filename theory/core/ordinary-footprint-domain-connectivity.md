[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Ordinary Footprint Domain Connectivity

> **Theorem.** For the five mandatory ordinary incidence kinds:
>
> - **(A)** Every node in an enumerated list of an occurrence's roles lies in the
>   realized domain of its Action-plan node, under two stated witness
>   hypotheses. A projection that declares no authority-use site and is not
>   sourced from one of the occurrence's own inputs need not.
> - **(B)** Adding the incidences leaves **occurrence linkage** unchanged:
>   transitive connection of occurrences through domains that meet their
>   footprints. This is not preservation of the domain partition.
> - **(C)** The change of the domain partition is exact. Evidence-use,
>   failure-support and auxiliary-plan roles and all keyed-path interior nodes
>   attach to the Action-plan domain. The `EvidenceAvailability`,
>   `FailureSupportPlan` and `AuxiliaryPlan` incidences change no other domain
>   relation. Outside those support nodes, the only merges join the Action-plan
>   domain with the domains of the occurrence's capability interfaces and
>   authority-use destinations. Such a merge can place two occurrences'
>   Action-plan nodes in one realized domain.

## 1. Setting

Fix a well-formed FlowGraph `F` satisfying F-WF8b, F-WF8c and F-WF15
([FlowGraph Well-Formedness](flowgraph-well-formedness.md)). For an ordinary Action Occurrence `τ` with
schema `a`, let `E_SQ1(τ)` be its keyed `CapabilityAvailability`,
`AuthorityUse`, `EvidenceAvailability`, `FailureSupportPlan` and
`AuxiliaryPlan` edges, and `E_P3(τ)` the last three kinds
([Realization Footprint](realization-footprint.md) §§2.2–2.3). Let `E_SQ1 = ⋃_τ E_SQ1(τ)` and
`E_P3 = ⋃_τ E_P3(τ)` over every ordinary occurrence of `F`. Realized domains are
the weak components of `F_int = (N_ord, E_int)` ([Realized Domain](realized-domain.md) §1), where
`E_int ⊆ E_dep` ([FlowGraph Edge Semantics](flowgraph-edge-semantics.md) §5). Write `~_G` for the
weak-connectivity relation of `G_int`.

Every edge of `E_SQ1(τ)` is `Internal`, has ordinary singleton-locus endpoints
at `loc(τ)` and lies in `RFoot(τ)` (INC-EXACT; [Action Occurrence Realization](action-occurrence-realization.md)
§11). By F-WF15 it lies in `E_int`.

The witness hypotheses are:

```text
H-WIT    each dependency required by Action Occurrence Realization §3 (input
         role -> act_R), §5 (act_R -> output role) and §7 (act_R -> mutation-
         plan role; projection-plan role -> local-delivery-support role) is
         witnessed by a directed path of E_int edges inside RFoot(τ);

H-WIT⁻   H-WIT with every witness path disjoint from E_SQ1;

H-SRC    if the declared source of projection pi is a bound input x of τ, the
         ProjectionSourcePlan incidence into pi's projection-plan role is a
         path of E_int edges whose tail is the input carrier role of x.

H-SRC⁻   H-SRC with each such witness path disjoint from E_SQ1.
```

The canonical realization satisfies all four with single edges of the kinds
of those sections, none of which is a kind of `E_SQ1`.

For part C, define for each ordinary `τ`:

```text
S(τ)     the incidence support set: every node hosting an evidence-use,
         failure-support or auxiliary-plan role of τ, and every interior node
         of a keyed path of K_SQ1(τ);
S_P3(τ)  the nodes of S(τ) that host such a role or are interior to a path
         of K_P3(τ);
Anch(τ)  the incidence anchor set: act_R(τ), every cap_R(τ,q) for q ∈ Req_a,
         and every UseDest_R(τ,v) for v ∈ Use_a
         (Action Occurrence Realization §4).
```

Let `S = ⋃_τ S(τ)` and `S_P3 = ⋃_τ S_P3(τ)`.

## 2. Statement

**(A) Footprint connectivity.** Under H-WIT and H-SRC, the following nodes of
`RFoot(τ)` lie in `Dom_F(act_R(τ))`:

```text
every input carrier role and every output role;
every capability interface cap_R(τ,q), and every node of a keyed path of K_SQ1(τ);
every authority-use destination role;
every evidence-use, failure-support and auxiliary-plan role;
every mutation-plan role;
the projection-plan role of pi, and its local-delivery-support roles,
  whenever UseProj_a(pi) is nonempty or the source of pi is a bound input of τ.
```

A projection with `UseProj_a(pi)` empty whose source is not a bound input of
`τ` need not lie in `Dom_F(act_R(τ))`, and neither need its source role or its
local-delivery-support roles. This is a case without a guarantee, not a
classification: such a projection may still reach `act_R(τ)` by another path.

The list is not a census of `RFoot(τ)`. (A) says nothing about:
- projection source roles other than bound inputs;
- planned version, derivation or capability-provenance support;
- carrier or token representation attached to a capability interface;
- representation-only nodes other than keyed-path interiors.

**(B) Occurrence linkage is unchanged.** For a graph `G` on the nodes of `F`,
let `B(G)` be the bipartite **occurrence-domain incidence graph** whose vertices
are the ordinary Action Occurrences of `F` and the weak components of `G_int`,
with `τ` adjacent to `C` when `C` meets `RFoot(τ)`. Write `τ ≍_G τ'` when `τ`
and `τ'` are connected in `B(G)` (**occurrence linkage**). Let `F⁻` be `F` with
the edges `E_SQ1` removed. Then:

```text
≍_F  =  ≍_{F⁻}.
```

Occurrence linkage is strictly weaker than sharing a realized domain. Sharing a
domain in `F` implies linkage, but linkage does not imply a shared domain in
`F` or in `F⁻`, and (B) does not preserve the domain partition.

**(C) Exact domain change.**

```text
(C1)  every node of S(τ) lies in Dom_F(act_R(τ));

(C2)  on N_ord \ S, ~_F is the least equivalence relation that contains ~_{F⁻}
      and relates every node of Anch(τ) to act_R(τ), for every ordinary τ;

(C3)  P3 pendant attachment: let F^{∖P3} be F with the edges E_P3 removed.
      On N_ord \ S_P3, ~_F equals ~_{F^{∖P3}}, and every node of S_P3(τ) lies
      in Dom_F(act_R(τ));

(C4)  under H-WIT⁻ and H-SRC⁻, the anchors needed in (C2) reduce to the
      capability interfaces cap_R(τ,q) and the projection-plan roles of the
      projections pi with UseProj_a(pi) nonempty whose source is not a bound
      input of τ.
```

## 3. Proof

> **Proof**
> **(A).** All paths below use `E_int` edges, so weak connectivity in `F_int`
> follows.
>
> - Input roles reach `act_R(τ)` and `act_R(τ)` reaches output and mutation-plan
>   roles by H-WIT.
> - `cap_R(τ,q)` reaches `act_R(τ)` along the path of `(τ,CapabilityAvailability,q)`.
>   An authority-use destination is the head of a path from `cap_R(τ,q(v))`. Every
>   interior node of a keyed path lies on that path.
> - `ev_R(τ,u)` reaches `act_R(τ)`; `act_R(τ)` reaches `fail_R(τ,c)` and
>   `aux_R(τ,z)` (Realization Footprint §2.3).
> - If `UseProj_a(pi)` is nonempty, take `v` in it: the path of
>   `(τ,AuthorityUse,v)` ends at the projection-plan role and starts at
>   `cap_R(τ,q(v))`, which is connected to `act_R(τ)`. If the source of `pi` is a
>   bound input `x`, H-SRC gives a path from the input role of `x`, which is
>   connected to `act_R(τ)`. In either case local-delivery-support roles follow
>   by H-WIT.
>
> For non-necessity, take a canonical realization of an occurrence with one
> projection `pi`, `UseProj_a(pi)` empty, sourced from an available
> Observation Artifact that no other role cites. The only edges at the
> projection-plan role are the `ProjectionSourcePlan` from the source role and
> the local-delivery edges, and no clause above connects these roles to the rest
> of `RFoot(τ)`. They form their own component.
>
> **(B).** Add the edges of `E_SQ1` to `F⁻` one at a time. Let `e` belong to
> `E_SQ1(σ)`, and let it join components `C1 ∋ tail(e)` and `C2 ∋ head(e)` of the
> current internal projection. Both endpoints lie in `RFoot(σ)`, so `C1` and `C2`
> are both adjacent to `σ` in the incidence graph. Merging two vertices with a
> common neighbour leaves the connectivity among the remaining vertices
> unchanged: a path through the merged vertex can be rerouted through `C1`, `σ`
> and `C2`. If `e` joins nothing new, the incidence graph is unchanged. By
> induction, occurrence linkage in `F` equals occurrence linkage in `F⁻`.
>
> **(C).** *Step 1: isolation.* In `F⁻` no node of `S` meets an `E_int` edge. An
> interior node of a keyed path `E_k` meets no edge outside `E_k` (path-interior exclusivity,
> Realization Footprint §§2.2–2.3), and `E_k ⊆ E_SQ1`. A node hosting an
> evidence-use, failure-support or auxiliary-plan role meets no dependency edge
> other than keyed edges of `E_P3` (support-node exclusivity), and `E_int ⊆ E_dep`. Each node of
> `S` is an endpoint of an `E_int` edge of `F`, hence lies in `N_ord`. So it is
> its own component of `F⁻_int`.
>
> *Step 2: separation.* Call `τ` keyed when `K_SQ1(τ)` is nonempty. No anchor of
> a keyed occurrence lies in `S`, and the sets `S(τ)` are pairwise disjoint.
> - A node hosting a P3 role hosts only P3 roles (support-node exclusivity). An anchor is
>   `act_R(τ)`, a capability interface, or a use destination, which is an
>   input, output or projection-plan role or `act_R(τ)` (Action Occurrence
>   Realization §4). So no anchor hosts a P3 role.
> - Every anchor of a keyed `τ` is an endpoint of a key of `τ`:
>   - `cap_R(τ,q)` is the tail of `(τ,CapabilityAvailability,q)`;
>   - `UseDest_R(τ,v)` is the head of `(τ,AuthorityUse,v)`;
>   - `act_R(τ)` is the head of every `CapabilityAvailability` and
>     `EvidenceAvailability` key and the tail of every `FailureSupportPlan` and
>     `AuxiliaryPlan` key. `τ` has an `AuthorityUse` key only if it has a
>     `CapabilityAvailability` key.
>
>   An endpoint of a simple path is not its interior. It meets an edge of that
>   key, so it is not interior to another key either (path-interior exclusivity).
> - A node of `S(τ)` meets an edge of a key of `τ`: a P3 role is a terminal of its
>   key, and an interior node lies on its key's path. A node of `S(σ)` meets
>   edges of `σ`'s keys only, under support-node exclusivity for role nodes and path-interior exclusivity for
>   interiors. So for `τ ≠ σ`, `S(τ)` and `S(σ)` are disjoint.
>
> If `τ` is not keyed, `Anch(τ) = {act_R(τ)}` and Step 3 gives
> `V(τ) = {act_R(τ)}`. Such a `τ` contributes no merge below, so nothing is
> needed about it.
>
> *Step 3: attachment.* Let `V(τ) = Anch(τ) ∪ S(τ)`. The edges of `E_SQ1(τ)`
> connect `V(τ)`:
> - every capability interface reaches `act_R(τ)` along its
>   `CapabilityAvailability` path (INC-COVER, INC-PATH);
> - every `AuthorityUse` path starts at a capability interface;
> - every `EvidenceAvailability`, `FailureSupportPlan` and `AuxiliaryPlan` path
>   has `act_R(τ)` as an endpoint;
> - every node of `V(τ)` is `act_R(τ)` or lies on one of these paths.
>
> If `τ` has no key, `V(τ) = {act_R(τ)}`. Conversely, every node of every path of
> `E_SQ1(τ)` lies in `V(τ)`.
>
> *Step 4: join.* `E_int` is the union of `F⁻`'s internal edges and `E_SQ1`, so
> `~_F` is the least equivalence relation that contains `~_{F⁻}` and makes each
> `V(τ)` one class. (C1) follows, since `S(τ) ⊆ V(τ) ∋ act_R(τ)`.
>
> For (C2), take `x ~_F y` with `x, y ∉ S`, witnessed by a chain of steps. Each
> step is an `F⁻` step or a step inside one `V(τ)` with `τ` keyed. By Step 1 an
> `F⁻` step at a node `s ∈ S(τ)` is trivial. By Step 2, `s` lies in no `V(σ)`
> with `σ ≠ τ` keyed. So
> the steps on either side of `s` are both inside `V(τ)` and fuse into one step
> that avoids `s`. Repeating this removes every node of `S`. The remaining
> steps join non-support nodes by `~_{F⁻}` or inside some `Anch(τ)`. The
> converse inclusion is immediate.
>
> (C3) is the same argument with `E_P3`, `F^{∖P3}`, `S_P3(τ)` and
> `V_P3(τ) = {act_R(τ)} ∪ S_P3(τ)`, with "keyed" meaning `K_P3(τ)` nonempty.
> - Isolation in `F^{∖P3}` uses support-node exclusivity and path-interior exclusivity for P3 keys.
> - Every P3 path has `act_R(τ)` as an endpoint, so the anchor set is the
>   single node `act_R(τ)`, and the least equivalence relation is `~_{F^{∖P3}}`
>   itself.
>
> (C4). Under H-WIT⁻ the input and output roles of `τ` lie in
> `Dom_{F⁻}(act_R(τ))`. By H-SRC⁻, so does the projection-plan role of every
> input-sourced projection. Of the anchors of `τ`, only the capability
> interfaces and the projection-plan roles of projections with `UseProj_a(pi)`
> nonempty that are not input-sourced can therefore merge anything. □

## 4. Consequences and limits

- **Action-plan domains can merge in a general permitted incidence configuration.**
  The abstract part (C) permits merges when two occurrence footprints are
  connected already by internal structure outside `E_SQ1` and separate `E_SQ1` anchor
  attachments join the respective components. Its earlier illustrative example
  assumed that one shared pre-existing artifact `s` was the *same graph
  node* for two occurrences' projection plans. **That specific realization is
  not licensed by the private source reference rule:** each ordinary occurrence
  instead owns a distinct source-reference interface while both may cite the
  same admitted artifact identity. Mere shared citation therefore creates no
  `F_int` edge and no shared domain. Any alternative profile proposing a shared
  source node would need independent footprint, commit-group, and source/order
  lawfulness proofs before it could serve as a witness. The algebraic merge
  formula (C) remains correct for the well-formed graphs in its existing scope;
  it does not assert such an alternative profile exists.
- **Structural Separability.** [Structural Separability](structural-separability.md) quantifies over
  distinct realized domains of the actual graph. Neither (B) nor (C) transports
  that premise across profiles or from `F⁻` to `F`. What (C) supplies is which
  distinct domains of `F⁻` survive in `F`:
  - two such domains merge only through a chain of anchor merges;
  - P3 incidences cause none (C3);
  - under H-WIT⁻ and H-SRC⁻, every merge passes through a capability interface
    or through an authority-used projection not sourced from a bound input
    (C4).
- **Pendant families.** The P3 incidences only attach support structure to an
  existing Action-plan domain. This depends on support-node exclusivity: a further dependency
  edge at a P3 role node can merge domains. `CapabilityAvailability` merges
  `Dom_{F⁻}(cap_R(τ,q))` with the Action-plan domain. That domain is a singleton
  unless the profile gives the interface non-keyed dependency edges, which
  capability-node exclusivity does not forbid. `AuthorityUse` is the only kind that reaches roles
  of other families.
- **Hypotheses.** (B) needs no node-sharing rule: only that every incidence
  edge lies in `E_int` with both endpoints in one footprint. (C) uses INC-COVER,
  INC-PATH, path-interior exclusivity and support-node exclusivity, but not path exclusivity or capability-node exclusivity. (B) also follows from
  (C2), since `Anch(τ) ⊆ RFoot(τ)`.
- [Gate-Mediated Path Factorization](gate-mediated-path-factorization.md) is unaffected: the incidence edges are
  `Internal`, so licensed carriage on them adds only intra-domain `F_info`
  edges.
- **Scope.** All parts are stated for one graph `F`. They are not a claim that
  two realization profiles have the same domain partition. They cover ordinary
  incidences only, not the Gate-side capability and authority uses of a
  Boundary Transaction.
- H-SRC and H-SRC⁻ are hypotheses, not readings forced by
  [Action Occurrence Realization](action-occurrence-realization.md) §7, which says only "the exact bound
  projection source".

---

**Declared prerequisites**

[Action Occurrence Realization](action-occurrence-realization.md) · [FlowGraph Edge Semantics](flowgraph-edge-semantics.md) · [FlowGraph Well-Formedness](flowgraph-well-formedness.md) · [Realization Footprint](realization-footprint.md) · [Realized Domain](realized-domain.md)

**Used as a prerequisite by**

None declared

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
