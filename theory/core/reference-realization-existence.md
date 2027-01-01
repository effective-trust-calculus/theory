[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)


# Reference Realization Existence

## 1. Statement and quantifiers

Fix a well-formed admission frame `AFrame[P_K]` with one selected, statically
validated visibility profile `P_K`. Let `(K,KLedger)` be **any** successfully
admitted retained result returned by [Canonical Lifting Fold](canonical-lifting-fold.md)
in the *current finite Gate-flat Core* of [Pattern Grammar](pattern-grammar.md). The result may
contain arbitrary finite admitted combinations of Empty, ordinary Atoms,
Sequence, Parallel, selected Ordered Choice, and Gate with its Gate-flat body.
It is not necessary to assume any realization has already succeeded, that
there is a valid Layer E assembly, or that a complete protocol terminates.

Choose `RFrame_ref[P_K]` of [Layer R Realization Contract](layer-r-realization-contract.md) §7 anchored to
**the exact admission-frame identity** that yielded `(K,KLedger)`, with the
same selected profile and its validated static witness, discrete required-role
hosting, direct keyed edges and the canonical typed fresh-name supply.

**Reference realization.** The canonical realizer returns

```text
realize_R(K,KLedger; RFrame_ref[P_K])
    = Success(F, Entry_K, Exit_K, RF)
```

where `F` satisfies **F-WF1 through F-WF22**, including the lettered
F-WF8a–f and F-WF11a–b clauses, and
`CarriageChecked(F,P_K)` holds. No additional graph-construction premise is
placed on `(K,KLedger)` beyond successful admission under that fold.

This is an **existence result for the selected reference realization frame**,
not an assertion that all other lawful realization frames can construct a
graph for every admitted input. The *semantic* dependency required by the
Relocate-resource Gate body-entry rule applies in every frame, but the direct
one-edge implementation below is specific to the reference frame.

## 2. Admitted source data and typing

The canonical fold retains only finite admitted Action contracts, bounded
Gate-evaluation contracts, closed Boundary Transaction envelopes, their
source-position references, and their staged ledger projections. Rejected
Atoms, discarded Gate probes and unselected Choice candidates do not become
sources. [Canonical Lifting Fold](canonical-lifting-fold.md) §§3–7.5, [Staged Admission Ledger](staged-admission-ledger.md)
§§1.1, 3, 10–11.

By Lemma **ADM-RTYPE** ([Canonical Lifting Fold](canonical-lifting-fold.md) §3.1),
`RTypeOK(K,KLedger,P_K)` holds. In particular, `VDeclOK = V1∧V2∧V3` holds
for each retained Action, including every contained Action, and `G1` holds
for every retained Gate's closed transfer, record and delivery plans. The
reference frame's exact `AFrame` binding is checked by re-admission modulo
typed admission equivalence, not by string equality of a frame label
([Layer R Realization Contract](layer-r-realization-contract.md) §2.1). Finiteness and the canonical
selected-profile witness let this reference-frame input be fixed without
constructing a future visibility snapshot or an execution capsule.

The source families below are **constructors' obligations**, not further
side conditions imposed by this theorem. In particular the accepted Gate
probe's `RootSeed_g` is a comparison exclusion, never an orphan ledger entry;
a sole authorized receiving-side Relocate consumer retains an ordinary
`ResourceClaims` entry tagged by its `(b,s,τ,x)` route. Normal Sequence,
Parallel and Choice feasibility excludes duplicate or independently routed
claims before the Gate closes, and its plan/Action projections identify one
semantic claim at merge. A Relocate slot cannot authorize Retire of that
carrier. These are admission rules, not assumed witness properties
([Staged Admission Ledger](staged-admission-ledger.md) §§3,10–11; [Canonical Lifting Fold](canonical-lifting-fold.md) §§3,5–7.5;
[Boundary Transfer Contract](boundary-transfer-contract.md) §3).

## 3. Finite direct reference construction

**Source-typing fidelity.** The canonical constructor copies the four Gate support typing fields from the already admitted `GateDeliveryPlan_b(s)` to the realized `F` item (not only `RF`), preserving every comparison required by `CarriageChecked`. No independent `Den` evaluation is performed at R. The values are available after full G2 admission, so no new existence hypothesis is introduced.

### 3.1 Units, roles and hosts

