# ETC in one page

The stage manager says she sent the cue. The lighting operator says he received it. Why is the stage still dark?

Effective Trust Calculus (ETC) gives us a way to describe a computation when different participants control different parts of it. Suppose the stage manager can send cues across a trust boundary and only the lighting desk can change the lights.

## Admission (K)

The plan calls for a cue to cross the boundary and for the desk to run a lighting sequence. ETC calls a proposal of this kind a **Pattern**. To check it, we need to know where each operation takes place and what it requires there.

For instance, a desk in rehearsal mode might be able to verify the cue while lacking permission to run the sequence. The admission ledger records the decisions about the proposed work and the resources committed to planned uses.

## Realization (R)

Realization builds a graph from the admitted work and its ledger. A dependency can require the desk to wait for the crossing to finish. A different part of the graph specifies what the desk is due to receive.

A **Gate** in the proposed work specifies the rules for crossing the boundary. Compare a plan that sends a complete lighting sequence with one that sends only a cue naming a sequence already loaded. Both can impose the same order. Only the latter depends on the desk having the right sequence on hand.

## Execution (E)

In the execution model, operations grouped for commit take a single atomic step when ready. A group can succeed or declare failure. Its failure can block later work.

Suppose the crossing and lighting operation belong to separate commit groups. The cue crosses successfully, the operator receives it, and the desk’s operation then fails. The earlier crossing remains part of the history. If we knew only that the stage was dark, we could equally well suspect an abort before the crossing committed.

## What can the stage manager make happen?

For this comparison assume reliable delivery, a working desk, the right sequences on hand and no other way to trigger them. The manager can choose any cue on the list and the desk has permission to run them all. On an automatic desk, sending a cue suffices to start the sequence. Add a confirmation button and give the operator discretion to refuse. The manager can still send exactly the same cues. She can no longer guarantee that the sequence starts.

This conclusion depends on how we modeled the controls. A manual override would give us another route to check. To say whether the stage actually lights up, we also need to connect the desk’s modeled operations to the equipment.

## About the name

A question about *trust* is often a question about reliance. What must another participant do, or refrain from doing, for a guarantee to hold? Can we rely on them for less without taking more control over what they do?

*Effective* has several intended readings. We’re interested in what participants can effectively accomplish, when different arrangements are in effect equivalent, and which computational effects they produce.

*Calculus* refers to the mathematical rules we use to describe computations, compose them and reason about their behavior.

[Follow a worked example](WALKTHROUGH.md) · [Explore other questions](QUESTIONS.md) · [Read the results](RESULTS_AT_A_GLANCE.md) · [Home](../README.md)
