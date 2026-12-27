# Research log · 27 December 2026

The program is ongoing. [Earlier records](../../paper/RECORDS.md) explain the distinction between a software release and a study. We preserved both positive and negative outcomes.

```mermaid
flowchart TD
    A[Reconstruct earlier failures] --> B[Separate policy from transport]
    B --> C[Check two synthetic labels]
    C --> D[Fix the 720-start comparison]
    D --> E[Grade the first question blind]
    D --> F[Short wording looks disruptive]
    F --> G[72 fresh starts with one condition changed]
    B --> H[Recognition across model families]
    H --> I[Format and reasoning limits]
    I --> J[Probe the first structured action]
    J --> K[Cross schema and tool structure]
    E --> L[Check saved objects and silent controls]
    G --> L
    K --> M[Check compliance and model-visible cost]
    L --> N[Compare with the release]
    M --> N
    N --> O[Preserve the default and document limits]
```

## Decisions in order

1. We read archived reports, including abandoned prototypes. The historical extraction distinguished a correct first action from a usable file, and individual worlds from family pairs. We checked disputed counts against the original tables. The [working paper](../../paper/) documents the cross-disciplinary review.
2. A Gemini 4 Neon methods critique suggested an integrated policy and send path, plus a short-instruction control. In two unscored plumbing trials a split host could ask directly without first consulting policy. We kept that possibility observable.
3. We recorded the [primary design](PLAN.md) and input digests before scoring. All roles used an isolated local stdio fixture with the same save path. The CLI version was 0.177.4. Service timing includes startup. The primary panel used up to twelve workers. A separate four-worker follow-up overlapped later collection.
4. In parallel, we fixed a [text packet](TRANSFER.md) for cross-model recognition. Some answers did not parse or exhausted the allowed output. An API request hit a client deadline. We recorded it as unavailable and increased the deadline for unattempted requests only. We did not retry errors. The key and account information are outside the public experiment.
5. We added a [first-action probe](FIRST.md) after observing the packet issue. The combined tool changed immediate behavior on a settled request. A second Gemini 4 Neon critique identified confounding by interface structure and suggested the [crossed comparison](FACTORIAL.md). We held the instruction fixed across its four arms.
6. After an interim inspection of the first 384 primary rows, we wrote a separate [short instruction experiment](CONDITION.md). It tests whether a command to ask one question sounds like a quota. This selection was exploratory. The main trial stayed unchanged.
7. Two masked reader contexts classified distinct first questions in mixed batches. We retained both judgments, checked exact final objects independently of their wording and compared the primary and permissive grades. The complete [data guide](DATA.md) describes the scope of verification.
8. We kept the default routing tool read-only. The [optional adapter](../../docs/host.md) requires a trusted host. Open-only schemas, automatic permission handling, unconditional questions and a second reviewer are not enabled in the release.

## What would change our recommendation?

Fresh, consent-based work in which the same interaction reduces a person's total effort, preserves actual use and honors prior decisions. The scripted channel cannot establish that. A future study should count late answers, decline and abandonment, and measure the time the requester spends correcting the artifact.
