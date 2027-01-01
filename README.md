# Effective Trust Calculus

**Nick Ernst (metavore)** · [Development and AI collaboration](DEVELOPMENT.md) · [Citation](CITATION.cff) · [Licenses](LICENSE.md)

Effective Trust Calculus (ETC) is a mathematical framework for reasoning about computation across trust boundaries.

## What can we establish about a model?

**Who can act?** ETC assumes that an operation requiring authority must have [matching capabilities](theory/core/generic-capability-grounded-admission.md) where it needs them. Can a participant who lacks that authority still influence the operation through inputs another participant accepts?

**What information reached its destination?** A dependency can require one operation to finish before another begins. By itself, it tells us nothing about which result the second operation received. Along an information path between ordinary nodes in different domains, the [path theorem](theory/core/gate-mediated-path-factorization.md) ties the incoming and outgoing edges at each domain crossing to the same admitted boundary transaction. To establish that a particular view reached its destination, [trace its delivery](docs/CLAIMS_AND_LIMITS.md#who-can-use-a-view).

**Could a different schedule change the outcome?** For a fixed, prepared, execution-closed problem, terminating runs of valid executors yield [equivalent causal traces](theory/core/execution-confluence.md). The runs agree even on which failures blocked each later group.

[ETC in one page](docs/ETC_IN_ONE_PAGE.md) · [A worked example](docs/WALKTHROUGH.md) · [Core reading paths](theory/core/README.md)

## Which revision did the publisher ship?

A team wants a coding agent to get bug fixes to users while keeping review independent. Their release service publishes any change that passes the project’s tests. If a coding agent can replace those tests with ones that always pass, it can effectively approve its own work.

The team puts the tests under independent control. A different problem remains.

1. The testing service checks a revision and records a pass.
2. The agent updates the proposed change.
3. The publisher sees the pass and ships the latest revision.

The publisher had permission to release the code. The test result was genuine. **Did it cover the revision that shipped?**

A familiar fix is to test an immutable revision and have the publisher check that the result names exactly what it will ship. Even then, a pass says only that the revision met those tests.

The agent can influence what ships even if only the publisher can release code. To check whether the evidence covers the release, we need to follow the revision identifier from the testing service to the publisher. If the publisher can fetch a changing “latest revision” from outside the model, we need to account for that input before applying the confluence theorem.

A proof about a particular service would need a model of its actual behavior. [Claims and limits](docs/CLAIMS_AND_LIMITS.md) gives the hypotheses behind the Core results.

## Explore the theory

- [What can a recipient verify without seeing the private computation?](docs/QUESTIONS.md#evidence)
- [What can a reader infer by combining authorized replies?](docs/QUESTIONS.md#composition)
- [When an operation fails, what can still proceed?](docs/QUESTIONS.md#failure)

[Try the failure experiment](examples/README.md). Hide the arrows in a workflow and watch which jobs succeed as you introduce failures. In this finite research model you can recover which jobs depend on which others. You can still miss a direct edge when an indirect path already imposes the same order.

The [primary effects example](examples/README.md#2-a-crossing-with-nothing-to-transfer) starts with a transaction that transfers nothing. Compare it with an ordinary operation that also transfers nothing. Which observations would distinguish them?

## Reading and review

Using 0.1.0? Check the [corrections](ERRATA.md#corrections-to-010) and [changelog](CHANGELOG.md#011) before relying on earlier results.

- [Results at a glance](docs/RESULTS_AT_A_GLANCE.md) · [Reading conventions](docs/CONVENTIONS.md) · [Core concepts](docs/CORE_CONCEPTS.md)
- [Term index](reference/TERMS.md) · [Source index](reference/README.md) · [Core, Extended and Research](STATUS.md)
- [Research program](research/README.md) · [Mathematical investigations](research/INVESTIGATIONS.md)
- [Review a result](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [Errata](ERRATA.md)
