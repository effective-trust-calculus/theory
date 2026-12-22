[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Presentable Semantic Carrier

## 1. Carrier ontology

A **presentable semantic carrier** is one concrete ETC object supplied at a local
or boundary presentation interface.

Every presentable carrier has exactly one of the following theory-level kinds:

```text
ResourceCarrier(ρ)
CapabilityCarrier(κ)
ObservationCarrier(o)
```

This classification concerns the concrete semantic object, not the view that an
interface permits a locus to inspect.

## 2. Presentation outcome

A presentation interface returns one of:

```text
Present(c)
NoDisclosure
```

where `c` is a presentable semantic carrier.

`NoDisclosure` is an outcome, not a fourth artifact kind. It has no hidden
payload that can later be inspected.

## 3. Resource carrier

```text
ResourceCarrier(ρ)
```

presents one resource occurrence or one declared resource-role handle under
resource, ownership, lifecycle, and authority discipline.

Presentation does not itself:

```text
transfer ownership
reveal content
create a content projection
authorize use
```

## 4. Capability carrier

```text
CapabilityCarrier(κ)
```

presents one capability token under linear-use and authority-provenance
discipline.

A bounded view *about* a capability is normally carried by an ObservationCarrier,
not by silently exposing the capability token.

Presentation does not duplicate, spend, relocate, or derive the token.

## 5. Observation carrier

```text
ObservationCarrier(o)
```

presents one Observation Artifact.

The artifact may play a structural-record, projection, bounded-boundary-record,
attestation, declared-fact, or other lawful observation role.

An observation concerning a resource or capability does not become that resource
or capability.

## 6. Profile-relative presentation relation

For visibility interpretation `P`, interface `i`, carrier `c`, and semantic view
`v`, write:

```text
Presents_P(i,c,v)
```

when presenting `c` at `i` is permitted to introduce exactly view `v` as a Base
availability fact at the receiving locus.

The relation is explicit and finite for one snapshot.

Possession or presentation of `c` does not imply every view associated with its
referent.

## 7. Presentation roles

The following describe roles, schemas, or encodings rather than additional
carrier kinds:

```text
projection
proof-like artifact
attestation
handle
opaque output
declared external fact
serialized record
manifest item
```

For example:

```text
projection artifact
  -> ObservationCarrier

opaque resource handle
  -> ResourceCarrier or ObservationCarrier,
     according to its declared semantics

proof-like boundary artifact
  -> ObservationCarrier
```

Canonical rule:

```text
role does not determine ontological kind
```

The contract must state both.

## 8. Possession is not admissibility

Possessing or receiving a carrier does not imply permission to use it.

Resource and capability use remain governed by their authority, ownership,
lifecycle, and linearity rules. Observation carriers may provide evidence or
information, but do not authorize action merely by existing.

## 9. Carrier transfer is not view delivery

A Boundary Transaction may relocate or transfer a ResourceCarrier or
CapabilityCarrier as a primary semantic effect.

That carrier effect is not reduced to information availability.

A committed possession/presentation fact may supply a profile-neutral
carrier-presentation source for separate downstream Base construction. `Presents_P`
constrains which view that presentation can lawfully mean; it does not independently
publish or own a Base fact. The profile may not infer undeclared views or replace the
carrier's ownership and authority semantics with a delivery record.

---

**Declared prerequisites**

[Capability Token](capability-token.md) · [Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md) · [Semantic View and Disclosure Class](semantic-view-and-disclosure-class.md)

**Used as a prerequisite by**

[Abstract Visibility Interpretation](abstract-visibility-interpretation.md) · [Declared Episode Carry](declared-episode-carry.md) · [Observation Artifact](observation-artifact.md) · [Staged Carry Disclosure Boundedness](staged-carry-disclosure-boundedness.md) · [Typed Delivery](typed-delivery.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
