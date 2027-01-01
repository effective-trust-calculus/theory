[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)


# Realized Domain

## 1. Definition

A **realized domain** of well-formed FlowGraph `F` is one equivalence class of:

```text
~_int
```

from [Internal Semantic Projection](internal-semantic-projection.md).

Equivalently, it is one maximal weakly connected component of `F_int`.

Write:

```text
Dom_F(n)
```

for the domain containing ordinary node `n`.

## 2. Realization-relative object

A realized domain belongs to one FlowGraph.

Different admitted Patterns, episodes, or realizations may have different domain
families even when they use the same abstract locus names.

## 3. Domain and locus

Under current locality:

```text
D ⊆ nodes at one locus
```

but one locus may contain several domains.

A domain is not identified with:

```text
an account
an organization
a process
a machine
a capability context
an authority-topology open set
```

Those objects may correlate with a domain in an application. They are not its
formal definition.

Distinct realized domains are not thereby causally independent. `F_dep` may
contain an explicit non-carrying `ControlDependency` between ordinary control
frontiers in distinct domains, for example when `Sequence` orders children at
different loci. Such a dependency changes readiness/causal structure without
joining the domains in `F_int` and without becoming represented boundary
carriage.

## 4. Boundary nodes

BoundaryCommit nodes do not belong to ordinary realized domains. Boundary
record-plan support roles `rec_R(b,j)` and Gate-delivery support roles `sup_R(d)`
are likewise nonordinary and do not belong to realized domains; their two-locus
footprints record Boundary Transaction association/support rather than ordinary
internal connectivity or availability.

BoundaryCommit nodes have presenting and receiving interfaces into domains.

The side-local Gate evaluation support roles `eval_R^-(b)` and `eval_R^+(b)`
are ordinary singleton-locus nodes. Each belongs to the realized domain at its
locus that contains its incoming same-side `CapabilityAvailability` /
`AuthorityUse` incidences. Relative to a representation in which those Gate-side
incidences lay outside `F_int`, the domain family of a Gate-bearing realization
changes: the selected Gate capability interfaces of one side, which formerly had no
`F_int` incidence through the Gate evaluation, now lie in one component with
that side's evaluation support role. Because an Available token has at most one outstanding
reservation ([Linear Use Discipline](linear-use-discipline.md)) and fresh admission matches only
`Gamma^avail`, those interfaces are not shared with another occurrence's
authority use in the same realization, so no previously distinct Action domain is
joined through them.

For boundary transaction `b`, define where available:

```text
Dom⁻(b):
  the domain incident to its presenting interface

Dom⁺(b):
  the domain incident to its receiving interface
```

The two may be distinct. If they are the same component, the Gate still records a
declared boundary transaction, but it does not separate two realized domains in
that particular graph.

For a Relocate resource slot whose reference realization has both the Gate's
receiving and the Action's body-entry roles, those heads are distinct graph
roles. Sharing a transfer-slot reference does not merge their `E_int`
components, create an Internal edge, or imply committed receiving availability.
Any `Dom⁺(b)` membership follows the already-defined connectivity and boundary
interface conditions, not carrier-identity aliasing.

## 4.1 Prospective supply joins Action domains

A `PlannedResourceSupply` edge ([Canonical Realization](canonical-realization.md) §9.1) is Internal
with same-locus ordinary endpoints, so it lies in `E_int`. It joins the
producer's and consumer's components into one realized domain. This is the
first construction in which two ordinary Action occurrences share a realized
domain through an Internal edge.

The join is forced. A carrying edge between them that was neither Internal nor
Boundary would be a Gate-free `F_info` path between distinct realized domains,
contrary to [Gate-Mediated Path Factorization](gate-mediated-path-factorization.md). The join changes neither
commit groups nor the number of semantic commits. It creates no observer view,
availability or delivery. Any use of [Structural Separability](structural-separability.md) evaluates the
domain partition after supply edges are added.

## 4.2 Mandatory ordinary incidences

The keyed `CapabilityAvailability`, `AuthorityUse`, `EvidenceAvailability`,
`FailureSupportPlan` and `AuxiliaryPlan` edges of an ordinary Action Occurrence
([Realization Footprint](realization-footprint.md) §§2.2–2.3) are Internal with same-locus ordinary
endpoints inside one footprint, so they lie in `E_int`. Their effect on the
domain family is exact ([Ordinary Footprint Domain Connectivity](ordinary-footprint-domain-connectivity.md) part C):

- every evidence-use, failure-support and auxiliary-plan role node, and every
  interior node of a keyed path, joins `Dom_F(act_R(τ))`;
- the evidence, failure-support and auxiliary-plan kinds change no other domain relation;
- outside those nodes, the only merges join `Dom(act_R(τ))` with the domains
  of `τ`'s capability interfaces and authority-use destinations. Under
  H-WIT⁻ and H-SRC⁻ of the cited theorem, the possibly effective anchors
  reduce to the capability interfaces and authority-used projection-plan roles
  not sourced from a bound input.

Such a merge can place the Action-plan nodes of two occurrences in one realized
domain **if** independently lawful structure outside those keyed incidences already connects their
respective anchor components (subject to the theorem's hypotheses). For the
fixed reference-node discipline, two projections citing the same pre-existing
artifact have **distinct** occurrence-owned `srcproj_R(τ,π)` reference hosts:
shared source identity alone is not a shared `NodeId` or an `E_int` connection.
A non-reference profile proposing shared source hosts needs separate role,
group and prerequisite-order lawfulness arguments before it supplies a concrete
merge example. The invariant is occurrence linkage (part B), **not** the realized
domain partition. Any use of [Structural Separability](structural-separability.md) evaluates the domain
partition of the actual graph after these edges are added.

## 5. Domain interface

The **domain interface** of `D` is the finite family of boundary edges incident
to ordinary nodes in `D`.

An interface records potential admitted boundary interaction. It does not make
the other side's interior part of `D`.

## 6. No automatic observability

Membership in one domain does not yet define which facts every locus in that
domain observes.

Phase F defines observation artifacts, availability, and observer-relative
visibility.

---

**Declared prerequisites**

[Boundary Transaction Realization](boundary-transaction-realization.md) · [Internal Semantic Projection](internal-semantic-projection.md) · [Locus](locus.md)

**Used as a prerequisite by**

[Gate-Cut Separation](gate-cut-separation.md) · [Gate-Mediated Path Factorization](gate-mediated-path-factorization.md) · [Observable Slice](observable-slice.md) · [Ordinary Footprint Domain Connectivity](ordinary-footprint-domain-connectivity.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
