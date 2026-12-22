[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Staged Attestation Groundedness

## 1. Purpose

This theorem states the bounded same-protocol groundedness guarantee for Gate Attestations used as evidence across a fixed finite [Frozen Episode Protocol](frozen-episode-protocol.md). It does not claim cross-protocol recursive groundedness.

## 2. Setting

Fix one frozen protocol:

```text
E_1,...,E_N
```

with protocol-local position map `ProtocolIndex_E(E_i)=i`.

Each relied-upon non-initial Gate Attestation carries, through its lawful same-protocol import route, an exact witness:

```text
SourceProtocolEpisode_E(a) = E_i.
```

This witness denotes the concrete source episode object. It is not obtained by looking up an `EpisodeId` spelling.

## 3. Exact source evaluation and source truth

For Gate Attestation `a`:

```text
SourceEval(a)
  := exact Gate Evaluation Occurrence designated by
     GateEvaluationRef(source_record(a)).

SourceEpisodeId(a)
  := episode(GateEvaluationRef(source_record(a))).

q_a := QueryInput(SourceEval(a))
O_a := Obligation(SourceEval(a))
SourceOblTrue(a) := OblTrue(O_a,q_a).
```

`EpisodeId(SourceProtocolEpisode_E(a)) = SourceEpisodeId(a)` is a consistency check, not the means by which the concrete protocol episode is resolved.

## 4. Exact relied-upon artifacts

```text
Grounded(a) :=
  SourceOblTrue(a)
  ∧ ∀ a' ∈ ReliedUpon(SourceEval(a)). Grounded(a').
```

`ReliedUpon` is the exact artifact image of the retained attestation-use binding. A crossing may have produced zero, one, or many Gate Attestations; recursion follows the particular exact artifacts actually relied upon.

For a declared `Σ₀` artifact, groundedness is a protocol premise.

## 5. Attestation-conditional soundness

For a truth-dependent obligation:

```text
S_att(O) := ∀ w q.
  WitValid(w,O,q)
  ∧ (∀ a ∈ ReliedUpon_w. SourceOblTrue(a))
  -> OblTrue(O,q).
```

Truth-weak and attestation-independent obligations use their ordinary soundness route.

## 6. Hypotheses

```text
(H-E) Positive witness soundness (YesWitnessSound)
      every positive verdict implies WitValid at the declared input.

(H-S) per-obligation soundness route:
      each queried obligation has a derivable or certified route for
      ordinary or attestation-conditional soundness, with semantic truth
      readings conditional on T-Sound¹.

(H-T) exact typed reliance:
      every attestation-requiring witness uses the exact artifact binding
      retained in EvidenceUseMap / AttBinding.

(H-V) same-protocol source witness and artifact preservation:
      every recursively followed non-Σ₀ Gate Attestation was supplied by a
      lawful import route of this fixed Frozen Episode Protocol carrying an
      exact SourceProtocolEpisode_E(a)=E_i witness; its Observation identity,
      source_record/Src, source provenance, reliance provenance, attested facts,
      scopes, assurance, validity, and portability were not rebound.
```

## 7. Statement

Under (H-E), (H-S), (H-T), and (H-V):

**(a) Well-foundedness.** Every relied-upon non-initial attestation edge strictly decreases the protocol-local concrete episode position.

**(b) Groundedness.** Every Gate Attestation produced by a committed crossing of this fixed protocol and later relied upon through those declared routes is grounded relative to `Σ₀`.

## 8. Proof

> **Proof**
> If exact artifact `a` is relied upon by an evaluation in concrete episode `E_j`, (H-V) supplies `SourceProtocolEpisode_E(a)=E_i` with `i<j`. The index is read from the concrete protocol episode witness itself; no function `ProtocolIndex_E(SourceEpisodeId(a))` exists.
>
> Descending chains of natural protocol positions are finite. Strong induction on `j` therefore applies. For each exact relied-upon artifact, the induction hypothesis supplies `Grounded(a)` and hence `SourceOblTrue(a)`; `Σ₀` artifacts use the declared base premise. For the positive verdict, H-E gives `WitValid` at the declared input. The applicable ordinary or attestation-conditional soundness route then supplies current obligation truth under H-S. Thus the newly produced exact Gate Attestations are grounded. □

## 9. Privacy consequence

Groundedness is a semantic provenance property. Following exact source references and concrete protocol-import witnesses places no hidden source QueryInput, witness, capability assignment, or other source context into any Visibility Snapshot.

## 10. Warranty boundary

This theorem does **not** establish recursive groundedness for an attestation imported from an unrelated Frozen Episode Protocol or other unrelated represented history. Such an artifact may still be accepted by some separately declared policy/interface if Current Theory otherwise permits it, but the R0 staged-groundedness theorem does not supply its recursive source proof.

Cross-protocol recursive groundedness is therefore **NOT CLAIMED** in the R0 warranty.

---

**Declared prerequisites**

[Declared Admission Evidence Support](declared-admission-evidence-support.md) · [Declared Episode Carry](declared-episode-carry.md) · [Episode Scope](episode-scope.md) · [Evaluator Erasure at Layer K](evaluator-erasure-at-layer-k.md) · [Evaluator Soundness Classes](evaluator-soundness-classes.md) · [Frozen Episode Protocol](frozen-episode-protocol.md) · [Frozen-Episode Staged Protocol Soundness](frozen-episode-staged-protocol-soundness.md) · [Gate Attestation](gate-attestation.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [No Cross-Episode Authority Laundering](no-cross-episode-authority-laundering.md) · [Obligation Evaluator](obligation-evaluator.md) · [Obligation Truth Layers](obligation-truth-layers.md) · [Sound Evaluator Construction](sound-evaluator-construction.md) · [Staged Admission Ledger](staged-admission-ledger.md) · [Successful Gate Crossing](successful-gate-crossing.md) · [Typed Attestation Requirement](typed-attestation-requirement.md) · [Within-Episode Attestation Independence](within-episode-attestation-independence.md)

**Used as a prerequisite by**

None declared

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
