[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Execution Theory Boundary

## 1. Layer boundary

The current execution pipeline is:

```text
Pattern
  -> Layer K admission
  -> admitted structure and staged ledger
  -> Layer R realization
  -> well-formed FlowGraph and realization footprint
  -> explicit fixed-input execution-problem assembly
  -> fixed Realized Execution Problem X
  -> Layer E execution
  -> semantic execution trace
```

The layers answer different questions:

```text
Layer K:
  which contracts and transactions may be staged?

Layer R:
  which finite dependencies, carrier paths, origins, and commit groups
  realize that admitted structure?

Layer E:
  which admitted effects actually commit, fail, or become blocked?
```

**SQ6-R3 realization-proof call-site qualification.** When this note invokes [Realization Soundness](realization-soundness.md) for a pipeline-derived execution, it uses the following statement: a result validly admitted under `AFrame[P_K]` is never rejected by canonical realization on typing grounds, every emitted item is typed and source-licensed, and every validated successful realization under a well-formed profile-continuous frame satisfies the preservation clauses. The existence of a successful realization is not imported: it remains a premise of any argument that needs it (for the selected reference realization frame it is discharged by [Reference Realization Existence](reference-realization-existence.md); for any other frame it remains a premise). The matching `EAIn.RTypingCert` binds the realized result. Readiness and execution-closure premises remain separate, and no visibility snapshot is inferred from a sound graph. Claims about raw executor states without an `EAIn` certificate retain their existing raw scope and do not recover a profile identity.

## 2. Commit groups are execution units

FlowGraph nodes are representational units.

Layer E executes:

```text
Independent CommitGroupId
Atomic CommitGroupId
```

not arbitrary individual nodes.

A multi-node Action Occurrence remains one semantic occurrence. A Boundary
Transaction remains one all-or-nothing atomic group.

`NonCommitting` nodes never become independent semantic steps.

## 3. Admission is not execution

An admitted Action Occurrence contains planned outputs, derivation, authority
mutations, projections, and reservations. None has committed merely because the
occurrence admitted or realized.

Execution is the first layer that may publish successful semantic effects.

## 4. Realization is not execution

A realized dependency or `Carries` relation states what a valid execution must
respect if the relevant effects commit.

It does not by itself create:

```text
resource occurrences
D_res incidences
capability discharge
projection artifacts
Successful Gate Crossings
information delivery
```

## 4.1 Realization does not assemble itself into execution

The R-to-E handoff is explicit. [Realized Execution Problem](realized-execution-problem.md) owns `Assemble_E`,
which closes one retained K result and realization together with a fixed
structural initial state, exact group-local execution capsules, fixed atomic
closure contracts where needed, staged-claim finalizations, and one failure
contract into the `X` that Layer E consumes.

Assembly commits nothing. It may not infer private values from FlowGraph
reachability, re-query a Gate evaluator, add a dependency absent from realization,
or treat a plan as committed state. Different valid assembly inputs define
different execution problems; executor canonicity begins only after one `X` is
fixed.

## 5. Gate evaluation is upstream

The bounded Gate verdict and Gate Evaluation Occurrence are fixed during Layer K
staging.

Layer E does not re-query the obligation evaluator merely because the Boundary
Transaction is now ready. It validates and commits the accepted transaction plan.

A transaction may still produce a declared execution failure under its admitted
commit contract, but that is not a second Gate verdict.

## 6. Semantic execution is not implementation operation

An implementation may use threads, queues, retries, locks, transactions,
distributed protocols, or hardware devices.

Those activities are nonsemantic unless they are expressly internalized as
admitted semantic inputs or effects.

The semantic trace records what committed, failed, and became blocked. It is not
a runtime append log.

## 7. Scope of H2 canonicity

Execution canonicity applies to one fixed **execution-closed realized problem**:

```text
same FlowGraph
same initial semantic state
same commit contracts
same failure-propagation contract
same explicit external inputs
```

Changing any of those defines a different execution problem.

The theorem does not claim that hidden opaque computations have a canonical ETC
interior. Their semantically relevant results must already be represented as
fixed inputs or declared boundary outcomes.

---

**Declared prerequisites**

[Canonical Realization Uniqueness](canonical-realization-uniqueness.md) · [Fold Canonicity](fold-canonicity.md) · [Realization Soundness](realization-soundness.md) · [Reference Realization Existence](reference-realization-existence.md) · [Visibility Snapshot](visibility-snapshot.md)

**Used as a prerequisite by**

[Execution Confluence](execution-confluence.md) · [Implementation Trace Boundary](implementation-trace-boundary.md) · [Realized Execution Problem](realized-execution-problem.md) · [Semantic Execution Trace](semantic-execution-trace.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
