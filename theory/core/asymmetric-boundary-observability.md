[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Asymmetric Boundary Observability

## 1. Definition

For committed Gate crossing `χ` under Gate instance `g` and lawful visibility
interpretation `P`, the Gate schema and Boundary Transaction may declare distinct
side views:

```text
View⁻_P(χ,g):
  presenting-side boundary view

View⁺_P(χ,g):
  receiving-side boundary view.
```

The concrete schemas are chosen from the profile's lawful boundary-record and
observation vocabulary. ETC does not require one universal record tuple.

Here **shared crossing fact** means the single committed crossing `χ` to which any declared side views refer. It does not require both views to exist, to be available, or to expose a common identifier. The optional shared content of §3 is a separate question.

## 2. Side availability

A side view becomes available only through one profile-valid introduction:

```text
a committed side-local boundary-record / Observation Artifact production selected by one fixed Base declaration whose exact source/declaration pair is interpreted as Base by the lawful profile;

or

a committed Typed Delivery to the side locus.
```

The existence of `χ`, the crossing's trace event, or incidence to the boundary
realization does not automatically place either view in an observable slice.

## 3. Shared core

The two views may share a bounded semantic core such as:

```text
GateKey
GateCrossingId
committed crossing outcome
endpoint role
a bounded manifest or record reference
```

The exact shared core is schema-relative.

Shared referents do not require equal view representations, equal
classifications, or symmetric payloads.

## 4. Asymmetry

The presenting view need not reveal:

```text
receiving continuation structure
receiving capability assignment
private receiving-side payloads
```

The receiving view need not reveal:

```text
presenting capability assignment
hidden witness material
private presenting topology
```

Thus:

```text
View⁻_P(χ,g) ≄_P View⁺_P(χ,g)
```

is permitted and often expected.

## 5. Obligation and witness bounds

Neither side receives the obligation body merely by observing the crossing.

Neither side receives hidden witness material merely because a positive bounded
verdict supported the crossing.

Any richer view requires a separately committed Observation Artifact,
projection, or delivery whose schema names that content.

## 6. Third-party view

A third party receives no crossing view unless one of the following is declared,
committed, and made available under the selected profile:

```text
a portable Gate attestation
a delivered bounded boundary record
a classified projection about the crossing
```

Graph reachability and trace visibility are insufficient.

## 7. Co-availability is not shared ownership

Both sides may receive bounded views of the same crossing without jointly owning
any transferred resource or capability.

Carrier ownership, possession, authority, and linearity follow the Boundary
Transaction's separate carrier effects.

The profile may introduce exact views from a committed carrier presentation, but
it may not replace the carrier effect with an information-delivery claim.

## 8. Failed evaluation

A non-successful Gate evaluation may produce a bounded evaluation record when its
schema declares and commits one.

It yields no crossing view containing a semantic `GateCrossingId` because no
Successful Gate Crossing exists.

---

**Declared prerequisites**

[Bounded Boundary Record](bounded-boundary-record.md) · [Gate Attestation](gate-attestation.md) · [Gate Obligation Opacity](gate-obligation-opacity.md) · [Local View Availability](local-view-availability.md) · [Typed Delivery](typed-delivery.md) · [Witness Boundary Minimality](witness-boundary-minimality.md)

**Used as a prerequisite by**

[Boundary View Boundedness](boundary-view-boundedness.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
