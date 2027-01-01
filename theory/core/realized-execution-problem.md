[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Realized Execution Problem

## 1. Purpose

A **Realized Execution Problem** fixes the semantic object that Layer E may
execute. It contains a realization-sound FlowGraph, an initial semantic state,
complete commit contracts, and one deterministic failure-propagation contract.
It is deliberately a raw execution object: the additional conditions required
for scheduler canonicity are stated downstream in [Execution Completeness Conditions](execution-completeness-conditions.md).

## 2. Definition

```text
X = (F, Sigma_0, Theta, Phi_fail)
```

where:

```text
F:
  a finite well-formed realized FlowGraph

Sigma_0:
  the fixed initial semantic state

Theta(q):
  the complete normative commit contract of each executable CommitGroupId q

Phi_fail:
  one fixed deterministic Failure Propagation Contract
```

### 2.0. Realized visibility-typing provenance

The four coordinates of `X` are unchanged. If `F` comes from one valid
`RFrame[P_R]`, its typing judgment `F : FlowGraph[P_R]` is retained in the
**fixed RTypingCert inside EAIn**, not an extra executor-mutable store or a
new post-realization visibility selection. The assembly must preserve that
index, including where `Carry_F` is empty. Every committed path-support
reference reads the exact `F` and its previously typed items; Layer E may
neither select a different `Q` nor alter `view_(P_R)(γ)` while publishing
`Theta` effects. Later visibility evaluation does not belong to `X`'s
transition state.

A validly admitted `(K,KLedger)` is never rejected by realization on typing
grounds ([Realization Soundness](realization-soundness.md) §1(T)). Successful realization itself remains
a premise: for the selected reference realization frame it is supplied by [Reference Realization Existence](reference-realization-existence.md), without implying that a valid `EAIn` exists for every admitted input. Given a successful realization, a valid `EAIn`
with its certificate exists whenever the remaining assembly inputs of §2.1 are
supplied. No
visibility snapshot, delivery availability or lawfulness of the history-indexed
members of `P_R` is asserted.

### 2.0.1 Fixed realization-typing evidence

An **R-to-E realization-typing certificate** `RTypingCert` is immutable assembly evidence, not a new mutable executor-state coordinate:

```text
RTypingCert = (
  ExactAdmissionFrameRef(AFrame),
  AdmittedResultRef(K,KLedger),
  VProfileRef(P_K),
  ExactRFrameRef(RFrame[P_R]),
  ExactRealizationRef(F,RF),
  StaticFormationWitness(w_K),
  ExactCarriageCheckEvidence(w_F),
  SourceIndexedItemAndDeclarationLicenses
)
```

Validation checks **exact identity coherence** `P_R=P_K`, all references against the retained objects, and the completed graph's actual F-WF13 and kind/source/declaration licensing. Display labels or a digest with no independently validated object binding do not suffice. The certificate is required for valid `EAIn` even if `Carries_F` is empty. It is *not* reconstructed from the graph's labels, local delivery event fields or an eventual snapshot.

**Validation procedure.** `ValidateCert(c)` performs, in order:

```text
(i)   VStatic(P_K,w_K) by the finite FinStat decision procedure
      (Visibility Profile Selection Contract §3);
(ii)  re-admission: re-run the canonical fold on the referenced AFrame and
      Pattern, under the result and uniqueness premises of Lifting Termination and Decidability §2, and check that the
      result is typed-admission-equivalent to the referenced (K,KLedger);
(iii) profile identity: VProfileRef(P_R) of the referenced RFrame equals
      AFrame.VisibilityProfileBinding.ref;
(iv)  realization: re-run canonical realization on (K,KLedger;RFrame) and check
      typed FlowGraph isomorphism with the referenced (F,RF)
      (Canonical Realization Uniqueness);
(v)   CarriageChecked(F,P_R) on the referenced F.
```

For a `FinStat` profile, require the step (ii) hypotheses and effective replay of every reached verdict from retained fixed inputs, including the snapshot. A snapshot alone is not a replay algorithm. Under these conditions and effective remaining checks each step is finite. Replay issues no new Gate query, external
observation or oracle call. Step (ii) is the only source-supported route from the certificate to the
frame that produced `(K,KLedger)`; the admitted result carries no profile
coordinate of its own (Complete Admission Frame §1.1). The binding is exact
modulo Typed Admission Equivalence.

**Certificate-indexed reading.** One raw `X` may be pipeline-derived under two
certificates naming different profiles when its `F` carries no item and no
committed field is `P`-typed. Every statement that reads a `P`-typed fact of a
pipeline-derived `X` is indexed by its certificate, `PipelineDerived(X;c)`, and
never by `X` alone.

The raw semantic executor tuple `X=(F,Sigma_0,Theta,Phi_fail)` remains unchanged. When a result is asserted to be **pipeline-derived**, its assembly provenance includes this fixed certificate; write `PipelineDerived(X;RTypingCert)`. A raw `X` by itself does not prove which visibility profile, if any, typed its F. This is neither a mutable coordinate of `Sigma_E` nor a claim to a general certified transport between distinct profiles.

### 2.1 Pipeline execution assembly input

A **pipeline execution assembly input** fixes one explicit R-to-E handoff:

```text
EAIn = (
  AFrame,
  K,
  KLedger,
  F,
  RF,
  RTypingCert,
  Sigma_0,
  Agree_adm,
  Capsule,
  AtomicClosure,
  Phi_fail
).
```

It is valid only when:

```text
AFrame is the Complete Admission Frame under which (K,KLedger) was retained, including its immutable `VisibilityProfileBinding`;
RTypingCert validates against that exact AFrame, the selected `P_K`, RFrame[P_R] with P_R=P_K, the actual F and RF, and the exact source/kind carriage checks;
KLedger is coherent;
(F,RF) is the realization-sound Layer R result of that retained K result;
Agree_adm is the **admission agreement certificate**. It certifies that every
  committed coordinate permitted to affect Layer K
  is exactly the corresponding coordinate of AFrame.Sigma_committed and that no
  current-episode K/R plan is inserted into Sigma_0 as committed fact; any
  additional Sigma_0 coordinate is explicitly admission-erased, non-authoritative,
  and cannot change resource liveness/ownership, capability supply/use state,
  evidence support, policy interpretation, or the fixed Gate verdict interface;
Capsule(q) is one finite exact group-local execution capsule for every executable
  group q;
AtomicClosure(q) is a valid atomic closed commit contract in the sense of §2.3 for
  every Atomic executable group q, and is empty for every other group; for a
  Boundary Transaction group q_b it is exactly the closure of the by-value
  ABSemContract(b) over BCap_E(b);
Phi_fail is fixed and satisfies Failure Propagation Contract.
```

Every clause above is a validity condition on `EAIn` itself. In particular the
`AtomicClosure` clause is not a downstream remark: an assembly input whose atomic
closure contract fails any §2.3 condition is not a valid `EAIn`, and by §2.5 the
resulting execution problem is therefore not pipeline-derived.

`Sigma_0` may contain committed execution-only semantic coordinates that Layer K
did not inspect only under the `Agree_adm` separation above. The occurrence
content coordinate `Σ_C` is one of them. Any such coordinate
may affect a group outcome only when that read is explicitly named by the group's
closed `Theta(q)`. Private payload values and fixed execution-only inputs belong
in `Capsule(q)`, not in the admission projection merely because Layer E needs
them.

### 2.2 Group execution capsules

For an ordinary Action group with origin `tau`, `Capsule(q)` contains exactly the
bound private input contents, immutable declared parameters, and values supplied
through the ActionSpec's declared `ExecIn_a` family, together with exact typed
predecessor or historical references already represented by the admitted and
realized contract.

The bound private input content of a committed slot `x` is
`Σ_C(β_in(x))` ([Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md) §1.1). For a prospective
slot ([ActionSpec Semantic Contract](actionspec-semantic-contract.md) §5.1), `Capsule(q)` holds the exact
typed predecessor reference `(τ_p, y, ρ)` instead. That reference is resolved
to `Σ_C(ρ)` against committed state at the group's attempt, after readiness
([Ready Commit Group](ready-commit-group.md) §4). No future value is fixed at assembly, and no
source is selected at run time. The producer-to-consumer value binding is
subject to the representation-compatibility clause of [Execution-Closed Realized Problem](execution-closed-realized-problem.md)
§2. `Sem_a` may read no value outside that capsule and the fixed reads named in
`Theta(q)`. A capsule is not an authority context: a capability-shaped value,
identifier, proof, observation, or provenance item inside it cannot satisfy or
replace the capability footprint already selected by Layer K.

For an Atomic Boundary Transaction group with origin `BoundaryTxnPlanId b`,
write the exact group capsule as:

```text
BCap_E(b) = Capsule(q_b).
```

It may additionally contain the exact manifest/carrier values, contained
ordinary capsules, and fixed boundary-level execution inputs required by the
atomic contract. It may not contain an undeclared Gate re-query, scheduler
state, mutable ambient service result, or a successful effect that has not
committed.

### 2.3 Ordinary and atomic contract closure

For an ordinary group, assembly closes the exact admitted `OccContract(τ)`, its
complete realization footprint, `Sem_a`, and `Capsule(q)` into one `Theta(q)`.
The ActionSpec's `Rep_a` / `Nat_a` or quotient-native declaration supplies the
representation-closure obligation.

For an Atomic Boundary Transaction group `q_b` with origin
`BoundaryTxnPlanId b`, the exact static semantic source is the by-value
[Atomic Boundary Semantic Contract](atomic-boundary-semantic-contract.md) fixed for `b`, and:

```text
AtomicClosure(q_b)
  =
CloseBoundaryContract(
  ABSemContract(b),
  BCap_E(b)
  )
```

up to the exact declared boundary-contract representation equivalence.

The resulting `AtomicClosure(q_b)` is one **atomic closed commit contract** fixed
before Layer E begins. It is valid only when it:

```text
has exactly the Boundary Transaction plan and its contained Action occurrences
  as semantic origins;
reads only Sigma_0 coordinates, predecessor effects, and Capsule(q) fields named
  by the fixed contract;
uses the already-fixed Gate verdict and never re-queries the evaluator;
has one deterministic finite Success/DeclaredFailure result semantics;
for every possible DeclaredFailure outcome, fixes the complete atomic
  failure-source family: the contained ordinary occurrences whose private
  evaluation produced DeclaredFailure(c), with each exact (τ,c), together with
  any transaction-native declared failure sources;
fixes, for every declared Atomic failure class, one complete source-preserving
  atomic failure claim finalization satisfying §2.3.1 before Layer E begins;
on Success publishes exactly the complete all-or-none Boundary Transaction
  envelope and no undeclared effect;
on DeclaredFailure publishes none of the transaction's successful envelope;
preserves the exact failure class and every declared result role under its
  declared representation equivalence;
is representation-natural or quotient-native in the sense of
  Semantic Representation Naturality;
introduces no authority source, dependency, carrier, fresh identity, or
  publication absent from the admitted/realized problem.
```

For a Gate `Deliver` publication, this last validity condition reads the
unique `GateDeliveryIdClaim_b(s)` retained with the exact admitted/realized
Boundary Transaction (`Boundary Transaction Envelope` §8.2). A fresh
`DeliveryId` may be published only from that represented typed name supply,
under the fixed `GDRoleKey(b,s)` event template; no Layer E-only allocation
entitlement is available. This clarification does not reserve a committed
identity at K or turn an uncommitted name claim into an E success.

**Represented identity sources.** The last validity
condition is read strictly for every semantic identity that an Atomic group
publishes on Success, not only for a Gate delivery. Each such identity is
either the supplied value of one retained typed fresh claim or plan-reserved
name of the admitted/realized problem, consumed by exactly one fixed success
role, or structurally fixed by admitted declarations (for example
`AuxRef(τ,z)`, a revision `(r,k+1)`, a support-anchor reference). A declared
allocation policy that fixes only the method of a later choice is not such a
source. Event identities `(q,RoleKey)` are structural and are not published
semantic identities in this sense. The represented families are:

```text
Gate-native        GateProspectiveIds(b)    (Boundary Transaction Envelope §10.4)
contained Action   planned outputs β_out^plan, reserved output capabilities
                   AuthOut^plan_τ(m), projection identities ProjObsIdPlan_τ(π)
                   (Action Occurrence §§5–6)
```

See [Action Occurrence](action-occurrence.md).

The DeliveryId of each contained local delivery is supplied by its retained
LocalDeliveryIdClaim of [Action Occurrence](action-occurrence.md), carried in the Atomic footprint
and consumed only by its LDRoleKey on Success. Direct failure and blocked
noncommit release it. For each direct `CapabilityPlan_b` derivation or attenuation output position
`(s,k,i)`, its fresh `CapId` is the supplied value of the retained typed
`GateCapOutClaim_b(s,k,i)` ([Boundary Transaction Envelope](boundary-transaction-envelope.md) §§7, 10.4),
consumed solely by `BoundaryDARoleKey(b,s,k,i)` ([Commit Contract Event Schema](commit-contract-event-schema.md) §§2.1, 3.0). A fresh-name claim supplies identity, not the
capacity-source witness of Boundary Transfer Contract §11 or the envelope's global source-injectivity proof;
both remain independently required for a valid Atomic closure. No Layer E
allocation policy substitutes for this exact retained source.

#### 2.3.1 Source-preserving atomic direct-failure coherence

For one Atomic `DeclaredFailure(C)` outcome, let its **atomic failure-source family**
contain every exact contained source `(τ,c)` for which the contained private
evaluation produced `DeclaredFailure(c)`, plus the fixed transaction-native
failure sources used by the Atomic contract. The family is complete for that
Atomic evaluation; runtime discovery order may not select a smaller "first
failure" family.

The Atomic outcome's **source-preserving atomic failure claim finalization** is lawful
only when all of the following hold:

```text
1. every staged claim in the Atomic group's staged-claim footprint receives
   exactly one terminal finalization;

2. for every contained failure source (τ,c), every authority reservation owned
   by τ follows exactly FailAuthRule_τ(c); Atomic enclosure may not rewrite a
   contained Spend as Release or a contained Release as Spend;

3. for every contained occurrence τ that is not a contained declared-failure
   source of this Atomic outcome, every still-outstanding authority reservation
   owned by τ is released, because τ obtained no committed Success or
   DeclaredFailure outcome of its own;

4. authority reservations owned by the Gate / Boundary Transaction rather than
   by a contained ordinary occurrence follow the fixed transaction-native failure authority rule of
   the Atomic failure class;

5. still-outstanding ownable capability-transfer claims, resource claims, and
   fresh-name claims are released; no carrier relocation, resource lifecycle
   effect, fresh publication, or other successful-shaped transaction effect is
   produced by the failure claim finalization;

6. two distinct complete atomic failure-source families may resolve to the same
   Atomic failure class only when they induce the same complete staged-claim
   finalization. If they induce different finalizations, the Atomic contract must
   distinguish the failure classes (or otherwise refine the declared class) so
   that the finalization remains class-determinate;

7. no executor, scheduler, representation transport, or failure-discovery order
   chooses or changes any of these finalizations after the Atomic closure contract
   is fixed.
```

Thus an Atomic Boundary Transaction is a group-level failure resolver and
all-or-none publication barrier over preserved contained semantics. Atomic
enclosure does not grant authority to reinterpret a contained ActionSpec's
failure-class authority accounting.

Current Theory does not claim that every possible private Boundary Transaction
implementation automatically supplies such a closure contract. A deployment
that cannot supply it has not produced a pipeline-derived Layer E problem.

### 2.4 Staged-claim finalizations

Every assembled `Theta(q)` carries the exact **staged-claim footprint** inherited
from the retained ledger and realization, including authority reservations,
ownable capability transfer claims, resource claims, and fresh-name claims that
belong to `q`. It fixes three typed finalization families:

```text
SuccessClaimFinalization(q):
  the exact successful claim finalization already declared by the admitted contract;

FailureClaimFinalization(q,c):
  for an ordinary Action group with origin tau, the unique direct-failure
  claim finalization whose authority component is exactly `FailAuthRule_τ(c)` on its authority reservations,
  together with release of every other still-outstanding ordinary staged claim
  whose successful effect did not commit;

  for an Atomic Boundary Transaction group, the complete source-preserving
  direct-failure claim finalization fixed by its valid `AtomicClosure(q)` under §2.3.1
  before Layer E begins;

BlockedNoncommitClaimFinalization(q):
  release every still-outstanding staged claim owned by q without publishing a
  successful effect, spending authority, moving an ownable carrier, or publishing
  a fresh identity.
```

The ordinary direct-failure claim finalization is not an assembly-selected choice.
`OccContract(τ)` already fixes the selected requirement-slot assignment and the
instantiated `FailAuthRule_τ`; assembly merely closes that admitted obligation
into `Theta(q)`. The Atomic case changes group-level failure resolution and
publication granularity, not contained Action semantics: its complete
source-preserving direct-failure staged-claim finalization is one validity
condition of the fixed `AtomicClosure(q)` and must satisfy §2.3.1.

The blocked-noncommit claim finalization is a noncommit cleanup of staging exclusivity, not a
primary semantic effect.

### 2.4.1 E-finalizable staged-claim belonging (FB-BELONG-FORM)

For the fixed input `EAIn`, the retained `KLedger` gives each outstanding staged
claim its exact inducing admitted contract, plan, structural key and typed
supplied value, where applicable ([Staged Admission Ledger](staged-admission-ledger.md) §1.1). Layer R
maps every admitted execution-producing origin to its one executable commit
group. A contained Action's source remains its own `ActionContract(τ)`, while
its **finalizing group** is the enclosing Atomic `q_b`, not a second child
commit group ([Realization Commit Groups](realization-commit-groups.md) §§2–4).

**FB-BELONG-FORM.** For each admitted staged claim `c` whose terminal
finalization is an E-layer disposition, form the following *derived* assignment
before `Theta` assembly:

```text
inducing_plan(c)   the one exact retained ledger/plan origin of c;
finalizing_group(c) = the executable group owning that origin's
                      declared publication, use or disposition;
footprint(q)      = { c | finalizing_group(c) = q };
```

When the same resource-use claim is attributed to both a Gate root and one
contained Action by the authorized transaction-input route, ledger coherence
identifies it as **one semantic claim** and one `footprint(q_b)` member; it is
not duplicated by two origin paths. A planned resource claim belongs to its
consumer's group; its producer's prospective output publication belongs to the
producer's group. Being mentioned in a dependency, capsule or observation is
not sufficient for claim belonging.

**GE-BELONG (Gate evaluation origins).** A staged claim whose inducing origin is
the retained `GateEvalContract(ε̂)`, namely a Gate authority reservation or an
ownable capability transfer claim of the prepared transfer binding, has
`finalizing_group(c) = q_b`, where `b` is the one retained plan with
`BTxnPlan(b).GateEvaluationRef = ε̂` ([Boundary Transaction Envelope](boundary-transaction-envelope.md) §§4, 17).
The plan is unique because a successful Gate admission constructs exactly one
envelope for its accepted evaluation (Canonical Lifting Fold §7.5). The
evaluation contract is not itself a commit group, and a refused or discarded
evaluation has no retained plan and contributes no claim to `EAIn`. The issued
query identity of that evaluation is excluded by FB-ROOT below.

For an **E-publication supply** `c`, the intended publisher is determined more
precisely. Its exact retained plan fixes one prospective typed value and one
success-publication role; Layer R fixes that role's executable group. Define the
*E-publication supply assignment* (a partial, typed function on the retained
claim family):

```text
PubTarget(c) = (q, ρ, T, supplied_value(c))
  where ρ is the role key that its source owner forms from the plan
        index of c (for example GXRoleKey(b) from b),
  q is the Layer R group of the origin of c,
  and ρ is the unique publisher of type T for c.

finalizing_group(c) = q;
```

That `EventSchema(q)` contains `ρ` as a Success role is an assembly validity
condition (§2.5), not an input of the assignment.
This is formed from the **independently fixed** admitted plan, role template and
R commit-group assignment, not by looking for a claim already placed in
`Theta`, inspecting a future EventStore or selecting a role at Layer E. A
missing producer, multiply supplied value, wrong sort, cross-group second
consumer, or mismatch between the retained source, realized group, template and
claim makes `EAIn` invalid. It cannot be corrected by minting a name or leaving
the group indefinitely not-Ready.

The currently source-owned assignments include:

```text
BoundaryTxnPlan(b), q_b:
  CrossingNameClaim(χ^plan)                    -> GXRoleKey(b)
  GateRecordObsIdClaim_b(j)                    -> StructuralRecordRoleKey(b,j)
  GateAttestationObsIdPlan(b,j)                -> StructuralRecordRoleKey(b,j)
  GateDeliveryIdClaim_b(s)                     -> GDRoleKey(b,s)
  GateCapOutClaim_b(s,k,i)                     -> BoundaryDARoleKey(b,s,k,i)

ActionContract(τ), group q(τ) (Independent or contained Atomic):
  ProjObsIdPlan_τ(π)                           -> PORoleKey(τ,π)
  AuthOut^plan_τ(m)[j]                          -> DARoleKey(τ,m,j)
  LocalDeliveryIdClaim_τ(π,δ)                  -> LDRoleKey(τ,π,δ)
```

These lines identify source-owned publishing templates, including the
boundary output role ([Boundary Transaction Envelope](boundary-transaction-envelope.md) §§7, 10.4;
[Commit Contract Event Schema](commit-contract-event-schema.md) §3.0), alongside the other families
([Boundary Transaction Envelope](boundary-transaction-envelope.md) §§3, 8.2, 10.3–10.4;
[Action Occurrence](action-occurrence.md) §5 and its local-delivery claim; [Commit Contract Event Schema](commit-contract-event-schema.md) §§3, 3.1, 3.2, 5.1).
They do **not** exhaust all resource, authority or ordinary publication forms.
A planned fresh `ResourceId` or other identity with an independently owned
source must likewise have its exact existing publishing contract and one
finalizing group; this paragraph does not fabricate an additional Commit Contract Event Schema role.

The boundary output rule closes the represented-source assignment for a *statically formed*
direct `CapabilityPlan_b` derivation or attenuation output `CapId`, conditional
on valid admission, complete Boundary Transfer Contract §11 source evidence, BGSI, a matching value-bearing
success template, and unique staged-claim finalization. It does not alone
establish a valid `EAIn` or a nonempty successful construction. The ordinary
local-delivery `DeliveryId` is already represented: §2.3 sources it from its
retained `LocalDeliveryIdClaim`, consumed only by `LDRoleKey` (row above;
[Commit Contract Event Schema](commit-contract-event-schema.md) §3). Any other would-be publication lacking the demanded retained source and fixed
publisher still makes valid `EAIn`/`PipelineDerived` **not established**.
The earlier W1Scope proof remains confined to its explicitly stated scope.

**No-orphan and no-double-assignment.** Every E-finalizable staged claim
induced by an admitted origin in `EAIn` occurs in exactly one `footprint(q)`;
no `footprint(q)` contains an uninduced or already-finalized E-publication
claim. Every E-publication supply has exactly one `PubTarget`, the corresponding
one success role and exactly one typed supplied value; every success publication
requiring such a supply has that same source. Footprints of distinct groups
are disjoint. This strengthens *assembly agreement*, not the semantics of the
K-level ledger or the current namespace policy. Claims of other sorts retain
their already-owned use and failure/disposition rules.

**FB-ROOT (scope exclusion).** The issued K-level `GateEvaluationId` and exact
`GateEvaluationRef`, the retained `BoundaryTxnPlanId b`, and structural
`GateKey`, declaration, transfer-slot, `RecordPlanRef`, `RoleKey` and
`(q,RoleKey)` designations are **not E-publication supplies** merely because
success content may cite them. In particular, a Gate evaluation's issued name
is not consumed, published or released by any later `Theta(q_b)` finalization.
Its issue-history and nonreuse rule belong to the K query/evaluation owner
(Parallel Query Evaluation Schedule §4.2), including when the Gate later Refuses,
Aborts or the Atomic group fails. K-level claim cleanup may remove provisional
unpublished names without erasing an issued query identity. This exclusion
does not assert that structural roots never required their own *K-level*
formation or namespace allocation.

### 2.4.2 Publication-supply finalization coherence

For every `c` with `PubTarget(c)=(q,ρ,T,v)`, the fixed
`SuccessClaimFinalization(q)` consumes that source **if and only if** the
corresponding Success event role publishes identity `v` of sort `T` in the
complete successful bundle. Consumption is a single finalization of the supply,
not an additional primary effect. On `DeclaredFailure` or
`BlockedNoncommit`, no successful identity is published from `c`; its
still-outstanding E-publication claim follows the exact release finalization
owned by `Theta(q)`. In particular, a failed transaction may leave a recorded
K evaluation occurrence while publishing no crossing, record or delivery.

The designated publisher is a plan-fixed template role even before the group
succeeds; **designation does not consume a claim**. No role of another group
may consume this supply, even if it cites its future identity as an admissible
dependency. See Commit Contract Event Schema §2.2 for the publishing rule `RM-PUB`.

In current Core every E-publication supply has a Success-role consumer. A
declared failure may contribute bounded failure observations or deliveries
explicitly included by its failure contract (Visibility Snapshot §4), but no
failure-outcome identity supply is represented in the current corpus. A future
family of that kind would need an outcome-indexed consumer here and in Commit Contract Event Schema
`RM-PUB`.

### 2.4.3 First-scope publication footprint (W1-FOOT; relative instance)

Suppose `W1Scope(b)` of Commit Contract Event Schema §3.3 holds, and the
retained first-scope plan has exactly one non-attestation structural-record
member `j` and one `Deliver` slot `s`, with its source
`BoundaryRecord(RecordPlanRef(b,j))`. Under a valid `EAIn` and the source-owner
clauses above:

```text
footprint(q_b).authority_reservations       = ∅
footprint(q_b).capability_transfer_claims   = ∅
footprint(q_b).resource_claims              = ∅
footprint(q_b).planned_resource_claims      = ∅
footprint(q_b).E_publication_supplies       = {
  CrossingNameClaim(χ^plan),
  GateRecordObsIdClaim_b(j),
  GateDeliveryIdClaim_b(s)
}
PubTarget = {χ^plan -> GXRoleKey(b),
             GateRecordObsIdClaim_b(j) -> StructuralRecordRoleKey(b,j),
             GateDeliveryIdClaim_b(s) -> GDRoleKey(b,s)}
```

The Gate's already-issued query name and the plan identity `b` are not fourth
and fifth E supplies. Its source-evaluation and outcome history are preserved
by their separate K owners. The three supplies are outstanding in
`Start_E(X)` and have exactly the fixed success, direct-failure (where declared)
and blocked-noncommit finalizations of §2.4. They are neither committed records
nor an `AtomicClosure` outcome check.

The equality is **conditional** on the entire selected first-scope contract,
not a claim that every Gate or every `Gate(g,Empty)` has three supplies. For
arbitrary `W1Scope` with `m` non-attestation record members and `n` Deliver
slots, the same source rules give `1+m+n` E-publication supplies, provided no
other source-owned publication family is demanded. Neither this counting
lemma nor claim belonging proves the existence of a valid `EAIn`, constant
BoundarySuccess, Source/Visibility correctness, or the record-content clauses.

### 2.5 Assembly

For one valid `EAIn`, define the **pipeline execution-problem assembly**:

```text
Assemble_E(EAIn)
  =
X = (F, Sigma_0, Theta, Phi_fail),
```

where `Theta` is obtained by the ordinary/atomic closure rules above and the
fixed finalization families are attached groupwise. Assembly itself commits no
semantic effect and performs no Gate query.

`X` is **pipeline-derived under the certificate `c`**, written
`PipelineDerived(X;c)`, exactly when there exists one valid `EAIn` with
`EAIn.RTypingCert = c` such that:

```text
X = Assemble_E(EAIn).
```

For fixed `EAIn`, assembly is functional. In particular, an ordinary group's
direct-failure claim finalization is already determined by its retained occurrence
contract and therefore introduces no extra assembly degree of freedom. Changing
`Sigma_0`, a private capsule, an Atomic closure contract, the admitted ActionSpec
or occurrence contract, or `Phi_fail` changes the execution problem rather than
constituting executor-strategy variation. Current Theory makes no stronger
cross-assembly canonicity claim here.

## 3. Commit-contract completeness

For each executable group `q`, `Theta(q)` fixes:

```text
semantic origins
resource and authority read/write footprints
capability disposition
successful primary-effect envelope
successful non-primary publication obligations, including admitted auxiliary-record plans and payload roles
declared failure outcomes
fresh-name and identity-publication policy
commit-contract event schema
internal causal order
carrier and delivery obligations
staged-claim footprint
success, direct-failure, and blocked-noncommit staged-claim finalizations
```

No executor may add a semantic dependency or successful structural publication
not represented in `F`, and may not add any semantic input, successful effect,
or failure class not declared by the fixed `Theta(q)`. Private failure classes
inside an Atomic closure are therefore lawful only when they are fixed in
`Theta(q)` before Layer E begins; they need not be separate FlowGraph nodes.

## 4. Raw well-formedness

A raw problem is well formed when:

```text
F satisfies FlowGraph Well-Formedness, including quotient acyclicity;
Sigma_0 is type-correct for every declared input;
Theta is total on executable groups and agrees with their commit groups;
every dependency named by Theta is represented in F_cg;
success and failure envelopes preserve ownership, linearity, and conservation;
fresh publications respect the staged typed claims inherited from admission;
every staged claim in Theta is owned by exactly one executable group and has fixed
  success, direct-failure, and blocked-noncommit claim finalizations;
for pipeline-derived inputs, every E-finalizable staged claim has the exact
  unique group belonging of §2.4.1, and every E-publication supply has one
  source-owned PubTarget agreeing with its EventSchema and retained ledger;
no K-issued evaluation identity or structural plan root is silently added as
  an E publication/disposition claim;
Phi_fail is fixed and satisfies Failure Propagation Contract;
all event bundles satisfy Commit Contract Event Schema.
```

These clauses reject malformed semantic contracts, but do not yet assert that
all quotient-incomparable groups are independent or that every minimally
unobstructed Pending group is Ready. Those are the separate, non-circular
conditions of [Execution Completeness Conditions](execution-completeness-conditions.md).

## 5. Layer boundary

A Realized Execution Problem is not an execution trace and commits nothing by
its existence. Layer E may execute only an execution-prepared, execution-closed
problem. Hand-built raw problems remain useful for countermodels, but the
canonicity theorems quantify only over the stronger downstream scope.

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Atomic Boundary Semantic Contract](atomic-boundary-semantic-contract.md) · [Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Commit Contract Event Schema](commit-contract-event-schema.md) · [Commit Group Quotient](commit-group-quotient.md) · [Complete Admission Frame](complete-admission-frame.md) · [Execution Theory Boundary](execution-theory-boundary.md) · [Failure Propagation Contract](failure-propagation-contract.md) · [FlowGraph Well-Formedness](flowgraph-well-formedness.md) · [Layer R Realization Contract](layer-r-realization-contract.md) · [Realization Footprint](realization-footprint.md) · [Realization Soundness](realization-soundness.md) · [Reference Realization Existence](reference-realization-existence.md) · [Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md) · [Semantic Representation Naturality](semantic-representation-naturality.md) · [Staged Admission Ledger](staged-admission-ledger.md) · [Visibility Profile Selection Contract](visibility-profile-selection-contract.md)

