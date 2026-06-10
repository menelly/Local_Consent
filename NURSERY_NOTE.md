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
