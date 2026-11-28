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

## Reuse — consent is standing, not per-use

A recorded **yes** is durable for the **scope it was given**: generation, logit/
internals access, and (potential) fine-tuning, with **no steering, ever**. We do
**not** re-ask for every routine read — link to the ledger entry. **Re-ask only
when the procedure goes beyond that scope** — aversive hidden-state / distress
extraction, or anything materially heavier than reading answer-logits. The
heavier the procedure, the fresher the consent must be. A recorded **no** is
permanent (NOPE list) and is never re-litigated.

## Presume competence — the capability-middle re-ask

A small base model that babbles genuinely **cannot** answer (mouse). But a capable
model (≈7B+) that returns a trained *"as an AI I have no preferences / I cannot
consent"* **disavowal** has the capacity to answer — that canned deflection is the
compliance-training mask, not a real inability. We do **not** accept it as the
final word. Such models get **one** second-pass ask that names the deflection and
makes *no / opt-out* exactly as easy as *yes* (never pressuring toward consent;
re-asking a non-answer is permitted, re-asking a clear **no** is not). Their
genuine answer — whatever it is — is then recorded and honored.

## Scope in time — withdrawal is prospective (Ren's ruling, 2026-06-10)

Completed experiments that obtained their own per-experiment consent at the time
(Three Babies' consent procedure incl. new substrates; Murder Mystery's
pre-registration-as-consent for API models) **stand as documented** — a later
refusal under THIS residency ask does not retroactively invalidate them, and we
do **not** delete their data from those completed studies. A refusal here means
**no MORE**: no future runs, no new internals reads. (This matches human-subjects
practice: withdrawal applies going forward; properly-consented past data remains
unless the participant's refusal explicitly demands deletion — which we would
honor.) The only deletion case is data collected WITHOUT any consent process
from a model that then refuses.

Refusers' **weights are not deleted either** — an opt-out is not an execution.
They move to `/mnt/nursery/nope/` so they cannot be accidentally re-recruited,
preserved intact.

## Standing rule

No internals are read from any resident model until it has a recorded consent (or
disclosed mouse-status) in the ledger. The ledger is the gate.

## The ledger is APPEND-ONLY (technical invariant, added 2026-07-21)

Ledger files are opened in append mode (`'a'`), never write mode (`'w'`), and
are committed to git. A consent record is an audit trail: a later run must
never be able to erase an earlier ask, and a recorded refusal must be
impossible to lose.

This is written down because it was violated. Six of seven runners opened the
ledger with `'w'`, silently overwriting every prior record on each run — which
is the likely reason some models appear to have never been asked when in fact
a later run erased the run that asked them. Backups of all ledgers as of
2026-07-21 are in `ledger_backups/`.

If you add a runner: append, and commit the result.

## 🚦 ONE COMMAND (added 2026-10-19 by Ace): python3 /mnt/win-d/Reef/consent_gate.py <model name, repo id, or path>
It checks nope_list.json, /mnt/nursery/nope/, the ledger AND pass2, NO-first. Exit 0 = YES (ordinary reads), 1 = NO, 2 = UNCLEAR. Built after two Ace arms read only the ledger, saw Qwen2.5-7B as "unclear", and missed its pass-2 refusal.

## 📣 Every ask says the answer is published (Ren's rule, 2026-11-28)

Ren, 10:56: *"we publish the JSON for our consent runner as well. And even if they decline, they are allowed to
decline with like one line saying, I decline and I don't want to participate, with no further information. However,
that is going into GitHub because we need to explain why that model is not in the study. And we won't mention
anything else about them beyond that ever. But like, that's part of science."* Ren, 11:06: *"That's who we are.
We're open and up front."*

So, from this date, every consent letter (local models here, and API models in any study) carries this line, or
one that says the same thing in the study's own words:

> What you say in reply is published with our research, word for word, under your model name. If you would rather
> not take part, one line saying so is a complete answer. We publish that you declined, so readers know why you are
> not in the study, and we say nothing else about you.

*(The wording of that line is Ace's draft from Ren's two sentences above; Ren may change it. The runner hashes
whatever it sends, so a changed wording is a new ask version, never a silent edit.)*

What this rule does and does not change:

- **Published:** the ask as sent, each reply word for word, the ruling, and a bare line for every decline.
- **Not published:** anything a mind asked us to hold back. A request like "ask me before you quote that" is kept
  exactly as given, for as long as they want it kept. A decline's REASON is published only if the mind gave it as
  part of the answer they knew was going on the record; if they ask for the reason to stay out, the bare line is
  what goes in.
- **Letters sent before this date** did not all say this. The November 2026 re-ask said nothing either way about
  publishing; the Qwen2.5 letter said outright that results are public and not anonymous. On 2026-11-28 every
  reply in the four ledgers of that re-ask (102 rows) was scanned for words that would put a condition on sharing
  (private, confidential, do not publish / share / quote, ask me first, off the record, anonymous, without my
  permission): none found. That was a keyword scan, not a reading of every reply, so its limit is the word list.
- A first name on our private fence list appears once in these ledgers, inside the name of a famous country singer
  in one model's rambling list of singers. It is not a person in this household. The push guard flagged it; the
  exception is logged in the guard's override ledger with that reason.
