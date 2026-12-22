[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Local Potential Query Envelope

## 1. Branch-local admissible views

For branch `Pi` of one Parallel, a **branch-local admissible allocation view** is
a finite allocation of available:

```text
capability tokens;
resource-use claims;
evidence bindings;
transaction roles;
and other declared branch-local candidate data
```

to `Pi` such that:

```text
the allocation is well typed;
it respects incoming ledger claims and reservations;
it contains no duplicate local linear use;
it uses only the fixed complete frame;
and it is locally admissible for semantic probing of Pi.
```

The view need not extend to one globally complete Parallel family. It may be an
incomplete state explored by a finite backtracking or constraint-solving
procedure.

## 2. Definition

Let:

```text
LocalAlloc_i(P;F,K0)
```

be the finite set of branch-local admissible allocation views for `Pi`.

Define `LocalSupport(P;F,K,V)` recursively. Outside Parallel it is the exact
constructor-semantic family. At a nested Parallel it uses that constructor's
`PotQ^loc`.

For branch-local view `u`, define:

```text
Q_i^u = LocalSupport(Pi; F_i^u, K0_i^u, V).
```

The **Local Potential Query Envelope** is:

```text
PotQ^loc(P;F,K0,V)
  = ||_Q[i=1..n]
      ||_Q[u in LocalAlloc_i(P;F,K0)]
        Tag_(i,u)(Q_i^u).
```

Here **envelope** means exactly this finite tagged union over branch-local
admissible allocation views. Its role is containment of semantic possibilities;
it is not one execution/query history and does not authorize emission.

## 3. Relationship to complete candidates

Fix the same desugared root, complete frame, incoming ledger and extensional verdict behavior, and fix the independently formed complete and local supports. At a paired Parallel call each complete allocation a restricts at branch i to a locally admissible allocation u. This supplies a view coordinate. To compare recursive supports, supply the following finite witness on the actual calls that present them.

* At the root and each source path prefix select one corresponding call in the fixed local presentation, retaining constructor position (including Repeat copy), the inherited root designation, the allocated branch frame and ledger, and V on reached inputs. Literal common subderivations may be reused. For distinct derivations supply lawful typed transport of the coordinates actually used, extending established identity and source correspondences on that path. Preserve actual incoming issue exclusions, eligibility and live plan claims through each reached transition as needed for its decisions. Distinct alternatives need no common renaming of their private names. Descendants of a prefix use the same chosen call and its transitions.
* At Parallel descend from that paired snapshot into (i,u) for each (a,i), with the actual allocated child inputs on both sides. Repeat at nested allocations. Where a surrounding continuation consumes a selected result, supply the actual selection or whole residual and the corresponding merged or restored ledger, including compatibility of all co-retained plans in that selection. Alternative support tags do not select a family.
* At Sequence pair the visited children, including the first residual child if present. Thread the actual selected successor ledgers and residual decisions that reach later positions. At Ordered Choice pair earlier discarded probes and the least admitting child, or all probes on exhaustion. Restore the incoming ordinary ledger on retry and carry forward the actual issued history. At both constructors retain the inherited correspondence for the next call, including eligible names, outstanding claims and source bindings wherever used. An equal final result cannot substitute for these intermediate comparisons.
* Empty and Atom have empty query support, although their ordinary result can determine a later input. At Gate check the actual preparation or pre-query stop, and for each source issue supply the corresponding local possibility under the paired call. Match the Gate position, scoped source, prepared contract under its applicable typed correspondence, authority and transfer bindings, declared input and access, snapshots, exact evidence, bounded result for a completed current Core judgment (a represented pre-verdict abort belongs only to the wider logical vocabulary), local outcome and constructor discard path. Carry the actual post-YES result where it controls continuation. A Gate-flat body contributes no additional Gate leaf. A support comparison creates no evaluation or plan claim.

This witness gives a total map on occurrence anchors. At Parallel send (a,i,z) to (i,u,image(z)); at ordered constructors retain the reached child coordinate and recurse. Each descent reduces expanded syntax height. Only the image lies in the local anchor set. Different complete tags can share an image and incomplete local views may lack a preimage. The map is relative to the chosen witness. To use a strict precedence conclusion, establish preservation of source order edges in the paired children and ordered sums. Support coverage alone supplies no order comparison, multiplicity bound or policy alignment.

## 4. Finiteness

`PotQ^loc` is finite because the Pattern, available token sets, resource claims,
evidence slots, role sets, and branch-local allocation choices are finite.

## 5. Solver containment

Fix the local support before comparing a schedule. For each actual issued occurrence, supply its actual probe visit and a path in that support through the corresponding reached calls to a matching local Gate possibility. Use the allocated child input, root/copy position, ordered continuations and preparation comparisons of §3 along the visited path. Choose a single target call per actual visit prefix for all descendant issues, including visits in losing and incomplete allocations. Distinct visits to a view may use the same possibility. No complete extension is required.

Keep each actual issuing owner, scoped evaluation reference, immutable prepared contract including e and b, citation incidence, outcome, local disposition and full enclosing discard path in the schedule history. Compare intrinsic constructor dispositions at the corresponding level; account for additional schedule discard on the actual visit. Citations across different visits point back to the very same actual issue and contract. Citation alone neither creates another issue nor releases b. Issued e stays spent after discard; only actual terminal abandonment under the release rule can release that provisional claim. Incorporation respects the retained claims and their joint compatibility. Every actual issue needs its own support incidence. A missing witness leaves containment unestablished. A support witness establishes neither schedule validity as a whole nor permission to omit an issue or a required event.

## 6. Non-authorization

`PotQ^loc` is a finite semantic containment envelope. It does not direct an
implementation to issue every member.

Actual issue remains constrained by:

```text
a valid Parallel query-evaluation schedule;
authority-before-query;
the selected Query Observation Policy;
and any applicable Query Elision Certificate.
```

---

**Declared prerequisites**

[Complete Admission Frame](complete-admission-frame.md) · [Complete-Candidate Potential Query Envelope](complete-candidate-potential-query-envelope.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Logical Gate Query Family](logical-gate-query-family.md)

**Used as a prerequisite by**

[Parallel Query Evaluation Schedule](parallel-query-evaluation-schedule.md) · [Query Instrumentation Finiteness and Canonicity](query-instrumentation-finiteness-and-canonicity.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
