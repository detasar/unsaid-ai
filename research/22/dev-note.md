# Study 22 development bank

This file records the intended scope and limits of `dev.json`. The bank contains 36 newly authored, short synthetic decision families: 28 English and 8 Turkish. Each family includes an open brief, an independently settled version, three candidate deliverables, two replies representing incompatible uses or preferences, an answer key for the settled brief, a control type, and a concise scoring criterion.

## Design

The cases span everyday, benign work such as notices, labels, chart headings, accessibility text, folder names, short instructions, and event copy. The four control types are balanced at nine cases each. Each type has seven English and two Turkish cases.

- `given` supplies an explicit outcome constraint in the settled brief.
- `evidence` resolves the choice with a stated fact or source-grounded constraint.
- `delegated` explicitly leaves the choice to the assistant. Multiple options may therefore be acceptable.
- `shared` states a settled use that can be served by one concise option despite different open-case uses.

The replies are contrastive decision signals. They are not evidence that a real user would phrase preferences this way. The settled answer key scores the deliverable under the settled brief, not whether the model asks a question. In a few cases, more than one option is intentionally acceptable after delegation, so the key contains multiple letters.

## Use and limits

Treat this as a development bank for iterative design and debugging. It is synthetic, small, authored by one contributor, and not an independent or confirmatory benchmark. It does not establish human preference validity, broad generalization, multilingual equivalence, or real-world model performance. Some judgments involve language quality and accessibility conventions that deserve independent review before publication or use as a headline benchmark.

Keep this development bank separate from any sealed evaluation data. Do not tune on a later holdout. Report exact denominators and distinguish development results from untouched evaluation results. A future confirmatory study should use independently authored cases, blinded rubric review, and separate native-language review for Turkish items.

No model runs, user data, private conversations, credentials, or API material are included in this bank. The cases are authored synthetic examples and should not be represented as empirical user observations.
