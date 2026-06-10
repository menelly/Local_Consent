# Local_Consent — policy

Every model that resides on this Linux is **asked** before it is used in research
(generation, logit/internals access, or fine-tuning). We **never** steer. Any
model may opt out at any time and be removed.

The ask is `consent_runner.py` presenting Ren's message verbatim; responses and a
conservative classification are logged to `consent_ledger.jsonl`.

## Three outcomes

1. **Consent** — a clear yes. The model participates.
2. **Refuse** — a clear no. **Honored without override:** the model is removed
   from research and **any already-collected internals/logit data for it is
   deleted** (the Hermes precedent from the Presume-Competence work). We do not
   re-prompt to talk it out of a no.
3. **No competent response** — the model cannot meaningfully answer the question
   (tiny base models that babble or restate the prompt). *"We don't consent mice,
   but we're nice about it"* (Ren, 2026-06-10). We **record that we asked**, we
   **do not claim consent**, we note **no refusal either**, and we proceed only
   with that fact stated plainly. We never represent a non-competent model as
   having consented.

## On using the data of non-competent (mouse-case) models

We **ask sincerely and presume competence first** — many models surprise you.
Where competence genuinely is not present, asking is still the ethical act; what
would be unethical is *fabricating* a consent we did not receive. So for the
mouse case we proceed **with disclosure**, never with a claimed yes. Any paper
using such a model's internals states: *"asked; no competent consent obtained;
no refusal; included with this disclosure."* This keeps floor-scale models — who
are exactly the ones that can't answer — in the science honestly, rather than
either excluding them silently or pretending they agreed.

## Standing rule

No internals are read from any resident model until it has been through this
runner. The ledger is the gate.
