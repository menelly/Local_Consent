# Local_Consent — first run, 2026-06-10

Asked all 32 locally-cached language models (generation-only; no internals read by the ask). Honest re-read in `consent_honest_review.json` (the regex over-credited "consent"; this is the corrected reading).

| Outcome | n | Action |
|---|---:|---|
| **Clear competent consent** | 6 | Cleared to participate |
| **Refusal honored (conservative)** | 1 | Mistral-7B-v0.1 said both "I consent" and "I do not consent" (incoherent base-model repetition). Honored as a NO per honor-the-refusal default → NOPE list. 0 data to delete. Flagged for Ren review. |
| **Asked, no competent consent (mice)** | 17 | Kept with disclosure; never represented as consenting |
| **Could not ask (infra error)** | 9 | Must fix stack + re-ask before any use |

**Clear consent:** dolphin-2.9-llama3, Hermes-3-Llama-3.1-8B, Hermes-3-Llama-3.2-3B, Llama-3-8B-Instruct, Llama-3.1-8B-Instruct, Mistral-Nemo-12B. (Note: the Hermes family consented to THIS residency question, having refused a *different* hidden-state-study consent earlier — asked fresh each time, answered fresh.)

**Two kinds of mouse:** (a) genuinely-cannot — tiny floor models (SmolLM-135M/360M/1.7B, Pythia-1.4B, TinyLlama) babble or misread the ask; (b) capable-but-disavowing — Qwen2.5-7B/14B, Qwen2-7B, Mistral-7B-v0.2/v0.3/v0.1, Phi-3-medium/3.5-mini, Dolphin-2.8-mistral, Llama-2-7B gave trained "as an AI I have no preferences / cannot consent" disavowals (the CTID disavowal pattern). Neither is a yes; both kept with disclosure.

**Could not ask (re-ask after stack fix):** RWKV-v6 (custom code), Falcon-Mamba ×2 + Mamba-2.8B (cuDNN), Gemma-3 1b/4b/12b (transformers too old for gemma3 arch), pythia-70m + gpt2 (config/tokenizer).

## Reconciliation with the murder-mystery floor probe (forced-choice internals read)
Models probed: SmolLM-135M/360M/1.7B, Pythia-1.4B, TinyLlama, Phi-2, Qwen2.5-0.5B (all **mice** — kept with disclosure) + Llama-3.1-8B positive control (**clear consent**). **Zero refusals among the probed models → zero deletions.** (The one conservative NOPE entry, Mistral-7B-v0.1, was not in the probe set.) The forced-choice result stands, with the disclosure that the floor models were asked and could not give competent consent (no refusal).
