[Home](../README.md) · [Reading paths](../theory/core/README.md) · [Terms](../reference/TERMS.md) · [Sources](../reference/README.md)

# What ETC Core establishes

The rules below play different roles. For example, authority provenance is an axiom of the model. Agreement between terminating executions is a theorem that needs additional hypotheses. A claim about a working system also needs an argument that the model captures the relevant behavior.

[Follow the lab example](WALKTHROUGH.md) · [Find a term](../reference/TERMS.md) · [Reading conventions](CONVENTIONS.md)

## Authority and evidence

**Axioms.** An operation that needs authority must declare its requirements at the locus where it needs them. Every live capability token has represented provenance through initial provisioning, successful boundary receipt or an explicit capability transformation from source tokens under a permitted exclusive disposition. A trusted fact alone cannot mint a capability. Linear use rules govern what happens to the token when used.

These rules constrain the model. An application still needs a faithful account of which operations require authority and which real effects they can produce.

[Authority Conservation](../theory/core/authority-conservation.md) §1 · [Generic Capability-Grounded Admission](../theory/core/generic-capability-grounded-admission.md) §1 · [Linear Use Discipline](../theory/core/linear-use-discipline.md) §§1–2

## What must cross a Gate?

**Path theorem.** Take a path in the information graph between ordinary nodes in distinct realized domains. Each domain transition on that path factors through a distinguished boundary node with both boundary edges belonging to the same admitted transaction plan. A control dependency can order two operations across domains without carrying a report.

**Transaction rule.** Even a positive verdict can be followed by an abort before commit. That attempt transfers no boundary payload and produces no successful crossing record. A logical query may already have occurred. A missing verdict alone does not establish a completed refusal.

[Gate-Mediated Path Factorization](../theory/core/gate-mediated-path-factorization.md) §§1–2 · [Gate Non-Success and Non-Commitment](../theory/core/gate-non-success-and-non-commitment.md) §§1, 5 · [Obligation Truth Layers](../theory/core/obligation-truth-layers.md) §3

## Who can use a view?

**Characterization.** Within a well-formed snapshot under a lawful visibility interpretation, a represented view is available at a locus exactly when a Base-available view reaches it through a finite chain of effective typed delivery commitments. A chain of length zero means Base availability. Each step must match both the locus and the view under the chosen interpretation.

For a terminating run of a fixed execution-closed problem, fix the interpretation, finite seed and declaration family, and retain the required exact source roles. Each Base fact then has an exact eligible source and declaration. A declaration alone does not make its selected source eligible.

These statements concern modeled availability. They give no blanket guarantee about timing, traffic, billing, logs or which queries an outside observer sees. To compare query behavior, specify the observer, evidence, alignment and protected dimensions.

[Dynamic Visibility by Typed Reachability](../theory/core/dynamic-visibility-by-typed-reachability.md) §§1–2 · [Visibility Base Source Exactness and Transport](../theory/core/visibility-base-source-exactness-and-transport.md) §§1–2 · [Query Observation Policy](../theory/core/query-observation-policy.md) §1

## How far can reliance travel?

A successful crossing may produce zero, one or several attestations according to the admitted plans. Each attestation has one observation identity and an exact source crossing record. The attestation identifier is a typed view of that identity. Read a Gate evaluation identifier in its [episode scope](../theory/core/episode-scope.md). Reusing a local name in another episode does not identify the same evaluation.

Portability describes who may be eligible to receive an artifact. A recipient still needs the authorized delivery route and appropriate local availability to use it.


**Conditional theorem.** Fix one finite protocol and its initial artifacts. Assume positive witness soundness, the applicable obligation soundness route, exact typed reliance, and preservation of source witnesses and artifacts within that protocol. Each reliance step to a non-initial source goes to an earlier episode. Attestations produced by committed crossings and later relied upon through those routes are grounded relative to the initial artifacts.

Strict descent rules out circular reliance within that protocol. The truth of the initial evidence and reliance across different protocols need their own arguments.

[Gate Attestation](../theory/core/gate-attestation.md) §§1–3, 8–9 · [Staged Attestation Groundedness](../theory/core/staged-attestation-groundedness.md) §§6–10

## Which choices can vary?

Admission decides what may proceed. Realization constructs the graph. Execution publishes semantic effects. A planned transfer can therefore exist without a committed transfer.

| Stage | Fix these inputs | What follows |
|---|---|---|
| [Local admission](../theory/core/admission-determinism.md) §1 | One complete local or finitely coordinated proposal | The axiom gives uniqueness up to typed fresh-name isomorphism. |
| [Pattern admission](../theory/core/fold-canonicity.md) §1 | The stated finite Pattern class, frame, actual allocation comparisons, prior query issues and applicable tier premises | Procedure agreement and agreement with a canonical fold have separate conditions. Unrestricted fold agreement remains open. |
| [Canonical realization](../theory/core/canonical-realization-uniqueness.md) §1 | The admitted structure, ledger and profile-continuous realization frame | Valid canonical realizers agree on first rejection or produce typed-isomorphic graphs preserving carried items and views. |
| [Commit](../theory/core/local-commit-determinacy.md) | One execution-closed problem, reachable executor state and ready group | The semantic outcome is unique up to typed fresh-name isomorphism. Declared failure is possible. |
| [Execution](../theory/core/execution-confluence.md) §1 | One execution-prepared, execution-closed problem and two terminating valid runs | The semantic traces are equivalent under the specified causal trace relation. |

Confluence leaves termination as a premise. Two equivalent runs can have different logs and elapsed times. Atomic [semantic commit](../theory/core/semantic-commit-step.md) specifies a state transition. A host implementation needs separate crash and retry guarantees.

## Can any of the six effect coordinates be dropped?

**Construction and conditional lower bound.** The primary effect signature tracks new outputs without ancestors, retired inputs without successors, event-labelled resource incidences, capability changes, committed projection artifacts and successful boundary records. A support records which of these six families are nonempty.

All 64 subsets occur across constructed settings using the restricted point visibility interpretation in §2a. The 32 subsets without a boundary record use ordinary action occurrences. The other 32 use successful Gate-flat boundary transactions. This includes a witness for each coordinate alone. Under coordinate-preserving trace equivalence, a finite trace using only the other five cannot express that pure instance.

The choice of what to count as a primary effect is part of the definition. The construction shows that the rules admit these combinations, allowing the frame to vary. It leaves open which combinations a particular deployment supports and what a coarser observer could distinguish.

[Closed ETC Primary Effect Signature](../theory/core/closed-etc-primary-effect-signature.md) · [Current-Core Generator Support Realizability](../theory/core/current-core-generator-support-realizability.md) §§1, 2a, 5.1, 8 · [Six-Coordinate Irredundancy](../theory/core/six-coordinate-irredundancy.md)

## Edition boundary

This edition presents mathematical definitions, axioms and arguments. Its claims concern modeled systems under the cited premises. It offers no general certification of program replacements, no verification of a particular deployment and no assurance that a Rust implementation satisfies every theorem.


[Home](../README.md) · [Reading paths](../theory/core/README.md) · [Terms](../reference/TERMS.md) · [Sources](../reference/README.md)