Enumerate the admitted Atom and Gate **units** in retained structural preorder
on the Pattern's exact source positions. Within one Gate the Gate unit comes
before its contained admitted body units. Gate-flatness makes each Gate-plus-
body unit interval contiguous, with distinct Gate intervals disjoint. An
unenclosed Atom is a singleton interval. Structural Empty contributes no
unit; unselected Choice contributes no unit.

Let `Role(K)` be the finite union of *required* source-keyed realization
roles. For each Atom `τ`: `act(τ)`; every bound `in(τ,x)` and planned
`out(τ,y)`; selected `cap(τ,q)`; `ev(τ,u)`, `fail(τ,c)`, `aux(τ,z)`;
`mut(τ,m)` and `proj(τ,π)`; `lds(τ,π,δ)`; and one `srcproj(τ,π)`
only when the admitted projection source is **not** an input slot. For an
input-sourced projection, `srcRole(τ,π)` *is* the pre-existing
`in(τ,x_π)` semantic role, not a second role.

For each retained Boundary Transaction `b`: distinguished `bnd(b)`, two
side-local `eval^±(b)`, exactly the Gate-side capability roles required by
the selected side-local evaluation footprints, every preparation-bound
`pres(b,s)`, every required ordinary `recv(b,s)`, one `rec(b,j)` per
retained structural record plan and one `sup(b,d)` per closed Gate delivery
plan. In particular a planned contained-projection or boundary-record
Deliver source **does not** create a preparation-bound `pres`; a
`BoundArtifact` Deliver source does. No optional Structural, Journal or
refinement nodes are introduced. [Action Occurrence Realization](action-occurrence-realization.md) §§2–7;
[Boundary Transaction Realization](boundary-transaction-realization.md) §§2–7.3.

First quotient repeated mentions of the *same semantic role*; then allocate
one **fresh, distinct, typed node** for each role, keyed by
`(origin owner,role family,declaration key)`. The owner-group rule assigns
every free Atom role to its own Independent group and every Gate and all
its contained Action/record/delivery roles to its single Atomic group.
No foreign referenced artifact is hosted as an occurrence node.
Every allocated role hosts a required execution duty and inherits its owner
group, so the reference emits **no** `NonCommitting` node: the only nodes
[Realization Commit Groups](realization-commit-groups.md) §2 permits to be `NonCommitting` are
representation-only structure, which this frame does not create.
[Realization Commit Groups](realization-commit-groups.md) §§2,4; [Realization Footprint](realization-footprint.md) §§2–2.5.

### 3.2 Exact keyed incidences

Define `Keys(K)` as the disjoint union of the following declared finite
source-indexed incidence families. For each key create one **direct, fresh**
edge of its listed kind and orientation. Distinct keys remain distinct edges
when their endpoint pair happens to coincide. Empty declaration families
produce no edges. No kind outside the nineteen constructor-emitted kinds
is generated ([FlowGraph Edge Semantics](flowgraph-edge-semantics.md) §2.1).