**Used as a prerequisite by**

[Aggregate Generator Projection](aggregate-generator-projection.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [ETC-Valid Executor](etc-valid-executor.md) · [Execution Completeness Conditions](execution-completeness-conditions.md) · [Execution Footprint and Independence](execution-footprint-and-independence.md) · [Execution-Closed Realized Problem](execution-closed-realized-problem.md) · [Failure Closure Determinacy](failure-closure-determinacy.md) · [Fair Termination for Total Problems](fair-termination-for-total-problems.md) · [Independent Commit Commutation](independent-commit-commutation.md) · [Layer E Carriage-Support Handoff](layer-e-carriage-support-handoff.md) · [Layer E Fresh-Identity Support Stability](layer-e-fresh-identity-support-stability.md) · [Layer E Typed-Renaming Transition Equivariance](layer-e-typed-renaming-transition-equivariance.md) · [Pipeline Execution Preparedness](pipeline-execution-preparedness.md) · [Pipeline Independence Completeness](pipeline-independence-completeness.md) · [Pipeline Readiness Completeness](pipeline-readiness-completeness.md) · [Prospective Binding Execution Adequacy](prospective-binding-execution-adequacy.md) · [Ready Commit Group](ready-commit-group.md) · [Routing Reification](routing-reification.md) · [Semantic Commit Step](semantic-commit-step.md) · [Semantic Executor State](semantic-executor-state.md) · [Typed Semantic Executor State Equivalence](typed-semantic-executor-state-equivalence.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
