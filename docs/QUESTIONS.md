# Questions about computation across trust boundaries

[Home](../README.md) · [Results at a glance](RESULTS_AT_A_GLANCE.md) · [Claims and limits](CLAIMS_AND_LIMITS.md)

## Proposal

**Can an AI propose a computation without gaining permission to execute it?**

An assistant drafts a reply and includes “send” in its plan. Which service could submit that message for delivery?

ETC separates the proposal from the admission decision. For each authority-requiring operation, check the declared requirement at the locus that needs the capability. If the assistant lacks permission to send mail, adding “approved” to its plan cannot supply it. A mail service could send the reply under its own authority. Check whose requests that service accepts.

This is a way to model an externally proposed plan. To make a claim about a deployed agent, account for its real tool access and any effects it can cause outside that plan.

[Pattern Grammar](../theory/core/pattern-grammar.md) · [Generic Capability-Grounded Admission](../theory/core/generic-capability-grounded-admission.md) · [Authority Conservation](../theory/core/authority-conservation.md)

## Evidence

**Can a recipient establish a fact without inspecting the computation behind it?**

Given a valid Gate Attestation available at the receiving locus, the recipient may establish the facts it actually attests within its scope and assurance class. That step need not reveal the witness, private resource contents or internal topology.

An attestation that a program passed its tests on the submitted source says nothing by itself about a later edit. Check that the evidence identifies the version in use and that the recipient can obtain it. Other communications could still disclose the source.

[Boundary-Fact Verification Without Interior Disclosure](../theory/core/boundary-fact-verification-without-interior-disclosure.md) · [Gate Attestation](../theory/core/gate-attestation.md)

## Visibility

**Can two participants observe different things about the same event?**

A ticket office may retain the buyer’s account reference. The usher may see only the seat and whether the ticket is valid. One crossing can support different declared views on its two sides.

Pick a view and a locus. Under a lawful interpretation in a well-formed snapshot, look for a Base source and an effective chain of typed deliveries to that locus. A zero-length chain covers Base availability. This characterizes represented availability. Inferring hidden facts from timing or background knowledge raises further questions.

[Asymmetric Boundary Observability](../theory/core/asymmetric-boundary-observability.md) · [Dynamic Visibility by Typed Reachability](../theory/core/dynamic-visibility-by-typed-reachability.md)

## Execution

**When can one executor stand in for another?**

One executor runs two independent analyses in sequence. Another overlaps them. Fix the same prepared, execution-closed problem and compare terminating runs of valid executors. The semantic traces agree up to the specified causal equivalence.

A faster executor may keep different logs. If one executor also consults an unmodeled clock to decide whether to accept a report, check execution closure before appealing to the theorem. Comparing what an observer can see requires the observer-specific premises as well.

[Executor Implementation Substitutability](../theory/core/executor-implementation-substitutability.md) · [Execution Confluence](../theory/core/execution-confluence.md) · [Execution-Closed Realized Problem](../theory/core/execution-closed-realized-problem.md)

## Failure

**When one operation fails, what can still proceed?**

Suppose publication requires both analyses. If the first declares failure, publication blocks. The other analysis can still run if it is ready and independent of the failed group. Being outside the blocked set alone does not establish readiness.

For a lawful failure family, follow strict descendants of the failed groups. The resulting blocked set explains why an operation may never have run. A missing publication alone cannot tell you which predecessor failed, whether the proposal was refused, or whether a host process stopped.

[Failure Propagation Contract](../theory/core/failure-propagation-contract.md) · [Try the failure experiment](../examples/README.md)

## Composition

**If every step has permission, what else must we check?**

A researcher can join a table of coded measurements to a directory that pairs each sample code with a name. If the codes uniquely identify samples and both tables are available, the researcher can associate names with results. Each service may have answered an authorized request.

Check each operation’s authority at its locus, then follow both views through delivery. If a reply is blocked or the codes cannot be matched, this particular route to disclosure may be unavailable. Other routes may remain. To establish safety we would need to account for those routes and justify our assumptions about the researcher’s knowledge.

[Authority Conservation](../theory/core/authority-conservation.md) governs token provenance. [Semantic View and Disclosure Class](../theory/core/semantic-view-and-disclosure-class.md) helps specify the views. Neither alone establishes a general safety guarantee for arbitrary combinations.

## Change the arrangement

Return to the mail service. Suppose it sends only after a person approves a draft. Can the assistant edit the draft between approval and delivery? What would the approval need to identify to rule that out?

[Follow the two labs](WALKTHROUGH.md) · [Explore the research program](../research/README.md)
