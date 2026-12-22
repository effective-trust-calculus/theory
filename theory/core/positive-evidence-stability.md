[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Positive Evidence Stability

## 1. Axiom

Let `x` be one fixed local admission candidate at position `p` and locus
`lambda`, with fixed:

```text
structural proposal;
resource and capability frame;
non-evidence inputs;
predicate semantics;
trust roots;
evaluation snapshot;
evidence-use slot u.
```

Let `q_u` be one declared **positive evidence predicate** used by `x`.

If `q_u` succeeds under evidence snapshot `E`, then it also succeeds under every
support-preserving extension `E'` of the same fixed evaluation setting:

```text
E <=support E'
and
q_u(E) = true
  =>
q_u(E') = true.
```

The relation `<=support` is the one defined by
[Declared Admission Evidence Support](declared-admission-evidence-support.md). It is the same relation written `⊑⁺`
in version 0.3 and in material that cites this axiom by that symbol; the ASCII
spelling is a notation change, not a change of relation.

## 2. Positive predicate

A positive evidence predicate is one whose success is witnessed by declared
support and whose semantics does not interpret the mere presence of additional
compatible support as revocation.

Examples may include:

```text
declared support for an accepted attestation class;
declared support for a required structural observation;
existence of one accepted provenance witness;
declared support for a local evidence artifact.
```

The exact predicate vocabulary is defined elsewhere.

## 3. Support-preserving extension

The complete meaning of:

```text
E <=support E'
```

is fixed by [Declared Admission Evidence Support](declared-admission-evidence-support.md) section 9. In particular,
that definition separately fixes the evaluation parameters, preserves the
successful artifact-and-support witness, and restricts newly added material.

This axiom does not narrow, extend, or restate the relation by an independent
list. Its only additional claim is the stability implication in section 1.

## 4. Nonexamples

The following are outside the axiom because they fail the independently defined
`<=support` relation:

```text
changing a trust root, revocation epoch, expiry interpretation, obligation,
  snapshot, candidate, slot, source policy, support policy, authority context,
  resource frame, or ordered-Choice comparison;
adding material that revokes the successful witness, proves expiry, or creates
  a declared contradiction relevant to the predicate.
```

These are reminders for application, not a second definition of
support-preserving extension.

## 5. Locality

The axiom concerns one local candidate, one evidence-use slot, and one predicate.

It does not imply that an entire Pattern's admitted structure is monotone under
added evidence. Ordered alternatives may select a different branch when their
full local admission results change.

It also does not imply that a later admission episode must preserve an earlier
episode's result.

## 6. Evidence support is not visibility

The axiom is about declared support inside a Complete Admission Frame.
It does not state:

```text
Avail_P,VS(v,lambda)
  =>
EvidenceSupport_F(e,p,lambda,u)
```

or the converse.

A frame constructor may explicitly import a prior committed artifact as later
admission evidence. That import requires its own typed witness and support
declaration. Same-episode Layer K admission may not consult its future
Visibility Snapshot.

## 7. Evidence is not authority

Evidence extension leaves the authority precondition separate:

```text
Gamma_lambda |=adm[A_x] Req(x).
```

Adding evidence or support facts does not add capability tokens to
`Gamma_lambda`, alter the fixed local admission comparison view `A_x`, or make
an unsatisfied operational requirement profile satisfied.

## 8. Purpose

This axiom provides the stable positive-evidence premise needed by local
admission procedures without making the untenable claim that every admissibility
predicate, visibility judgment, or whole-Pattern outcome is globally monotone.

---

**Declared prerequisites**

[Declared Admission Evidence Support](declared-admission-evidence-support.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md)

**Used as a prerequisite by**

[ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Admission Determinism](admission-determinism.md) · [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Complete Admission Frame](complete-admission-frame.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Fold Canonicity](fold-canonicity.md) · [Root Commitments Do Not Entail Ontology Closure](root-commitments-do-not-entail-ontology-closure.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
