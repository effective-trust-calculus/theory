# What becomes possible under constraints?

[Home](../README.md) · [Mathematical investigations](INVESTIGATIONS.md) · [Edition status](../STATUS.md)

If a task is impossible under the current rules, would it help to grant a permission, reveal a fact or divide the work differently?

The following experiments are proposals. The linked investigations describe work at different stages of review.

## Effective agency

A robot can open either locker in a mailroom. Its instructions are to deliver a package to the correct one, and it cannot tell which that is. A dispatcher knows where the package belongs but cannot open either locker.

Allow the dispatcher to send the destination to the robot. Then keep the robot’s information fixed and vary what it can open. For each arrangement, list the tasks the robot can guarantee across all possible destinations.

## Cooperation without pooled trust

Now suppose the dispatcher must keep the customer’s identity private. Would the locker choice itself identify the customer? Specify what the robot already knows and which possible histories it must still be unable to distinguish. Look for the smallest message that permits delivery under those conditions.

[The minimum-message problem](INVESTIGATIONS.md#what-is-the-smallest-useful-message)

## Compositional safety

A planner can ask several services for help and use each answer to choose the next question. Each service follows its own rules. Which protected facts can the planner learn?

Find minimal sets of replies that settle a protected question. Then ask whether a change to the interfaces can block every revealing strategy while still letting the planner do its job.

[When do two harmless answers reveal a secret?](INVESTIGATIONS.md#when-do-two-harmless-answers-reveal-a-secret)

## Governed AI agents

An assistant may draft a message but lacks permission to send it. Compare a direct send, a request to an authorized service and a request that carries approval for an outdated draft. Track what the assistant can cause through every tool it can actually use.

[Proposal and permission](../docs/QUESTIONS.md#proposal) · [When can a system stop asking?](INVESTIGATIONS.md#when-can-a-system-stop-asking)

## Constructive assurance

A producer can establish a fact, yet a downstream service may have no way to act on it. Give the service the right evidence in the wrong form, then the right form without a delivery path. Find the smallest change that enables the next step while preserving the stated protections.

[A worked example](../docs/WALKTHROUGH.md) · [Preparation under source loss](INVESTIGATIONS.md#how-many-sources-must-a-receiver-check)

## Semantic debugging and certified repair

A proposed repair produces the right final balance. Could someone see a debit before the corresponding credit? Compare alternative arrangements under a fixed authority budget. Reject any repair that exposes a partial commit forbidden by the original action, then rank the remaining candidates by cost.

[Parallel work and publication](INVESTIGATIONS.md#when-is-parallel-work-safe-to-publish) · [Failure and causal order](INVESTIGATIONS.md#what-can-failure-teach-us-about-causality) · [Extended](../theory/extended/README.md)
