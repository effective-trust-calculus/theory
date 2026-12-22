[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Verdict Interface Necessity

## 1. Purpose

The current verdict interface requires declared-input extensionality and
snapshot stability. These are necessary conformance conditions for Admission
Determinism over a complete modeled Gate evaluation input.

## 2. Premises

A prepared Gate evaluation has one complete modeled input containing:

```text
its structural and authority preparation
QueryInput
SnapshotId
the declared extensional verdict function or fixed verdict relation
```

Its verdict, any schema-declared reason class, and Accepted/Refused/Aborted outcome are
semantic result fields under [Admission Determinism](admission-determinism.md).

## 3. Statement

**Declared-input extensionality.** If one fixed declared query input and
snapshot can receive different verdict classes under variation of an
undeclared signal, the channel is incompatible with Admission Determinism.

**Episode stability.** If repeated semantic consultation of that same declared
input and snapshot can produce different verdict classes during one episode,
the channel is incompatible with Admission Determinism.

**Sufficiency relative to the channel.** A stable extensional verdict function
introduces neither defect. This is sufficiency relative to the verdict channel; agreement of the remaining Gate result across procedures additionally requires the applicable constructor formation and comparison premises.

## 4. Proof

> **Proof**
> In either defect, two valid evaluations have the same complete modeled input
> but distinct semantic verdict or reason fields. This directly contradicts
> Admission Determinism §3 and §7.
>
> For episode instability, implementation call order or retry history selects
> which result becomes effective despite being absent from the modeled input.
> Ordered Choice makes the leak globally visible when discarded probes re-reach
> the same query and a later retained branch changes.
>
> Conversely, if the verdict is one stable function of the declared input and
> snapshot, its result is fixed as a component of the complete modeled input;
> [Gate Transaction Determinacy](gate-transaction-determinacy.md) fixes the retained constructor result on its own stated lawful comparison domain, including actual body and closure premises. The stable verdict does not itself establish those premises. □

## 5. Declared promotion

A signal may affect the verdict only by entering the declared query
specification or snapshot semantics. Doing so creates a different modeled input;
it is not evaluator fiat.

## 6. Adjacent authority facts

Authority Conservation establishes that verdicts are not capabilities, cannot
replace local authority matching, and cannot manufacture capability provenance.
It does not itself prove declared-input extensionality.

## 7. Privacy compatibility

Witness Boundary Minimality permits the portable record to omit witness and
evaluator interiors. Extensionality requires verdict-relevant inputs to be
modeled, not disclosed to every observer.

## 8. Scope

The theorem concerns one Layer K episode. Cross-episode change is represented by
a changed declared input or snapshot. Evaluator-side query emission remains a
separate frontier.

---

**Declared prerequisites**

[Admission Determinism](admission-determinism.md) · [Authority Conservation](authority-conservation.md) · [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Gate Transaction Determinacy](gate-transaction-determinacy.md) · [Obligation Truth Layers](obligation-truth-layers.md) · [Ordered Choice Determinacy](ordered-choice-determinacy.md) · [Witness Boundary Minimality](witness-boundary-minimality.md)

**Used as a prerequisite by**

None declared

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