| Emitted kind | Declaration key and mandatory orientation | Source |
|---|---|---|
| `ResourceAvailability` | each `(τ,x)`: `in(τ,x)→act(τ)` | Action Occurrence Realization §3 |
| `PlannedResourceOutput` | each `(τ,y)`: `act(τ)→out(τ,y)`; **one** direct edge here, satisfying generic “at least one” | Action Occurrence Realization §5 |
| `ResourceVersionPlan` | each admitted same-identity Advance `(τ,x,y)`: `in→out` | Action Occurrence Realization §6 |
| `ResourceDerivationPlan` | each `(i,τ,o)∈D^plan_τ`: `in(i)→out(o)` | Action Occurrence Realization §6 |
| `CapabilityAvailability` | each Action `q∈Req_a`: `cap(q)→act`; each selected Gate-side assignment: `gcap^σ→eval^σ` | Action Occurrence Realization §4; Boundary Transaction Realization §2.1 |
| `AuthorityUse` | each Action `v∈Use_a`: `cap(q(v))→UseDest(v)`; each selected Gate-side use: `gcap^σ→eval^σ` | Action Occurrence Realization §4; Boundary Transaction Realization §2.1 |
| `EvidenceAvailability` | each `(τ,u)`: `ev(u)→act` | Action Occurrence Realization §4a |
| `FailureSupportPlan` | each `(τ,c)`: `act→fail(c)`, even for an empty failure-authority map | Action Occurrence Realization §4 |
| `AuxiliaryPlan` | each `(τ,z)`: `act→aux(z)` | Action Occurrence Realization §7 |
| `CapabilityMutationPlan` | each `(τ,m)`: `act→mut(m)` | Action Occurrence Realization §7 |
| `CapabilityProvenancePlan` | each `(τ,m,j,q)` for `(j,q)∈Prov_m`: `cap(q)→mut(m)` | Action Occurrence Realization §7 |
| `ProjectionSourcePlan` | each `(τ,π)`: `in(x_π)` **or** `srcproj(π)` → `proj(π)` | Action Occurrence Realization §7 |
| `LocalDeliverySupportPlan` | each `(τ,π,δ)`: `proj(π)→lds(π,δ)` | Action Occurrence Realization §7 |
| `PlannedResourceSupply` | each retained prospective consumer input `(τ_c,x)`: producer's exact `out(τ_p,y)→in(τ_c,x)` | Canonical Realization §9.1 |
| `ControlDependency` | each `(Sequence position,u,v)` for every complete-bipartite pair of adjacent nonempty child exit/entry frontiers | Canonical Realization §4 |
| `BoundaryInput` | each Gate-side `eval^σ→bnd` (noncarrying), plus each preparation-bound `pres(b,s)→bnd` | Boundary Transaction Realization §§2.1,3 |
| `BoundaryOutput` | each ordinary receive key `bnd→recv(b,s)` and each sole authorized Relocate resource `(b,s,τ,x)` entry key `bnd→in(τ,x)` | Boundary Transaction Realization §§4–5 |
| `AttestationDependency` | each retained `(b,j)`: `bnd→rec(b,j)` | Boundary Transaction Realization §7.3 |
| `GateDeliveryFactorPlan` | each closed `(b,d)`: `bnd→sup(b,d)` | Boundary Transaction Realization §7 |

The
`BoundaryOutput(entry,b,s,τ,x)` key is a *second incidence of an existing
kind*, not a twentieth edge kind or a second relocation effect. It comes
from the retained Boundary Transaction, not the Action footprint, and the
Gate's receiving role remains distinct from the Action's input. **Every**
frame must represent this semantic prerequisite; `RFrame_ref` specializes
it to one direct boundary-to-input edge. Under
[Boundary Transaction Realization](boundary-transaction-realization.md) §5 and F-WF9, it exists iff the
exact retained binding `TransactionInputRef(g,s)` is a permitted
receiving-side Relocate input use; Derive, Deliver, capability, evidence and
projection substitutions are not licensed. A planned Gate delivery source
is represented by its closed source-reference correspondence and one
`GateDeliveryFactorPlan`, not an invented source-to-support arc.

### 3.3 Identity, origin, locus and field allocation

For each role and keyed edge, copy its *exact* admitted owner, declaration
reference, source position, origin type, locus footprint and applicable
transaction identity. Action-local roles have singleton `loc(τ)`; the
Gate's `eval^±` roles have their respective singleton side locus;
`bnd`, `rec` and Gate-delivery `sup` have exactly their stipulated
boundary-spanning footprints. The latter match the closed plan's ordered
source/receiving loci, which the footprint stores as an unordered pair.
The source for a `PlannedResourceSupply` is the **consumer Action contract**
despite its two-owner endpoints. The source for a Gate entry edge is the
**Boundary Transaction** despite its Action-owned head. These are the
specified exceptions to within-one-occurrence endpoint ownership, not extra
dependency-source classes. [FlowGraph Well-Formedness](flowgraph-well-formedness.md) F-WF4–6, F-WF10,
F-WF15–19.

### 3.4 Frontiers, realization record and annotation exposure

`Entry_K` and `Exit_K` are computed by [Canonical Realization](canonical-realization.md) §§3–7 over
the allocated roles: an Atom's frontier is `act(τ)`, a Gate's control frontier
is `bnd(b)` ([Realization Footprint](realization-footprint.md) §4; [Canonical Realization](canonical-realization.md) §7), a
Sequence takes its first and last nonempty child frontiers, Parallel the union,
and a selected Choice its selected branch.

`RF` is the realization-footprint index of [Layer R Realization Contract](layer-r-realization-contract.md)
§3. For every retained origin it records the exact source position and the
finite set of nodes and edges allocated to it by §§3.1–3.2. The origins are:

