[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Realization Soundness

## 1. Statement

Let `(K,KLedger)` be validly admitted under a Complete Admission Frame
`AFrame[P_K]`, and let `RFrame[P_R]` be a well-formed, profile-continuous Layer R
realization frame, `VProfileRef(P_R) = VProfileRef(P_K)`.

**(T) No typing rejection.** Canonical realization under `RFrame[P_R]` does not
reject on typing grounds ([Canonical Realization](canonical-realization.md) §1), and every item it emits
has one defined view under `P_R`, lies within its kind's upper bound, and is
licensed by its emitting source contract.

**(P) Preservation.** If canonical realization under `RFrame[P_R]` returns
`Success(F,...)` with `CarriageChecked(F,P_R)` and `F` well-formed, then `F` is
finite and satisfies the preservation conclusions below.

The preservation conclusions are:

```text
1. every represented semantic origin is admitted;
2. every admitted execution-relevant origin has a complete footprint;
3. every dependency and typed carriage relation used downstream is explicit;
4. realization commits no primary semantic effect;
5. it invents no authority, ancestry, projection, or crossing;
6. every boundary-classified dependency remains owned by its Boundary
   Transaction and every cross-domain `F_info` path between ordinary nodes is
   Gate-mediated, while non-carrying constructor/commit control remains explicit
   in `F_dep` rather than being reclassified as boundary carriage;
7. the result is unique up to typed FlowGraph isomorphism.
```

**Scope.** The theorem does not assert that a successful well-formed
construction exists. For the reference realization frame `RFrame_ref[P_K]`
([Layer R Realization Contract](layer-r-realization-contract.md) §7) that existence claim is established by [Reference Realization Existence](reference-realization-existence.md) for the selected reference frame only. For
another frame, satisfiability of its representation rules is an open
all-frame obligation. Arguments that need a successful
realization carry it as a premise. Typing rejections are characterized exactly
by [Canonical Realization](canonical-realization.md) §1. The theorem establishes neither a visibility snapshot
for `F` nor the downstream visibility laws for the history-indexed members
of the selected profile ([Visibility Profile Selection Contract](visibility-profile-selection-contract.md) §2.4).

## 2. Proof

> **Proof**
> **(T).** By Lemma ADM-RTYPE of [Canonical Lifting Fold](canonical-lifting-fold.md) §3.1,
> `RTypeOK(K,KLedger,P_K)` holds, and `P_R = P_K`. So [Canonical Realization](canonical-realization.md) §1
> does not reject on typing grounds, and by its Lemma CR-TYPE every emitted item
> has one defined view under `P_R`, lies within its kind bound and is licensed by
> its source contract.
>
> **(P).** Pattern Structural Finiteness and finite admitted contracts give
> termination and finiteness. Proceed by structural induction on the admitted
> structure, with the success and well-formedness of `F` as hypotheses.
>
> **Origins and footprints (1–2).** `KEmpty` contributes none. `KAtom` uses the
> occurrence-closed construction of [Action Occurrence Realization](action-occurrence-realization.md), giving
> F-WF4 and F-WF8. Its §4 constructor emits, for each key of `K_P2(τ)`, one
> direct edge of the key's kind from its slot's own capability-interface node,
> which shares a node with no other slot and no head (capability-node exclusivity), and records that edge under `key_τ`. Each `E_k` is therefore a
> one-edge simple path, with no interior nodes at which keys could be spliced,
> hence F-WF8b holds. Its §§4, 4a and 7 constructors likewise emit one direct
> keyed edge per key of `K_P3(τ)`: from a node holding only evidence-use roles
> of `τ` into `act_R(τ)`, and from `act_R(τ)` into nodes holding only
> failure-support or only auxiliary-plan roles of `τ`, none of them a frontier
> node. So F-WF8c holds. **Where the fixed realization frame selects the
> reference-node discipline**, its §7 constructor also creates declaration-indexed
> `SemanticSupport` mutation, projection and local-delivery plan nodes with
> separate canonical hosts. For every non-input admitted projection source, the
> reference interface is occurrence-owned, so its source edge is local and
> same-group without co-hosting a shared artifact. Thus F-WF8d and the
> corresponding reference-profile F-WF7 role-host check hold **for that fixed
> frame**. These extra representation conditions are not inferred for another
> lawful `RFrame`. The Gate case uses boundary-closed
> [Boundary Transaction Realization](boundary-transaction-realization.md), giving F-WF4 and F-WF9 for the complete
> envelope. Sequence, Parallel, and selected Choice form only typed unions of
> their admitted child footprints and add no new semantic origin. Keys are
> occurrence-scoped and constructors add no `CapabilityAvailability`,
> `AuthorityUse`, `EvidenceAvailability`, `FailureSupportPlan` or
> `AuxiliaryPlan` edge, so F-WF8b and F-WF8c survive typed union. Because
> evidence, failure-support and auxiliary-plan role nodes are not frontier nodes, constructor `ControlDependency` edges
> never meet them.
>
> **Dependency and carriage completeness (3).** Constructor edges are exactly
> the admitted control dependencies. Occurrence and boundary realization expose
> every contract dependency and carrier role. F-WF10, F-WF13–14, and F-WF21 are
> preserved by typed union and the explicit constructor attachments.
>
> **No commitment or invention (4–5).** Every rule produces planned nodes,
> edges, annotations, and commit groups only. F-WF12 forbids committed labels.
> F-WF17–19 require resource, capability, and projection incidence to agree
> exactly with the admitted contracts; the boundary case reserves but does not
> publish a crossing identity. Structural and journal elements cannot escalate
> by F-WF20.
>
> **Boundary mediation and control separation (6).** F-WF15 keeps Internal
> edges same-locus. F-WF16 owns the two side-local Gate evaluation support roles,
> their non-carrying `BoundaryInput` prerequisites, the terminal
> boundary-spanning Gate delivery support roles, and the no-carrier-bypass rule.
> Gate-Cut Separation therefore partitions `F_dep` into internal, non-carrying
> control/order, and boundary dependency families; Gate-Mediated Path
> Factorization proves that every cross-domain `F_info` path between ordinary
> nodes uses the typed Boundary Transaction route.
>
> Sequence is deliberately different: it may add a forward non-carrying
> `ControlDependency` between children in distinct realized domains. That edge is
> preserved in `F_dep` but is not an information/carrier crossing.
>
> **Well-formed constructor composition.** Sequence adds only forward control
> dependencies; Parallel adds no invented inter-branch dependency; Choice
> realizes only its selected branch; the Gate footprint is one atomic group.
> The well-formedness premise of (P) applies to the completed graph, including
> commit-group integrity (F-WF7) and F-WF11, F-WF11a and F-WF11b.
>
> **Prospective supply.** [Canonical Realization](canonical-realization.md) §9.1 adds one
> `PlannedResourceSupply` edge per retained planned claim. Clause 3 needs it: the
> consumer's later read of the producer's output content is a carriage relation
> used downstream, and the complete path is producer Action-plan → output role
> → Supply → input role → consumer Action-plan. Clause 6 holds because the edge
> is Internal with same-locus ordinary endpoints (F-WF15), so it lies in
> `E_int`. For admitted Gate-free results retaining planned resource claims,
> [Planned Supply Order Redundancy](planned-supply-order-redundancy.md) §1(2)–(3a) establishes unchanged
> executable commit-group order and quotient acyclicity (F-WF11a).
> Its (3b) establishes node-level dependency acyclicity (F-WF11) for
> `RFrame_ref` by the independent reference-frame construction. In other
> frames (P) requires F-WF11 through well-formedness of the completed graph.
> Quotient acyclicity alone does not establish it.
>
> **Uniqueness (7).** Canonical Realization Uniqueness supplies the typed graph
> isomorphism for the fixed realization profile. □

> **Typing index.** The induction is performed at one fixed `P_R` typing
> index. The Atom, Gate and constructor cases emit only the mandatory items of
> the emission rule of [Canonical Realization](canonical-realization.md) §1, whose typing and source
> license (T) supplies. Typed unions and constructor attachments preserve the
> index. No proof step manufactures local delivery or committed support from a
> mere planned incidence, chooses another profile, or infers a visibility
> snapshot.

## 3. Completeness boundary

Completeness concerns the represented ETC semantic model. Layer E and privacy
theory may use only dependencies and carriage relations explicit in `F`; no
claim is made that a physical deployment has modeled every side channel.

---

**Declared prerequisites**

[Action Occurrence Realization](action-occurrence-realization.md) · [Boundary Transaction Realization](boundary-transaction-realization.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Canonical Realization](canonical-realization.md) · [Canonical Realization Uniqueness](canonical-realization-uniqueness.md) · [FlowGraph Well-Formedness](flowgraph-well-formedness.md) · [Gate-Cut Separation](gate-cut-separation.md) · [Gate-Mediated Path Factorization](gate-mediated-path-factorization.md) · [Layer R Realization Contract](layer-r-realization-contract.md) · [Planned Supply Order Redundancy](planned-supply-order-redundancy.md) · [Realization Footprint](realization-footprint.md) · [Reference Realization Existence](reference-realization-existence.md) · [Typed Semantic Carriage](typed-semantic-carriage.md) · [Visibility Profile Selection Contract](visibility-profile-selection-contract.md)

**Used as a prerequisite by**

[Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Execution Theory Boundary](execution-theory-boundary.md) · [Frozen-Episode Staged Protocol Soundness](frozen-episode-staged-protocol-soundness.md) · [Pipeline Independence Completeness](pipeline-independence-completeness.md) · [Pipeline Readiness Completeness](pipeline-readiness-completeness.md) · [Realized Execution Problem](realized-execution-problem.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
