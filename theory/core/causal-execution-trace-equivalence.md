[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Causal Execution Trace Equivalence

## 1. Definition

For traces `T1` and `T2` over the same realized execution problem `X`, write:

```text
T1 ~=_exec T2
```

when there exists one compatible many-sorted isomorphism between their event and
fresh-identifier families satisfying every clause below.

## 2. Fixed structure

The isomorphism fixes:

```text
pre-existing ResourceIds and CapabilityIds
CommitGroupIds
ActionOccurrenceIds
BoundaryTxnPlanIds
Pattern structural positions
GateKeys and admitted GateEvaluationRefs
```

Fresh identities may be renamed only within their proper sorts.

## 3. Event preservation

The bijection preserves:

```text
event kind
producing or explaining commit group
admitted origin
locus support
primary and auxiliary role
failure class and source-indexed blocking-record role
exact carrier-view role
event source class E_Theta or E_block (Semantic Execution Trace §1)
for each E_Theta event, committed output family Out(e), object by object,
  under the same correspondence; for E_block the Out(e) interface is empty
  and the exact positive BlockRecord is preserved by §8
```

## 4. Causal order

For all events `e,e'`:

```text
e prec_1 e'
iff
phi(e) prec_2 phi(e').
```

Different append or scheduler linearizations of independent events are ignored.

## 5. Resource and derivation preservation

The induced typed renaming preserves:

```text
resource identity policy
revision indices
V succession
D_res incidence and ActionOccurrence label
Borrow, Advance, and Retire disposition
ownership and locus outcome
```

## 6. Capability and authority preservation

It preserves:

```text
capability identity or permitted typed renaming
authority and scope
reservation assignment
discharge, release, relocation, and derivation disposition
capability provenance
primary DA effects
```

## 7. Observation and boundary preservation

It preserves:

```text
projection artifact identity and classification
bounded boundary records and attestations
Observation Artifact production roles
carrier-presentation and profile-neutral Base-support source publication roles,
  including exact semantic event/source identity, admitted origin, locus support,
  and exact carrier/view role
Successful Gate Crossing structure and Disc
committed Carries instances
actual committed support anchors and their support-role incidence
DeliveryCommitments, each with its publishing role key, its contract reference
  and its own committed support anchor, and the fixed semantic support cores
  of those anchors
```

The support anchors and cores are preserved by the same typed event/fresh-name
correspondence as the rest of the trace. No support-presentation or
visibility-profile law is used to prove `~=_exec`, and no profile-relative
presentation equivalence may rematch one committed anchor to another. Observer-relative availability is derived later,
after a lawful profile is fixed. The trace equivalence does not carry `Avail` as
an independently scheduled event or display annotation.

## 8. Failure preservation

Failed and Blocked group partitions, failure classes, and the complete
source-indexed causal blocking-record incidence are preserved.

## 9. Equivalence relation

Typed identity gives reflexivity, inverse isomorphisms give symmetry, and
composition gives transitivity.

Thus `~=_exec` is an equivalence relation.


Two traces are not equivalent when one omits an ultimate failure source or chooses one of several incomparable sources as the unique cause.

## 10. Scoped-identity transport

For one fixed realized problem, execution correspondence fixes the admitted episode/evaluation incidence and every prospective crossing or Gate-attestation artifact identity supplied by that problem. Typed fresh renaming may vary raw spellings only through the many-sorted isomorphism witnessing `T1 ~=_exec T2`; it may not change which `GateEvaluationRef`, `GateAttestationPlanRef`, `GateAttestationObsIdPlan`, other `GateProspectiveIds(b)` member (Boundary Transaction Envelope §10.4), source record, or produced Gate Attestation an event realizes.

For a fixed problem, successful boundary traces publish the same reserved crossing identity and the same finite planned Gate-attestation artifact family. Event identity remains distinct from artifact identity.

---

**Declared prerequisites**

[Committed Carriage Support](committed-carriage-support.md) · [Episode Scope](episode-scope.md) · [Failure Propagation Contract](failure-propagation-contract.md) · [Semantic Execution Trace](semantic-execution-trace.md) · [Typed Admission Equivalence](typed-admission-equivalence.md) · [Typed FlowGraph Isomorphism](typed-flowgraph-isomorphism.md)

**Used as a prerequisite by**

[ETC-Valid Executor](etc-valid-executor.md) · [Execution Confluence](execution-confluence.md) · [Independent Commit Commutation](independent-commit-commutation.md) · [Layer E Typed-Renaming Transition Equivariance](layer-e-typed-renaming-transition-equivariance.md) · [Local Delivery Declaration Fiber](local-delivery-declaration-fiber.md) · [Visibility Base Source Exactness and Transport](visibility-base-source-exactness-and-transport.md) · [Visibility Snapshot Invariance](visibility-snapshot-invariance.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