- each Action occurrence `τ`;
- each Boundary Transaction `b`;
- each retained structural position `p` of `K`: Sequence, Parallel, selected
  Ordered Choice together with its selected index, Gate, and Empty.

The allocated set is empty when the realization at that position has empty
frontiers.

The reference creates no Structural node. Two kinds of obligation are
therefore discharged in the indexed side-table form of
[Layer R Realization Contract](layer-r-realization-contract.md) §7, as entries of `RF`:

- the structural obligations: the Choice position and selected-index
  annotation of [Canonical Realization](canonical-realization.md) §6, the Parallel constructor
  correspondence of §5, and the retained Empty-child positions of §4;
- the boundary-footprint items of [Realization Footprint](realization-footprint.md) §3 that are not
  fields of `bnd(b)`: the transfer manifest bindings, the resource-placement
  plan and the capability-mutation plan, each keyed by `BoundaryTxnPlanId b`.

Listed ordinary footprint items with no edge of their own are exposed as
fields or annotations of an allocated role:

- the Borrow/Advance/Retire entries `Disp(τ,x)` remain annotations on the
  occurrence plan `act(τ)` ([Action Occurrence Realization](action-occurrence-realization.md) §3);
- the reserved `AuthOut^plan_τ(m)` family is a field of `mut(τ,m)`
  ([Realization Footprint](realization-footprint.md) §2);
- the reserved `ProjObsIdPlan_τ(π)` is a field of `proj(τ,π)`
  ([Realization Footprint](realization-footprint.md) §2);
