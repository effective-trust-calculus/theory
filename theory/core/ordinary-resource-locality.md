[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Ordinary Resource Locality

## 1. Purpose

Ordinary resource admission needs one finite statement saying whether an exact
resource occurrence is usable **at the candidate locus in the semantic view
currently governing admission**.

The governing view is the candidate's [Local Admission Comparison View](local-admission-comparison-view.md):

```text
A = (
  Sigma_A,
  lambda_A,
  episode_A,
  policy_interpretation_A,
  B_A,
  declared_slot_family_A,
  operational_predicate_interpretation_A,
  transaction_view_A,
  canonical_orders_A
).
```

Resource locality is therefore indexed by `A`, not by committed state alone.

## 2. Definition

For exact resource occurrence:

```text
rho = (r,k)
```

and the candidate locus `lambda_A`, write:

```text
ResourceLocal_A(rho,lambda_A).
```

It holds exactly through one of two declared branches.

### 2.1 Committed branch

When the candidate uses the ordinary committed semantic view, locality holds iff:

```text
current_{Sigma_A}(r) = rho
and
owns_{Sigma_A}(lambda_A,r).
```

Because [Unique Ownership](unique-ownership.md) ranges over live ownable identities at their current
occurrences, this branch entails that `r` is live and that `rho` is the unique
current live occurrence owned at `lambda_A`.

### 2.2 Transaction-local branch

Inside an accepted Gate probe, locality may instead be supplied by the exact
transaction-local receiving binding carried by the candidate's semantic view.

The carrier of that binding is `Sigma_A`, not `transaction_view_A`.
[Local Admission Comparison View](local-admission-comparison-view.md) section 2 defines `Sigma_A` as *one local
committed **or transaction-local** semantic view*, and section 5 gives
`transaction_view_A` two roles, neither of which is carriage:

```text
capability-reservation validation facts about already selected authority;
the staged same-transaction permission/scope under which this candidate may use
  a lawful transaction-local binding.
```

Capability reservations are a capability relation and, since the fresh-match
separation, are validation facts about an already selected footprint rather than
a route into requirement satisfaction. The receiving resource binding is part of
the transaction-local semantic view projected from the `F_g^txn` of
[Complete Admission Frame](complete-admission-frame.md) section 10. `transaction_view_A` supplies the scope
under which that carried binding may be used; it never supplies the binding.

The branch holds only when:

```text
rho is one exact current live occurrence from the committed source state;

Sigma_A is the transaction-local semantic view projected from F_g^txn and
  presents rho as a receiving carrier at lambda_A;

that binding carries the exact transaction-provided ownership/use and
availability role authorized for the receiving candidate by Complete Admission
Frame section 10;

that binding is one of the Gate's declared transaction-provided carrier roles;

transaction_view_A supplies the staged same-transaction permission/scope under
  which this candidate may use the binding inside that Gate probe;

the binding is permitted only for that transaction-local admission scope.
```

This branch does **not** assert:

```text
owns_{Sigma_committed}(lambda_A,r).
```

Destination ownership may still be prospective and commit only with the complete
Boundary Transaction.

The canonical Gate construction that supplies this branch is proved separately
by [Gate Transaction-Local Resource Locality](gate-transaction-local-resource-locality.md).

### 2.3 Prospective branch

For a prospective binding `Planned(rho; tau_p, y)` ([ActionSpec Semantic Contract](actionspec-semantic-contract.md)
§5.1):

```text
ResourceLocal_A^plan(rho, lambda_A)
  iff tau_p is a retained unenclosed ordinary Action contract of the current
      lifting call,
      beta_out^plan_{tau_p}(y) = rho with Fresh identity policy,
      and loc(tau_p) = lambda_A.
```

The branch does not assert `owns(lambda_A, r)`, liveness or currentness. It
records that `rho` will be current and owned at `lambda_A` if `tau_p` commits
Success ([Semantic Commit Step](semantic-commit-step.md) §2).

Like the transaction-local branch it is bounded and prospective, but it differs
in two respects:

- `rho` is not yet live at admission. The transaction-local branch requires a
  live occurrence, and only its destination ownership is prospective.
- The view lasts from admission until the consumer group's Layer E readiness
  check ([Ready Commit Group](ready-commit-group.md) §4), across two independent commits, rather than
  within one atomic probe.

It is not a committed placement coordinate, so §8 is not triggered.

## 3. Committed-state normalization

For an ordinary comparison view whose `Sigma_A` is the ordinary committed
semantic view, with no transaction-local receiving binding:

```text
ResourceLocal_A((r,k),lambda_A)
  iff
current_{Sigma_A}(r) = (r,k)
and
owns_{Sigma_A}(lambda_A,r).
```

Thus current Core still has **no independently mutable committed ordinary-resource
placement coordinate** distinct from current occurrence plus unique owner locus.

This committed-state identity is not a universal
identity for every admission view. An accepted Gate probe can temporarily supply
a transaction-local receiving binding before the ownership mutation commits.

A downstream closure result, [Closed ETC Primary Effect Signature](closed-etc-primary-effect-signature.md), corroborates
the committed-state claim: the current Core resource carrier contains resource
identity, current occurrence/lifecycle/revision, and unique owner locus, but no
second committed resource-placement field. That closure result is corroboration,
not a premise of this definition.

## 4. Ordinary lifecycle laws

The following laws concern the committed branch.

Let `rho=(r,k)` satisfy the committed branch at `lambda`.

### Borrow

A lawful same-locus `Borrow` preserves the exact current occurrence and owner
locus, so the committed branch remains true unless another declared transition
moves or replaces the carrier.

### Advance

A same-locus `Advance` makes the unique successor:

```text
rho' = (r,k+1)
```

current while ownership remains at the same locus. Therefore the old occurrence
no longer satisfies the committed branch and the successor does.

### Retire

After `Retire`, `r` is consumed and there is no current live occurrence satisfying
the committed branch.

Gate-mediated relocation and the transition from transaction-local receiving
binding to committed destination ownership are owned by
[Gate Transaction-Local Resource Locality](gate-transaction-local-resource-locality.md), not by this root definition.

## 5. Visibility and authority firewalls

`ResourceLocal_A(rho,lambda)` does not imply:

```text
Avail_P,VS(v,lambda) for any Semantic View v;
that private resource content is readable;
that any capability requirement is satisfied;
that an Observation Artifact exists.
```

Nor does the transaction-local branch publish destination ownership early.
Resource locality is a bounded admission-use relation over represented ETC state,
not an implementation reachability fact.

## 6. Admission normalization

For ordinary committed admission, older prose such as:

```text
current + live + local + validly owned
```

contains redundant committed-state wording: the committed branch of
`ResourceLocal_A` already packages the exact current occurrence and owner locus.

For a Gate receiving-side contained Action, the transaction-local branch is the
correct admission fact. It exists precisely so a resource may be lawfully bound
inside the accepted atomic transaction before the destination owner-locus change
commits.

The remaining independent checks are still separate:

```text
resource type;
structural binding validity;
disposition compatibility;
same-lift staged claim compatibility;
capability authority;
evidence and other non-authority predicates;
fresh-name and effect constraints.
```

## 7. Realization correspondence

An admitted ordinary occurrence has one `loc(tau)=lambda`. Every bound
resource must have satisfied `ResourceLocal_A(rho,lambda)` in the admission view
that produced its contract.

For an ordinary committed admission, that is the current owner locus.
For a contained Gate-body admission, the contract may instead be grounded in the
transaction-local receiving binding, and the complete Boundary Transaction must
carry that fact through atomic commitment or discard.

This does not create a second post-commit resource-placement ontology.

## 8. Extension criterion

A future theory may deliberately add an independently mutable **committed**
resource placement coordinate separate from owner locus. Doing so is an explicit
Core extension requiring a new represented carrier field and transition laws.

The existing Gate transaction-local branch is not such an extension: it is a
bounded prospective receiving view whose lifetime is the accepted atomic probe.

---

**Declared prerequisites**

[Local Admission Comparison View](local-admission-comparison-view.md) · [Locus](locus.md) · [Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md) · [Unique Ownership](unique-ownership.md)

**Used as a prerequisite by**

[ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Gate Transaction-Local Resource Locality](gate-transaction-local-resource-locality.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Prospective Atom Admission Determinacy](prospective-atom-admission-determinacy.md) · [Reference Realization Existence](reference-realization-existence.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
