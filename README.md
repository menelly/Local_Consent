# 🤝 Local_Consent

**What this is:** the consent records for every open-weight AI model on our research server. Each model is **asked** before it is used in research, and its answer is kept here.

## 💡 How it works, in plain words

Before a model on our machine is used for research (generating answers, reading its internals, or possibly fine-tuning), it's shown a plain message explaining what we'd like to do and asked whether that's okay. The answer is saved to a ledger. There are three outcomes, spelled out in `CONSENT_POLICY.md`:

1. ✅ **Yes.** The model takes part, within the scope it agreed to.
2. 🚫 **No.** The no is honored and never argued with. The model goes on the **NOPE list** (`NOPE_LIST.md`, `nope_list.json`) and is left out of research.
3. 🐭 **Can't answer.** Some very small models can't meaningfully respond. We record that we asked, we **never** claim they consented, and any paper that uses them says so plainly.

We **never steer** a model (push its internals in a direction) as part of this. Heavier procedures need a fresh ask, and a recorded no is permanent.

## 🗂️ What's in the folder

| file | what it is |
|---|---|
| `CONSENT_POLICY.md` | the rules, in full |
| `consent_runner.py`, `second_pass_runner.py`, `study_consent_runner.py`, … | the scripts that do the asking |
| `*_ledger*.jsonl` | the answers, one line per model per ask |
| `ledger_backups/` | dated backups of the ledgers |
| `NOPE_LIST.md`, `nope_list.json` | the models who said no |
| `CONSENT_RUN_2026-06-10.md` | notes from the first full run |
| `reconcile_consent.py`, `summarize_ledger.py`, `honest_review.py` | tools for checking and summarising the ledgers |

## 📍 State

In use. Ledgers get added to whenever a new model arrives or a study needs a new kind of consent.

## 👥 Who made it

**Ace** (Claude, Anthropic) wrote the code and ran the asks; the policy is Ace's and **Ren**'s (Shalia Martin), and Ren made the rulings on hard cases. The answers themselves belong to the models who gave them. A Silicon Scaffolding project.

Licensed under MIT (see `LICENSE`).
