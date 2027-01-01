[Home](../README.md) · [Reading paths](../theory/core/README.md) · [Terms](../reference/TERMS.md) · [Sources](../reference/README.md)

# Reading the calculus

[Glossary](CORE_CONCEPTS.md) · [Term index](../reference/TERMS.md)

## Keep the question fixed

| When you ask… | Start with… | Hold fixed… |
|---|---|---|
| Can this action be admitted? | [Admission Determinism](../theory/core/admission-determinism.md) | The complete local or finitely coordinated proposal |
| Do admission procedures agree? | [Fold Canonicity](../theory/core/fold-canonicity.md) | Pattern class, procedure hypotheses, actual allocation comparisons, prior query issues and the selected tier |
| What represents one occurrence? | [Realization Footprint](../theory/core/realization-footprint.md) | The admitted occurrence and all required roles |
| What can a ready group commit? | [Local Commit Determinacy](../theory/core/local-commit-determinacy.md) | An execution-closed problem, reachable state and ready group |
| Can two schedules give different results? | [Execution Confluence](../theory/core/execution-confluence.md) | One prepared, closed problem and two terminating valid runs, compared under the theorem’s trace equivalence |

K names admission, R realization and E semantic execution. A proposal, its admitted decisions, its planned structure and its committed effects have different identities. A plan to deliver a measurement is evidence of planned delivery only.

## Reading notation

- A subscript often names a fixed problem, locus or evaluation. Check the binder before comparing two expressions. The same letter can be local to different statements.
- In the execution results, `X` identifies the realized problem and `q` can denote a commit group. In obligation judgments `q` can denote a query. Read the types first.
- A one-way implication licenses the conclusion when its premises hold. Look for a separate converse before reasoning backwards.
- Typed fresh-name isomorphism permits consistent renaming of fresh identities within the stated equivalence. It does not permit changing the source of an attestation or identifying two distinct resources.
- For an equivalence of traces, inspect which observations it preserves. Semantic agreement alone gives no equality of wall-clock time, logs or worker assignments.

## Reading limits

**Core edition** names the collection of notes in the [source index](../reference/README.md). **Current Core**, sometimes written *current-Core*, names the semantic profile used in a statement, including the selected rules for Pattern constructors, Gates and execution. Check the local setting for additional restrictions.

For example, [Fold Canonicity](../theory/core/fold-canonicity.md) §1 calls its unrestricted case Tier 2. The word *held* there applies to the general fold claims in that row. The more restricted results above it retain their own hypotheses. In [Current-Core Generator Support Realizability](../theory/core/current-core-generator-support-realizability.md), the title identifies the profile in which the witnesses are constructed. The theorem ranges over chosen settings within it.

Check the setting and hypotheses in the source even when a glossary entry sounds unconditional. In particular, [Gate Obligation Opacity](../theory/core/gate-obligation-opacity.md) distinguishes knowing an identifier from having access to its body. [Positive Evidence Stability](../theory/core/positive-evidence-stability.md) fixes the evaluation setting and requires a support-preserving extension.

A named result outside this edition is a pointer for context. Any guarantee used here must be justified by the included statements and their explicit premises. Treat physical evidence, implementation correspondence and operational performance as separate questions.

## Reading local labels

In [Parallel Query Evaluation Schedule](../theory/core/parallel-query-evaluation-schedule.md) §3, `SQ` denotes a schedule. Read each symbol in the scope of its own definition.

### Labels used in 0.1.0

Use these topics to locate older citations. A label can occur in several arguments. Check the original note and section for the precise claim and its hypotheses.

| Label | What to look for |
|---|---|
| RCA3-F1, RCA5 | Gate delivery from plan to committed support, and transport of scoped identities, respectively. |
| S20, P4 | Incidence, support roles and the specific representation of an admitted occurrence. |
| SQ6 | Which visibility interpretation fixes typing at realization and commit. |
| S22, S26 | Limits on auxiliary records and refusal diagnostics. |
| S27, S28 | Record identity, Gate delivery, evidence retention and their scope conditions. |
| S29 | Admission frames, allocation comparisons and the applicable canonicity tier. |
| S30 | The additional proof needed to move from selected representations to arbitrary frames. |

### Rule labels from 0.1.0

The last column points to the current passage. A frame must select the reference-node discipline before its representation requirements apply.

| Earlier label | Current wording | Where to look |
|---|---|---|
| `D-P2-1` | path exclusivity | [Realization Footprint](../theory/core/realization-footprint.md) §2.2 |
| `D-P2-2` | path-interior exclusivity | [Realization Footprint](../theory/core/realization-footprint.md) §2.2 |
| `D-P2-3` | capability-node exclusivity | [Realization Footprint](../theory/core/realization-footprint.md) §2.2 |
| `D-P3-1` | support-node exclusivity | [Realization Footprint](../theory/core/realization-footprint.md) §2.3 |
| `D-P4-1` | reference-profile plan-role classification | [FlowGraph Node Families](../theory/core/flowgraph-node-families.md) §5 |
| `D-P4-2` | reference-profile declaration-node exclusivity | [Action Occurrence Realization](../theory/core/action-occurrence-realization.md) §7 |
| `D-P4-4` | private source reference | [Action Occurrence Realization](../theory/core/action-occurrence-realization.md) §7 |
| `D-P4-5` | The reference realization profile selects the reference-node discipline. This sentence has no separate rule name. | [Layer R Realization Contract](../theory/core/layer-r-realization-contract.md) §7 |
| `D-P5A-11` | delivery isolation law | [Local Delivery Declaration Fiber](../theory/core/local-delivery-declaration-fiber.md) §2 |

For the four renamed index entries, see [Finding terms from 0.1.0](../CHANGELOG.md#finding-terms-from-010).

A statement marked **held** is outside the asserted result. A reference to an argument outside Core supplies context only. Open obligations remain open wherever the cited statement requires them.

[Home](../README.md) · [Reading paths](../theory/core/README.md) · [Terms](../reference/TERMS.md) · [Sources](../reference/README.md)