- `AuxPayloadRole_z` is a field of `aux(τ,z)` ([Action Occurrence Realization](action-occurrence-realization.md) §7);
- each `LocalDeliveryIdClaim_τ(π,δ)` ([Action Occurrence](action-occurrence.md) §"Local delivery
  identity claims"), with its exact key and supplied value, is a field of
  `lds(τ,π,δ)`, and so lies in that role's executable group
  ([Action Occurrence Realization](action-occurrence-realization.md) §"Local-delivery identity preservation").
  Hosting is not consumption: its sole Success consumer remains
  `LDRoleKey(τ,π,δ)` ([Commit Contract Event Schema](commit-contract-event-schema.md) §2.1).

Each such exposure preserves its item key and fields, so COVER, EXACT and
ONE of [Realization Footprint](realization-footprint.md) §2.1 hold. `Version` and `Derivation` items
are exposed by their own keyed edges in §3.2.

`RF` is finite and is fixed by the same allocation, so it introduces no choice
and no rejection path. Because every required member is allocated in §3.1,
the realization is occurrence-closed and boundary-closed
([Realization Footprint](realization-footprint.md) §5).

## 4. Strict dependency ranking

Assign each role node the lexicographic key

```text
κ(n) = (unit-index of its semantic owner, local-role-rank).
```

The finite unit indices come from §3.1. Use these *reference-host* local
ranks; distinct nodes may share a rank without an edge between them:

| Unit | Rank 0 | Rank 1 | Rank 2 | Rank 3 | Rank 4 |
|---|---|---|---|---|---|
| Action | `cap`, `ev`, `srcproj` | `in` | `act` | `out`, `mut`, `proj`, `fail`, `aux` | `lds` |
| Gate | `gcap^±`, `pres` | `eval^±` | `bnd` | `recv`, `rec`, `sup` | — |

Every same-unit Action edge in §3.2 strictly increases its local rank:
`cap/ev→act`, `cap→in/out/proj`, `in→act/out/proj`, `act→out/mut/fail/aux`,
`cap→mut`, `srcproj→proj` and `proj→lds`. Gate-side
`gcap→eval→bnd`, `pres→bnd` and `bnd→recv/rec/sup` do likewise.

Every cross-unit edge goes **forward in structural unit order**, for exactly
three reasons:

1. Sequence frontiers: the exit role of an earlier nonempty child belongs to
   an earlier unit than every entry role of the next nonempty child (Canonical Realization §4).
2. Prospective resource supply: the allowed producer lies in a **strictly
   earlier Sequence child** at the least common ancestor of the exact
   consumer/producer references, on the Gate-free reference domain
   ([Pattern Carrier Reference](pattern-carrier-reference.md) §6; [Ordinary Resource Locality](ordinary-resource-locality.md) §2.3).
3. Gate body-entry: `bnd(b)` belongs to the Gate unit and the authorized
   input belongs to a subsequent contained body Action unit (Boundary Transaction Realization §5).

No constructor emits a body-to-own-Gate dependency. In particular, source
correspondence for contained-projection Gate delivery is *not* a graph edge.
Thus **every edge** strictly increases `κ`. A directed cycle would
strictly increase `κ` and return to its starting value, a contradiction.
Therefore **F-WF11** holds. This proof does **not** invoke
[Planned Supply Order Redundancy](planned-supply-order-redundancy.md), whose baseline already presupposes a
well-formed graph.

## 5. Commit-group quotient and Atomic closure

Gate-flatness partitions the units into disjoint intervals: each Gate unit
plus all its admitted body units is one Atomic interval; each unenclosed
Atom is a singleton Independent interval. Any cross-group dependency must
be cross-unit (all within-unit nodes share a group), so §4 shows its tail
unit lies strictly before its head unit. Nonoverlapping intervals therefore
give a strictly increasing *group interval index* on every cross-group
edge. Consequently the quotient `Q_exec` has no cycle (**F-WF11a**).

For **F-WF11b**, every node lies in an executable group (§3.1: no
`NonCommitting` node), so any path that leaves and later re-enters one Atomic
group passes through an external executable group and induces a quotient
cycle, already excluded.
Every external prerequisite of an Atomic group is from an earlier group and
is ordered before group readiness. Every required Gate evaluation, transfer,
record, delivery and contained Action role and factor is hosted in that same
Atomic group. This is external closure, *not* an assertion that the group
must execute successfully.

## 6. Exact closure, carriage and remaining well-formedness

The following ledger enumerates all FlowGraph Well-Formedness clauses, with
*both* the source obligation and the check performed by the construction.
Its rows are parts of the proof, not a claim that a bounded graph model has
verified all possible admissions.

| Clause | Source obligation and construction discharge |
|---|---|
| **F-WF1** | `Role(K)` and `Keys(K)` are finite; fresh typed NodeIds and EdgeIds are injective. |
| **F-WF2** | Every edge's named tail/head is a required role, allocated by §3.1 before edge emission. |
| **F-WF3** | Each allocated role has one source-declared recognized node family, each edge one of the nineteen recognized emitted kinds, with defined `Dep`/`Internal`/Boundary classifiers. |
| **F-WF4** | `origin_N`, `origin_E` copy the exact admitted Action, Gate or constructor-position witness. Citations do not become hosted foreign origins. |
| **F-WF5** | Exact `ν` structural positions are copied onto every allocated role and edge; Choice selection, Parallel correspondence and Empty-child positions with no host node are `RF` side-table entries (§3.4). Every Gate delivery support role carries its Gate's position. |
| **F-WF6** | Action and Gate-side evaluation roles have source singleton loci; boundary, record and Gate delivery support have exactly source-declared two-locus footprints. |
| **F-WF7** | Every required execution-relevant role receives its owner group; the discrete reference hosts never mix different role owners. No extra group is introduced by an external citation. |
| **F-WF8** | Every admitted Action's exact occurrence footprint is allocated: dedicated roles and keyed edges (§§3.1–3.2), plus the role fields and annotations of §3.4. No admitted obligation is left unrepresented. |
| **F-WF8a** | Exactly one local delivery support role, edge and identical source item per declared `(τ,π,δ)`, the role carrying the exact `LocalDeliveryIdClaim_τ(π,δ)` field (§3.4); none when the family is empty. |
| **F-WF8b** | Each `Req_a`/`Use_a` key has one direct CA/AU incidence, exact selected capability and use target; every edge satisfies the one-edge INC-PATH option. Distinct keys never collapse. |
| **F-WF8c** | Every evidence/failure/auxiliary declaration has one dedicated family role and direct key edge; no other edges meet those hosts. No evidence artifact is externally co-hosted. |
| **F-WF8d** | Reference plan nodes are distinct and private per mutation/projection/local delivery declaration; non-input projection references have private source-role hosts. |
| **F-WF8e** | Every admitted `Prov_m` pair and mutation plan gets its exact direct CPP/CMP keyed edge (CPP-SINGLE/CMP-SINGLE), with no duplicate or refinement. |
| **F-WF8f** | Every admitted projection gets its exact direct PSP-SINGLE source-role→plan edge; bound input source reuses its **role** without creating another host. |
| **F-WF9** | Complete `RFoot(b)`, including the §3.4 side-table entries for manifest, placement and capability-mutation plans; Gate evaluation supports, preparation-bound present roles, actual receiving interfaces, authorized resource body entry, every bounded record and closed Gate delivery factor are realized with exact declared key cardinality. Planned Deliver sources have no phantom presenting carrier. |
| **F-WF10** | All edges have exactly one of the three source classes; prospective supply belongs to its consuming Action, body entry to its Gate plan. No fourth source or unlicensed cross-owner edge. |
| **F-WF11** | Strict `κ` rank, §4. |
| **F-WF11a** | Strict increase between disjoint group intervals, §5. |
| **F-WF11b** | No external-group reentry; internal predecessors or prior quotient predecessors; full Gate membership, §5. |
| **F-WF12** | Edge/node plan markers remain prospective; `BoundaryOutput` and Gate support do not declare committed availability, version, crossing or delivery. |
| **F-WF13** | Information-bearing edges, if any, are source-licensed `Dep` edges; `E_info⊆E_dep`. |
| **F-WF14** | Every mandatory item copies its *own* admitted declaration key, owner, slot, source view family and exact reference fields. Gate receiving and body-entry item carry the same slot item but are distinct incidences. |
| **F-WF15** | Every Internal edge is within one Action locus or one same-side Gate evaluation locus; prospective supply is same-locus by admission. Boundary entry/factors are boundary-classified, not Internal. |
| **F-WF16** | Exactly two Gate evaluation roles, each with its unique non-carrying `BoundaryInput` and no other outgoing edge; `rec`/`sup` are sinks; ordinary transfer carrier paths factor through `bnd`. |
| **F-WF17** | Each input/output/version/derivation role and edge copies its admitted occurrence, resource disposition and exact planned source/target data, without fabricating liveness or a committed version. |
| **F-WF18** | Each capability assignment/use/provenance/mutation edge retains its selected token, destination and exact provenance reference, with no authority creation at Layer R. |
| **F-WF19** | Every closed Gate Deliver plan has its unique exact BoundArtifact, BoundaryRecord or occurrence-qualified ContainedProjection source and locus, checked at admission and copied without a new source edge. Ordinary projection source-role identity remains exact. |
| **F-WF20** | No reserved StructuralContainment/JournalOrder/CommitDependency/BoundaryPayload kinds are emitted and no structural annotation becomes an executable prerequisite. |
| **F-WF21** | All dependency sources exhaust the admitted constructor keys in §3.2. Gate delivery is represented by closed source correspondence and factor, not invented arc. An `ExecIn_a` declaration without `InputRef` cannot formally designate a current-episode producer; lawful Layer E assembly forbids consuming graph-unrepresented current-episode output and fixes such values in `Capsule(q)`. Supplyability of arbitrary source classes remains an open Layer E question, *not* an extra Layer R existence premise. |
| **F-WF22** | No scheduler event, log, worker assignment, cache, retry or other runtime-only implementation role is generated. |

**CarriageChecked.** Canonical Realization §1 defines the only mandatory
nonempty item families: Action input/source derivation `ResView`, consumer
`PlannedResourceSupply` `ResView`, local delivery support `ItemView`, transfer
`BoundaryInput`/`BoundaryOutput` `ItemView` where fixed by the source,
record-plan `ItemView`, and Gate delivery support `ItemView`. The item
of each admitted Action input is typed by V3; local-delivery support by V2;
Gate transfer/record/support by G1. Admission's `ADM-RTYPE` therefore
supplies the hypotheses of Lemma **CR-TYPE**. Copy
exact source reference fields and leave other empty-permitted families empty:
all emitted items satisfy view, upper bound, source license and field
fidelity under the *one* profile `P_K`. A `BoundaryOutput(entry)` copies the
same one G1-typed slot item as its Gate-owned receiving incidence; the
Action's distinct `ResourceAvailability` copies its own source-typed
`ResView` and need not have the same view. No future payload or untyped
carrier is fabricated.

## 7. Totality of canonical construction

Allocation is finite and each mandatory incidence is indexed by a *retained*
source declaration. All required endpoints are either the same source's
roles, the exactly retained output role of a prospective producer, or the
admitted body consumer input role for its exact Gate slot. Source matching is
fixed before Layer R by the successful admission checks: exact
`TransactionInputRef` with authorized destination, complete
`GateDeliveryPlanSet_b` and uniquely closed source, retained `Prov_m` and
projection references, validated resource/authority arrangements, and
`RTypeOK` under `P_K`. The reference encoding makes no optional
co-hosting, edge-path, grouping or representation choice that could fail
an additional unification constraint.

Therefore every required typed host and edge can be allocated, with no
unresolved endpoint or ungrounded source, and `Entry_K`, `Exit_K` and `RF` are
determined by §3.4. The finite recursive constructor
terminates, and the graph it returns satisfies §6. Its completed
`CarriageChecked` check succeeds by CR-TYPE. The realization typing rejection
rule (Canonical Realization §1) cannot reject because ADM-RTYPE holds.
There is no other constructor-time rejection left under the reference
encoding. Hence the canonical result is `Success(F,Entry_K,Exit_K,RF)`,
which proves §1. □

### 7.1 Admission premise

The theorem's `ADM-RTYPE` and
`CarriageChecked` premises include retained Gate `G1`/`G2` results and exact
compact support descriptor formation. This does not change the theorem's
quantifiers or furnish a source metadata import, Gate production plan,
committed `CarrySuppCore` profile presentation, Layer E execution, or
successful visibility delivery. It uses only source contracts established
independently by the admission fold.

## 8. Exact limits and proof usage

- The theorem quantifies over **every admitted current-Core result**, not only
  graphs in the bounded test generator. The proof is a source-level finite
  induction/constructor argument, not machine verification of an arbitrary
  implementation or all possible execution environments.
- It proves Layer R **existence and well-formed typed carriage under
  `RFrame_ref` only**. It does not prove Layer E capsule supplyability,
  assembly existence, successful commit, protocol termination, disclosure
  soundness under every profile, or all-frame realizability.
- The all-frame body-entry law preserves the semantic dependency, but any
  implementation under another lawful `RFrame` must establish that frame's
  own representation satisfiability and refined incidence conformance.
- The admitted Borrow/Advance resource claim and joint atomic postconditions
  are *upstream consistency restrictions*. Their separate successful-commit
  theorem is [Gate Transaction-Local Resource Locality](gate-transaction-local-resource-locality.md) and the atomic
  commit contract; this theorem does **not** use successful commitment to prove
  graph construction or dependency order.
- [Planned Supply Order Redundancy](planned-supply-order-redundancy.md), downstream quotient-shape results
  and every result previously conditional on realization success remain
  distinct theorems. This theorem can discharge their **reference-frame
  realization existence premise** when their other assumptions hold; it does
  not automatically prove their remaining conclusions or remove the premise
  for arbitrary frames.
- Whether arbitrary declared execution-only values are fixed, supplyable and
  locus-lawful in a valid R→E assembly, committed-frame exactness beyond the
  proved cases, general Gate delivery semantics, a future Core carriage-license
  design, and representation order reflection for all frames remain separately open.

---

**Declared prerequisites**

[Action Occurrence Realization](action-occurrence-realization.md) · [Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Boundary Transaction Realization](boundary-transaction-realization.md) · [Boundary Transfer Contract](boundary-transfer-contract.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Canonical Realization](canonical-realization.md) · [Complete Admission Frame](complete-admission-frame.md) · [FlowGraph Edge Semantics](flowgraph-edge-semantics.md) · [FlowGraph Well-Formedness](flowgraph-well-formedness.md) · [Layer R Realization Contract](layer-r-realization-contract.md) · [Ordinary Resource Locality](ordinary-resource-locality.md) · [Pattern Carrier Reference](pattern-carrier-reference.md) · [Pattern Grammar](pattern-grammar.md) · [Realization Commit Groups](realization-commit-groups.md) · [Realization Footprint](realization-footprint.md) · [Staged Admission Ledger](staged-admission-ledger.md) · [Typed Semantic Carriage](typed-semantic-carriage.md)

**Used as a prerequisite by**

[Execution Theory Boundary](execution-theory-boundary.md) · [Pipeline Independence Completeness](pipeline-independence-completeness.md) · [Pipeline Readiness Completeness](pipeline-readiness-completeness.md) · [Planned Supply Order Redundancy](planned-supply-order-redundancy.md) · [Realization Soundness](realization-soundness.md) · [Realized Execution Problem](realized-execution-problem.md) · [Routing Reification](routing-reification.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
