[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Gate Query Transport Realization

## 1. Purpose

A logical Gate query does not determine how a deployment obtains its bounded
verdict.

A **Gate Query Transport Realization** relates a finite Logical Gate Query
Family to local evaluation, cache, dispatch, retries, batching, receipt evidence,
returned results, and bounded operational-effect claims.

## 2. Realization frame

A Gate query transport realization frame `Delta_Q` fixes finite deployment-relative interpretation:

```text
EpisodeId namespace;
evaluator invocation boundary;
local trust boundary;
destination identities or classes;
transport adapters;
cache namespaces and validity rules;
batch and retry vocabularies;
receipt and result evidence formats;
operational-effect classes;
and trust roots or verification procedures.
```

## 3. Occurrence references

Every realization event links to one or more logical Gate query occurrences,
directly or through represented members. Each link designates one occurrence
by its existing scoped reference

```text
ε̂ = (η,e) : GateEvaluationRef.
```

If an encoding repeats the episode as part of an occurrence link, the repeated
value must equal `episode(ε̂)` for that link. Under typed renaming it follows
the episode component of the reference. No common episode is required across
the links of a batch.

Within an event, each carried Gate query and each returned or cache-resolved
Gate result is bound to exactly one linked occurrence. For a local evaluation
or dispatch attempt, the occurrences bound to its carried queries are exactly
the occurrences it links. Several carried copies or attempts may represent
the same logical query. A partial return attributes results only to the
occurrences bound to those results. Bindings may be kept by the caller
outside the payload. A link or binding alone establishes no remote fact.

## 4. Realization events

A finite realization package may contain:

```text
InvokeHandoff;
LocalEvaluation;
CacheResolve;
DispatchAttempt;
RetryFamily;
BatchEnvelope;
ReceiptRecord;
ReturnEvent;
TransportFailure;
OperationalEffectRef.
```

One logical occurrence may have zero external dispatches, one dispatch, or
several retry attempts. Attempts in a retry family realizing one occurrence
link to that same occurrence. A batch envelope links through its members to
the occurrences they represent. The set of linked references alone determines
neither attempt multiplicity nor the binding of individual batch members.

## 5. Caller-grounded facts

The caller may directly establish:

```text
request preparation;
invocation handoff;
local cache use;
local evaluation;
local transport acceptance or failure;
bytes received locally;
and caller-local accounting.
```

These facts do not by themselves establish remote receipt, processing, logging,
billing, storage, or rate-limit mutation.

## 6. Externally established facts

A remote fact enters a protected realization only through:

```text
accepted acknowledgement or attestation;
protocol entailment;
trusted registry resolution;
or internalized modeled state.
```

Every such fact has status:

```text
EstablishedAbsent;
NotEstablished;
EstablishedPresent.
```

Absence of evidence is not evidence of absence.

## 7. Payload validity

For each query carried by a local evaluation or dispatch, the payload for
that query must decode under the declared transport framing to exactly the
access-closed effective evaluator view of the linked occurrence.

For a batch, apply this rule to each query-bearing member after decoding
any shared representation. Sharing an encoding does not permit evaluation
of one member to use data outside that member's declared view.

The declared framing must account for the entire local evaluation or
dispatch payload, including any shared representation. It may contain only
the encodings of the carried Gate queries and the declared transport
metadata described below. This restriction also covers content that a
decoder ignores or discards.

Transport metadata may add declared routing, cryptographic, batching, retry, or
correlation fields. It may not add undeclared semantic query content or leak
procedure-local fresh identifiers.

## 8. Retries

Every attempt in a retry family realizing one logical occurrence must
preserve the same semantic query input and snapshots. An attempt may
fail without supplying a verdict. Every bounded result supplied for that
occurrence must agree with its single bounded semantic result.

For a batched attempt, apply these conditions to the members representing
that occurrence.

Attempt multiplicity remains represented for policy comparison.

## 9. Batching

A batch may realize several logical occurrences only when member identity
and result binding are preserved. Each query-bearing member in the decoded
batch designates one logical occurrence. Members may belong to different
episodes even when their local evaluation names have the same spelling.

A batch shared across episodes can serve several logical families. For each
admission judgment, its completed family still contains only occurrences of
its fixed episode. Sharing an envelope neither adds occurrences to that
family nor changes its constructor-forced precedence.

For members with equal declared inputs and snapshots, the same obligation
resolution and the same declared verdict function, the bounded verdict
values agree. This equality does not permit exchanging occurrence-specific
references or dropping result bindings.

For such members, per-occurrence attribution of receipt, processing, billing,
or logging is only caller-grounded or protocol-entailed unless external
evidence distinguishes the members. Caller-side attribution alone does
not establish the remote fact (§§5–6).

## 10. Transport failure

Transport failure is not automatically `NO`, `UNKNOWN`, or pre-query rejection.
A semantic mapping exists only when declared by the query contract.

If a transport failure resolves the logical query in a completed current
Core admission judgment, the declared mapping must yield a bounded verdict
satisfying Bounded Gate Verdict Interface §6. A declared pre-verdict abort
can be represented in the general logical vocabulary but cannot witness
transport realization of the Logical Gate Query Family of a completed
current Core admission judgment.

If an admission implementation crashes outside its represented contract
before a completed instrumented judgment exists, no claim is made that its
transport records realize the logical query family of such a judgment.
Any captured records remain implementation diagnostics.

## 11. Erasure

Forgetting the realization package leaves the Logical Gate Query Family and the
ordinary retained ETC semantics unchanged.

Transport realization creates no authority, Gate crossing, committed primary
effect, or current Typed Delivery by itself.

## 12. Reference ownership

The realization frame encodes an already-owned `GateEvaluationRef`; it does not own `EpisodeId` or invent the episode qualification. Transport retries, batching, or implementation correlation keys may vary only as representation details and may not change the semantic referent.

---

**Declared prerequisites**

[Episode Scope](episode-scope.md) · [Logical Gate Query Family](logical-gate-query-family.md) · [Logical Gate Query Occurrence](logical-gate-query-occurrence.md) · [Obligation Evaluator](obligation-evaluator.md) · [Outbound Gate Query View Boundedness](outbound-gate-query-view-boundedness.md)

**Used as a prerequisite by**

[Query Observation Policy](query-observation-policy.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
