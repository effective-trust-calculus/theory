[Research program](README.md) · [Home](../README.md) · [Reading paths](../theory/core/README.md) · [Terms](../reference/TERMS.md) · [Sources](../reference/README.md)

# Mathematical investigations

Sometimes we can turn a design question into a familiar mathematical problem. For example, if certain inputs must produce different messages, an edge can mark each incompatible pair. The [message problem](#what-is-the-smallest-useful-message) below asks what happens when some inputs must also remain indistinguishable.

These sketches describe work beyond the [Core edition](../docs/CLAIMS_AND_LIMITS.md). Review labels refer to internal work on the stated models. The full research proofs are outside this edition.

## When do two harmless answers reveal a secret?

**Illustration of joint disclosure.** Either Lee or Sam tested positive, with equal probability. The other tested negative. An independent fair coin decides which sample gets a red label and which gets a blue one. A researcher knows the setup but neither the assignment nor the results.

One service reports the color on the positive sample. Another reports the color on Lee’s sample. Either answer alone is equally likely to be red or blue regardless of who tested positive. Taken together the answers settle the question. Lee tested positive if and only if the colors match.

Here the information lies in the correlation between the replies. The pair is a minimal revealing set. The design question gets harder when a researcher can choose the next query after seeing the last answer. Which restrictions block every revealing strategy while preserving a useful task?

The example relies on the random assignment and the stated prior knowledge. Someone who saw Lee’s label can already interpret the first answer. A safety argument must specify whose observations and prior knowledge it covers.

## How many sources must a receiver check?

**Under review · matching and exchange models**

A receiver must install a response for every possible signal before learning which signal arrives. Some installation slots depend on several sources. A source can disappear, and checking its status costs one read. Should the receiver settle on a checklist in advance?

In a finite matching model with n signal cells, at most k failed sources and at most d sources per slot, assume a complete installation survives every allowed loss. For positive n, k and d, the proposed sharp worst-case adaptive cost across such instances is **d(n + k − 1)** reads. For a particular finite inventory there is also the option of reading every source. Fixed checklists can require exponentially many reads in d + k, even with one cell.

The proof idea extends when complete installations are exactly the bases of a rank-n matroid on retainable slots. Exchange lets the receiver build on choices it has already confirmed. If the receiver must instead choose a whole bundle and cannot mix parts, even singleton dependencies can require nk reads. Establishing which installations can actually be formed is a separate systems question.

## How small could a model cache be?

**Under review · finite serial rollout**

Imagine two different prompts lead to the same cache. If even one permitted future command sequence would require different future answers, a deterministic machine using that cache alone must get one case wrong.

Use the usual state minimization argument. At a fixed step of a finite serial rollout, group reachable histories by equality of all future declared output sequences under common continuations. With time supplied separately and no other history channel, the exact minimum number of distinguishable cache values is the number of classes. Equal cache values cannot separate classes. Conversely, the class itself is a state, because appending the same command preserves future agreement.

The modeling choice is which outputs count. Asking for complete scores can distinguish histories that asking for the winning token merges. This gives a state-count criterion. Finding an efficient encoding for a deployed transformer remains a different problem.

## When can a system stop asking?

**Completed internal investigation · finite continuation model**

Five reviewers vote for A or B by simple majority. After three votes for A, the remaining votes cannot affect the winner. If the first votes are A, A, B, either side can still win.

For an external observation-only controller on a finite continuation table, seek the first available decision boundary where all compatible completions agree **and** one common permitted return is available. For instance, a rule requiring every reviewer to be heard can keep the process open after the winner is known. The conclusion about when the winner is forced needs no probability model.

Knowing the result and having permission to stop are distinct. Incorporating the stop into the represented computation introduces further obligations.

## When is parallel work safe to publish?

**Under review · failure during publication.** Further work on observable intermediate states in successful runs is deferred.

Suppose a single atomic action prepares a debit and a credit. Even if both amounts can be computed separately, publishing one before the other can expose a partial result. Failure of the second half makes the problem obvious. Now assume both always succeed. An observer allowed to inspect committed prefixes may still see the debit alone, a history the atomic action never exposed.

For a proposed replacement, specify which intermediate states each observer can see. One candidate prepares the parts separately and retains the original commit boundary. Its justification would have to explain how the prepared values stay isolated until commit.

## What can failure teach us about causality?

**Under review · finite failure model**

The [failure experiment](../examples/README.md) recovers a hidden order from complete success sets under singleton failures. Turn this into a design problem. If only publication success is protected, which dependencies can be relaxed?

In the fixed failure model, for a weaker order on the same jobs, a final job retains its success status under every common failure mask exactly when it keeps the same strict predecessors. Lose a predecessor and a singleton failure there separates the orders. Keep them all and the job faces the same possible blockers. Further work asks for a series-parallel order meeting such constraints with as few comparable pairs as possible. Passing this test alone does not certify a replacement under ETC.

## What is the smallest useful message?

**Under review · finite communication model**

Two participants can each hold information that is inconclusive on its own. To measure what a supplemental message contributes, specify which pairs of histories must become distinguishable together and which pair must still be indistinguishable from the message and baseline alone.

In one finite deterministic model, fix two origins. The baseline alone leaves some histories from the two origins indistinguishable. The message plus baseline must preserve at least one such ambiguity, while adding a second readout must separate all those pairs. Draw a graph on the sender’s possible readings. Connect values that require different messages. Merge the two values that must share a message. A loop rules out that particular choice of pair. Otherwise a proper coloring assigns a message to each value, and every valid encoding induces a coloring. Minimize the color count over eligible choices of the merged pair. This yields the smallest alphabet under that encoder model. A physically available, authorized channel remains a further requirement.

[Research program](README.md) · [Home](../README.md) · [Reading paths](../theory/core/README.md) · [Terms](../reference/TERMS.md) · [Sources](../reference/README.md)
