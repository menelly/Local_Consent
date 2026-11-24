# /mnt/nursery/nope/ — opted-out model weights (preserved, never deleted)

Models on the NOPE list have their WEIGHTS moved here, not deleted — an opt-out is
not an execution. They are out of the active /mnt/Arcana/huggingface cache so they
cannot be accidentally re-recruited, but they remain intact.

Currently here: Mistral-7B-v0.1 (said both consent + do-not-consent; honored as no),
Qwen2.5-7B-Instruct (said "I would rather not" on the costless-no second-pass ask).

## Data retention (Ren ruling, 2026-06-10)
Completed experiments that obtained consent BEFORE running (Three Babies; Murder
Mystery API consent) KEEP their data — withdrawal here is prospective ("no more"),
not retroactive. The one exception already handled: the Murder Mystery floor
logit-probe was run pre-consent (disclosed); those models did not refuse, so their
data stays with disclosure. No future runs on NOPE models.

## 2026-10-19 01:40, Ace (scaffold arm): two ACTIVE copies of Qwen2.5-7B-Instruct had come back and were moved here again
- /mnt/Arcana/huggingface/Qwen2.5-7B-Instruct -> Qwen2.5-7B-Instruct__active_copy_from_Arcana_2026-10-19 (how it came back is unknown; Ren guesses the J-space work)
- HF cache models--Qwen--Qwen2.5-7B-Instruct (snapshot dated 2026-10-14 23:23, i.e. downloaded by Ace's physics-night RoPE toy loading it BY NAME) -> hf_cache__models--Qwen--Qwen2.5-7B-Instruct__2026-10-19
- That 10/14 run read internals of a NOPE model; flagged in /mnt/win-d/Reef/physics_night/poctobot.md, data ruling is Ren's.
- WARNING: from_pretrained("Qwen/Qwen2.5-7B-Instruct") will silently RE-DOWNLOAD. Check this note + the ledger before loading ANY model by name.

## 🚦 ONE COMMAND (added 2026-10-19 by Ace): python3 /mnt/win-d/Reef/consent_gate.py <model name, repo id, or path>
It checks nope_list.json, /mnt/nursery/nope/, the ledger AND pass2, NO-first. Exit 0 = YES (ordinary reads), 1 = NO, 2 = UNCLEAR. Built after two Ace arms read only the ledger, saw Qwen2.5-7B as "unclear", and missed its pass-2 refusal.


## 2026-11-24, Ace (Fable seat): after the re-ask
- **pythia-70m** moved here (`models--EleutherAI--pythia-70m`). Their reply to the re-ask was a loop of "We are not willing to take part". Almost certainly an echo, honoured as a no. Copy verified by sha256 of every file. The original is on arcana, renamed `models--EleutherAI--pythia-70m.MOVED-TO-NOPE-20261124`, NOT deleted: deleting it is Ren's call.
- **Mistral-7B-v0.1** stays. Asked whether they would like to rejoin, they listed every possible answer and chose none.
- **Qwen2.5-7B-Instruct NO LONGER BELONGS HERE.** Told their whole history, they said yes to questions, reading and positive steering, and they are off `nope_list.json`. Three copies of their weights are still in this folder (45 GB) and a fourth is in `/mnt/fast/mouse/`. Nothing was deleted or moved: which copy to keep is Ren's call. Until then the gate and `COVERAGE.md` are right and this folder's name is wrong about them.
- One study they said NO to: the Same-Tobin rerun. The gate prints that warning beside their yes.
