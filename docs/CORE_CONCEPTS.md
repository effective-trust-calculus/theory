[Home](../README.md) · [Reading paths](../theory/core/README.md) · [Terms](../reference/TERMS.md) · [Sources](../reference/README.md)

# Core concepts

[Start with the lab walkthrough](WALKTHROUGH.md)

Use these entries to distinguish nearby concepts. Follow the linked sources for the full rules.

### Resources and places

**locus** — A modeled site where resources, authority and information can be available. A fact available to the sender may still be unavailable to the recipient. See [Locus](../theory/core/locus.md).

**capability token** — A typed resource representing authority. Permission to read a draft, for example, need not include permission to send it. See [Capability Token](../theory/core/capability-token.md).

**signature extension** — An extension adds a primary carrier under the signature’s extension test. Refining a profile can leave the primary signature unchanged. See [Closed ETC Primary Effect Signature](../theory/core/closed-etc-primary-effect-signature.md).

**compact support anchor** — An exact reference to committed support. A different presentation of the same support must preserve its semantic content. Using this reference alone does not require a second ordinary support path. See [Committed Carriage Support](../theory/core/committed-carriage-support.md).

**source view** — A source view selects the content available for a particular presentation or delivery. The same source may support several inequivalent views. See [Semantic View and Disclosure Class](../theory/core/semantic-view-and-disclosure-class.md).

### Gates and evidence

**Gate schema** — A reusable specification for a Gate. Each evaluation occurrence supplies its own concrete setting. See [Gate Schema](../theory/core/gate-schema.md).

**prepared Gate evaluation** — Preparation fixes the evaluation blueprint. The decision can still depend on a query whose result is unavailable at preparation. See [Gate Evaluation Occurrence](../theory/core/gate-evaluation-occurrence.md).

**verdict snapshot** — The verdict snapshot fixes the evaluation environment and its resolution rules. Two queries with the same snapshot identifier can still differ in other inputs. See [Bounded Gate Verdict Interface](../theory/core/bounded-gate-verdict-interface.md).

**obligation truth** — The obligation schema fixes truth for a given query. An evaluator can return an answer without establishing that truth. See [Obligation Truth Layers](../theory/core/obligation-truth-layers.md).

**witness validity** — Witness validity asks whether a witness satisfies the specified witness relation for the obligation and query. Evaluator behavior is a separate question. See [Obligation Truth Layers](../theory/core/obligation-truth-layers.md).

**YesWitnessSound** — Under this condition, YES implies witness validity. Inferring YES from validity requires an additional completeness or faithfulness premise. See [Obligation Truth Layers](../theory/core/obligation-truth-layers.md).

**Gate refusal class** — The failure projection preserves which Gate refusal class occurred. Collapsing every refusal to a single failure bit can discard information. See [Layer K Failure and Residual Projection](../theory/core/layer-k-failure-and-residual-projection.md).

**protected query comparison** — Specify the observer, query family, evidence, alignment and protected dimensions. Logical query counts alone do not measure external dispatch cost. See [Query Observation Policy](../theory/core/query-observation-policy.md).

### Attestations and reliance

**attestation provenance** — Historical provenance identifies the exact crossing that produced the artifact. A recipient may receive only the bounded metadata needed for reliance. See [Gate Attestation](../theory/core/gate-attestation.md).

**source-reference integrity** — Follow the exact successful source record and its designated role. Equal payloads cannot substitute for that identity. See [Gate Attestation](../theory/core/gate-attestation.md).

**reliance provenance** — Reliance provenance is the bounded metadata made available for reliance under policy. It may omit parts of the production history. See [Gate Attestation](../theory/core/gate-attestation.md).

**RelianceProvenanceRule** — The rule determines reliance metadata for fixed inputs. Comparing metadata across two productions needs a separate relation. See [Gate Schema](../theory/core/gate-schema.md).

**attestation validity window** — A validity window specifies when the artifact applies under its production specification. Each use must supply the relevant interpretation. The field alone supplies neither a clock nor a non-revocation guarantee. See [Gate Attestation](../theory/core/gate-attestation.md).

**source obligation truth** — Evaluate truth at the exact obligation and query of the source evaluation. A later verdict answers its own query. See [Staged Attestation Groundedness](../theory/core/staged-attestation-groundedness.md).

**grounded attestation** — Groundedness follows source truth and the chain of relied-upon artifacts back to the permitted base under one fixed finite protocol. Matching a source alone is insufficient. See [Staged Attestation Groundedness](../theory/core/staged-attestation-groundedness.md).

### Admission and realization

**Layer K admission profile** — The profile describes admission behavior in a fixed context up to fresh-name spelling. Any stronger identification needs its own invariance argument. See [Layer K Contextual Admission Semantics](../theory/core/layer-k-contextual-admission-semantics.md).

**role discharge** — An aggregate fresh match determines how the requirement roles are met. A later rewrite may carry separate pending roles. See [Requirement Satisfaction](../theory/core/requirement-satisfaction.md).

**FlowGraph** — A typed graph of realized structure. Its dependency projection constrains execution order. See [FlowGraph](../theory/core/flowgraph.md).

**dependency graph** — The dependency projection of a FlowGraph must be acyclic. This test concerns the projected edges before quotienting by commit group. See [FlowGraph](../theory/core/flowgraph.md).

**boundary integrity** — Check both boundary closure and control factorization. A control edge crossing domains does not by itself carry a boundary payload. See [FlowGraph Well-Formedness](../theory/core/flowgraph-well-formedness.md).

**occurrence closure** — If a representation includes an execution-relevant part of an occurrence, it must include every member required by that occurrence’s footprint. An incomplete diagnostic slice must be labeled as such. See [Realization Footprint](../theory/core/realization-footprint.md).

**domain membership** — Here membership places a node in a realized domain. Elsewhere a domain can specify where a partial map is defined. See [Realized Domain](../theory/core/realized-domain.md).

### Execution

**commit contract family** — The contract family assigns a complete semantic commit contract to each executable group of the fixed problem. Each contract constrains the group’s possible outcomes. See [Realized Execution Problem](../theory/core/realized-execution-problem.md).

**execution-prepared problem** — A problem is prepared when its conflict, readiness and blocking conditions are complete. Execution closure and termination need separate arguments. See [Execution Completeness Conditions](../theory/core/execution-completeness-conditions.md).

**independent commit group** — Here `Independent` means the occurrence has its own group outside an enclosing transaction. Groups of this kind can still depend on one another. See [Realization Commit Groups](../theory/core/realization-commit-groups.md).

**group separation** — Distinct admitted origins remain separate where the realization rules require it. Separation permits causal order between the groups. See [Realization Commit Groups](../theory/core/realization-commit-groups.md).

**semantic independence** — Apply the full independence relation to two distinct groups. Absence of an order path alone needs a separate justification. See [Execution Footprint and Independence](../theory/core/execution-footprint-and-independence.md).

**semantic schedule** — A schedule records the chosen sequence of semantic steps. A strategy chooses steps. Causal order can permit several schedules. See [Execution Strategy](../theory/core/execution-strategy.md).

**semantic execution event** — Use the event in the semantic trace or the specified Atomic anchor. Initial Base support can use INIT without inventing a prior event. See [Semantic Execution Trace](../theory/core/semantic-execution-trace.md).


[Home](../README.md) · [Reading paths](../theory/core/README.md) · [Terms](../reference/TERMS.md) · [Sources](../reference/README.md)
