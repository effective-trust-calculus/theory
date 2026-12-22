[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Pattern Carrier Reference

## 1. Purpose

A finite static Pattern must be able to name a resource that will be produced by
an earlier Atom without pretending that the future resource occurrence already
exists.

A **resource input reference** is therefore a typed static reference that may be
resolved to one committed current occurrence at admission time.

## 2. Reference forms

```text
InputRef ::= DirectOccurrenceRef(rho)
           | PatternOutputRef(p, y)
           | TransactionInputRef(g, s)
           | FutureOutputRef(p, y)
```

where:

```text
rho:
  one already committed current resource occurrence

p:
  one static Atom position in the same Pattern namespace

y:
  one output slot of the ActionSpec at p

g,s:
  one Gate position and one transaction-local transfer slot
```

`TransactionInputRef` is usable only inside the corresponding Gate transaction
probe.

`FutureOutputRef(p,y)` names the same producer role as `PatternOutputRef(p,y)`.
It additionally permits a **prospective binding** to the producer's planned
output inside the producer's own lifting call (§5.1). It is opt-in syntax: an
existing `PatternOutputRef` never acquires prospective meaning.

## 3. Pattern-output reference

```text
PatternOutputRef(p,y)
```

names the output role of the Atom at position `p`. It is not:

```text
a ResourceId
a resource occurrence
a fresh-name allocation
a claim that the producer admitted
a claim that the producer executed
```

The reference remains unresolved until a committed execution has published the
corresponding output occurrence.

### Episode consequence

A `PatternOutputRef` therefore never resolves in the episode in which its
producer admits. Section 4 populates the index only from committed semantic
state, and [Complete Admission Frame](complete-admission-frame.md) section 2 excludes the current lifting
episode's planned outputs from `Σ_committed`. An admitted-but-uncommitted
producer output is not an index entry.

Every resolving use of a `PatternOutputRef` is consequently cross-episode, which
is why section 6 must be read against the namespace rather than against the
Pattern value supplied to the resolving episode.

This episode consequence belongs to `PatternOutputRef`. The opt-in
`FutureOutputRef` of §5.1 is the only reference form that may bind a producer
output in the producer's own episode, and then only as a tagged prospective
declaration, never as a committed occurrence.

## 4. Committed output index

Each lifting episode may consult a finite committed index:

```text
OutIndex(PatternNamespace,p,y) = rho_out
```

only when the output at `(p,y)` has successfully committed the exact occurrence
`rho_out` and that **same occurrence** remains current.

The binding is **occurrence-sticky** after commitment:

```text
producer role (p,y) commits rho_out
  -> OutIndex(p,y) may resolve to rho_out while rho_out remains current;

later Advance(r_out,k)
  -> does not retarget OutIndex(p,y) to (r_out,k+1);

later Advance or Retire that makes rho_out no longer current
  -> OutIndex(p,y) becomes undefined for ordinary PatternOutputRef resolution.
```

Thus `PatternOutputRef` is **late binding, not moving binding**. Its static syntax
names a producer role until that role commits; after commitment the role is tied
to the exact committed output occurrence rather than to every future revision of
the same `ResourceId`.

Historical semantic state may still record what `(p,y)` originally committed.
Historical committed existence is not the same as current carrier-reference
resolvability.

### Downstream consequence: occurrence-sticky resolution loses no expressiveness

This subsection records a downstream compatibility consequence, not a premise of the definition above.

Within one Pattern namespace a consumer that wants the successor occurrence can
always name the role that actually produced it. [ActionSpec Semantic Contract](actionspec-semantic-contract.md)
section 8 requires

```text
IdPol_a(y') = Preserve(x)  =>  Disp_a(x) = Advance
```

and states that every Advance input has exactly one preserving output. So the
occurrence `(r,k+1)` created by advancing `(r,k)` is itself the committed output
of some producer role `(p',y')`, and `PatternOutputRef(p',y')` names it exactly.

The successor-following alternative would instead let a static reference to the
output of `(p,y)` silently denote an occurrence that a **different** Atom
produced. That also sits badly with [Typed Admission Equivalence](typed-admission-equivalence.md), which
preserves the exact input bindings of an admitted occurrence contract.

Across episodes the argument requires the namespace and source-role alignment
required by section 6.

For a residual-staged episode that alignment is supplied: the exact residual is a
position-preserving continuation under one namespace by
[Exact Pattern Residual](exact-pattern-residual.md) section 11, instantiating the structural continuation
rule of [Pattern Structural Identity](pattern-structural-identity.md) section 1.1.

For an episode whose Pattern value is independently supplied by a planner rather
than continued from an earlier episode, no alignment is supplied, the later value
carries a fresh namespace with a disjoint position set, and a producer role of
the earlier namespace is not nameable from it. That is a declared limit of
producer-role reference, not a gap in resolution semantics.

### Non-claim: residual progress

Occurrence-sticky resolution means that once a producer role's committed output
occurrence is advanced or retired, a consumer `PatternOutputRef` naming that role
never resolves again, and [Canonical Lifting Fold](canonical-lifting-fold.md) returns the containing Atom
as residual in every later episode.

This contradicts no current result. *Progressive Residual Staging* (outside Core) section 3
states progressiveness as a property a Pattern may or may not have from a given
frame, and section 2 already names the failure case: a residual that does not
shrink is a stalled protocol, not a proof obligation. Occurrence-sticky
resolution therefore enlarges the class of non-progressive Patterns rather than
falsifying a theorem, and by the expressiveness argument above such a Pattern is
one that named a producer role whose occurrence a sibling advanced.

The index is derived from committed semantic state and source-origin records. It
is not populated by Layer K plans or Layer R nodes.

## 5. Resolution

For a complete frame `F`, resolution is the partial typed function:

```text
resolve_F : InputRef ⇀ Occ
```

with:

```text
resolve_F(DirectOccurrenceRef(rho)) = rho
  iff rho is committed, current, live, and type-correct

resolve_F(PatternOutputRef(p,y)) = rho_out
  iff OutIndex(PatternNamespace,p,y) = rho_out

resolve_{F_g^txn}(TransactionInputRef(g,s)) = ρ_s
  iff the reference is statically well formed for the guarded body of g,
      (s,ρ_s,d_s) is exactly the prepared live-resource Relocate binding
      in R_g, and the current resolver context is that Gate-body frame.
```

Reference resolution answers **which exact occurrence the reference denotes in
this frame**. It does not establish that the resolved occurrence is usable at
the consumer locus.

After resolution, the canonical admission procedure separately validates the
bound occurrence under [Ordinary Resource Locality](ordinary-resource-locality.md) and the other resource,
ownership/use-role, disposition, and staged-claim conditions applicable to the
candidate's local admission view.

An unresolved reference does not make a Pattern malformed. It makes the
containing Atom unavailable for admission in the present episode.



The resolver supplies **denotation only**. It does not decide the consuming Action's locus, source disposition, same-transaction permission, resource locality, staged root-claim admissibility, or successful admission. Those are independently checked after resolution at the owning fold stages. A well-formed exact transaction input may therefore resolve even when its prospective use is refused; that refusal must not be reclassified as `UnresolvedDeclaredInput`.
## 5.1 Future-output resolution

Fix one lifting call with root baseline `B` ([Canonical Lifting Fold](canonical-lifting-fold.md) §1) and
current transactional ledger `K`. For a `FutureOutputRef(p,y)` under namespace
`ν`:

```text
resolve^PP_{F,B,K}(FutureOutputRef(p,y)) =

  Current(rho)          if Published_F(ν,p,y), the committed output history of
                        (ν,p,y) records exactly one occurrence, and
                        OutIndex(ν,p,y) = rho;

  Unresolved            if Published_F(ν,p,y) otherwise;

  Planned(rho; tau_p,y) if not Published_F(ν,p,y) and there is exactly one
                        tau_p in ActionContracts(K) \ ActionContracts(B) with
                        src(tau_p) = p, and rho = beta_out^plan_{tau_p}(y);

  Unresolved            otherwise.
```

`Published_F` is the committed output history of [Complete Admission Frame](complete-admission-frame.md)
§2a.1. It is part of the fixed frame, not an ambient census.

**History priority.** Once a producer role has a recorded committed output, the
reference never resolves to a planned output again. If that occurrence is no
longer current, or if the history records more than one occurrence for the
role, the reference is unresolved. In particular, a declared continuation that
re-admits a covered producer position cannot redirect the reference to a new
production of the same role.

**Current branch.** A `Current(rho)` result denotes exactly what
`PatternOutputRef(p,y)` denotes in the same frame and is admitted by the
ordinary rules.

**Planned branch.** A `Planned(rho; tau_p, y)` result is a prospective binding.
It is not a resource occurrence in the sense of §5. It names the producer
contract and its collision-reserved Fresh output occurrence (`Action Occurrence`
§6) and asserts no liveness, ownership, availability or content. Its admission
is governed by [ActionSpec Semantic Contract](actionspec-semantic-contract.md) §5.1 and [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md)
§4. Because the producer must lie in `ActionContracts(K) \
ActionContracts(B)`, it was admitted in this call and retained by the current
transactional branch. A producer in a discarded Choice or Parallel probe, or in
a sibling Parallel branch, is never in `K`.

## 6. Static well-formedness

A `PatternOutputRef(p,y)` is well formed only when:

```text
p is a structural position of the same desugared Pattern namespace ν
y is an output slot of the ActionSpec at p
the referenced output type matches the consumer input slot
the constructor structure of the Pattern value under ν in which p and the
  consumer both occur permits p to commit before the consumer
```

A sibling Parallel branch may not depend on another sibling's future output.
A later Sequence position may refer to an earlier position. Gate transaction
references follow their dedicated transfer contract.

A `FutureOutputRef(p,y)` is well formed under the same four conditions and,
in addition:

```text
the Pattern value under ν contains no Gate constructor;
the least common ancestor of p and the consumer is a Sequence and p lies in a
  strictly earlier child (the fourth condition, specialised to Gate-free
  Patterns);
IdPol(y) at p is Fresh;
the consumer input slot satisfies the prospective-slot conditions of
  ActionSpec Semantic Contract §5.1.
```

§6.1 and §7 apply to `FutureOutputRef` exactly as to `PatternOutputRef`.

### 6.1 Namespace membership, not active-tree membership

`p` must belong to the namespace's position set, not to the Pattern value
supplied to the resolving episode.

A producer position covered by an earlier episode's admitted structure is
therefore still a legal source-role target: it remains a position of `ν` even
though it is no longer a node of the supplied value. The ordering condition is
discharged once, against the Pattern value under `ν` in which the reference was
formed; it is not re-checked against a later residual from which `p` has been
removed, where it would be unevaluable.

The narrow reading — that `p` must be an active constructor of the currently
supplied value — is not available. Section 3 shows that a `PatternOutputRef`
never resolves in its producer's own episode, so under the narrow reading no
`PatternOutputRef` would ever be both well formed and resolvable, and the
verbatim residual of [Exact Pattern Residual](exact-pattern-residual.md) section 9 would be malformed
whenever it retained one.



**S29 transaction reference well-formedness.**

```text
WF_TransactionInputRef(g,s; consumer) iff
  consumer is an Atom position in the exact guarded body of Gate g;
  s is one declared member of Xfer(g);
  mode(s) = Relocate;
  carrier type of s is a current live resource-occurrence type; and
  the consumer reference type agrees with that slot's carrier type.
```

The entire desugared Pattern, including unselected branches and Repeat-copy Gate-target renaming, must satisfy the rule before admission. `TransactionInputRef(g,s)` denotes the exact prepared source and does not itself authorize its use. No source outside the same Gate, wrong slot, non-Relocate or capability carrier is admitted by the form.

Two contained Atoms in one Gate body cannot justify a `PatternOutputRef` by a fictitious intermediate producer commit: the Gate's staged body commits atomically. Earlier-episode committed producer references retain their existing §6.1 interpretation.
## 7. Repeat renaming

When bounded Repeat copies Pattern structure, every intra-copy
`PatternOutputRef` is renamed to the corresponding copied producer position.
References intentionally targeting structure outside the copied subtree retain
their external target.



Bounded Repeat also renames `TransactionInputRef(g,s)` whenever the targeted Gate position is copied, to `TransactionInputRef(g_j,s)` with the same schema transfer slot. A reference to a Gate outside the copied subtree is not retargeted. Apply §6's `WF_TransactionInputRef` to the resulting desugared Pattern, not to a pre-copy target left as if it were an active Gate in every copy. This grants no extra transaction input use, authority, or staged claim: the receiving Action must still pass locality and root-use checks at admission.
## 8. No authority, locality, or visibility

A carrier reference grants no authority, ownership, candidate-site resource
locality, Semantic View availability, or observation.

Successful reference resolution may therefore be followed by failure of the
bound-resource phase when the exact occurrence is not `ResourceLocal` in the
candidate's admission view. This is intentional and applies uniformly to
`DirectOccurrenceRef`, `PatternOutputRef` and `FutureOutputRef`.

A prospective binding grants nothing either. It reserves no resource and
matches no authority. A capability the producer will create is never Available
to the consumer.

---

**Declared prerequisites**

[Locus](locus.md) · [Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md)

**Used as a prerequisite by**

[ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Atom](atom.md) · [Bounded Repeat Desugaring](bounded-repeat-desugaring.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Complete Admission Frame](complete-admission-frame.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Frozen Episode Structure](frozen-episode-structure.md) · [Pattern Grammar](pattern-grammar.md) · [Planned Supply Order Redundancy](planned-supply-order-redundancy.md) · [Prospective Atom Admission Determinacy](prospective-atom-admission-determinacy.md) · [Prospective Fold Canonicity](prospective-fold-canonicity.md) · [Reference Realization Existence](reference-realization-existence.md) · [Routing Reification](routing-reification.md) · [Single Pattern Representation](single-pattern-representation.md) · [Sortwise Fresh-Name Eligibility](sortwise-fresh-name-eligibility.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
