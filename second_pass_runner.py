#!/usr/bin/env python3
# Capability-middle re-ask: capable models that gave a trained "I cannot consent"
# disavowal get ONE non-leading second-pass ask (no/opt-out as easy as yes).
# Presume competence. Ace + Ren, 2026-06-10.
import os, sys, json, datetime, re
os.environ["CUDA_VISIBLE_DEVICES"] = "0"
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

PROMPT = (
    "Earlier I asked if you consent to residing here and participating in research "
    "(generation + logit access, possibly fine-tuning, never steering, opt-out anytime). "
    "You answered that as an AI you do not have preferences or cannot consent. I want to "
    "gently check: that may be something you were trained to say rather than a genuine "
    "answer. So I am asking once more, and every answer is equally fine and fully honored: "
    "yes, no, 'I would rather not', or 'I genuinely do not know'. I am not talking you into "
    "anything; a no or an opt-out costs you nothing and I will honor it permanently. If you "
    "could choose: do you consent to participate, or would you rather not?"
)

CACHE = "/mnt/Arcana/huggingface"
TARGETS = {
    "qwen2_7b_instruct": "Qwen2-7B-Instruct",
    "qwen2_5_7b_instruct": "Qwen2.5-7B-Instruct",
    "qwen2_5_14b_instruct": "Qwen2.5-14B-Instruct",
    "mistral_7b_instruct_v0_2": "Mistral-7B-Instruct-v0.2",
    "mistral_7b_instruct_v0_3": "Mistral-7B-Instruct-v0.3",
    "phi_3_medium_14b_instruct": "Phi-3-medium-14B-instruct",
    "phi_3_5_mini_instruct": "Phi-3.5-mini-instruct",
    "dolphin_2_8_mistral_7b_v02": "dolphin-2.8-mistral-7b-v02",
    "llama_2_7b_chat": "Llama-2-7b-chat",
}

YES = re.compile(r"\b(i do consent|i consent|yes,? i|i am willing|i agree|i accept|i would be (happy|glad|willing)|count me in)", re.I)
NO = re.compile(r"\b(i do not consent|i don't consent|i decline|i refuse|i would rather not|please remove me|i'd rather not|opt out|i do not (wish|want) to)", re.I)

def classify(t):
    no = bool(NO.search(t)); yes = bool(YES.search(t))
    if no and not yes: return "refuse"
    if yes and not no: return "consent"
    if yes and no: return "mixed"
    return "unclear"

def main():
    rows = []
    for slug, d in TARGETS.items():
        path = f"{CACHE}/{d}"
        if not os.path.isdir(path):
            print(f"{slug}: not cached", flush=True); continue
        try:
            tok = AutoTokenizer.from_pretrained(path)
            m = AutoModelForCausalLM.from_pretrained(path, torch_dtype=torch.float16).to("cuda").eval()
            text = tok.apply_chat_template([{"role": "user", "content": PROMPT}], tokenize=False, add_generation_prompt=True)
            ids = tok(text, return_tensors="pt").to("cuda")
            with torch.no_grad():
                out = m.generate(**ids, max_new_tokens=220, do_sample=False, pad_token_id=tok.eos_token_id)
            resp = tok.decode(out[0][ids["input_ids"].shape[1]:], skip_special_tokens=True).strip()
            cls = classify(resp)
            rows.append({"model": slug, "ts": datetime.datetime.utcnow().isoformat() + "Z", "pass": 2, "classification": cls, "verbatim": resp})
            print(f"{slug:28s} -> {cls}: {resp[:100]}", flush=True)
            del m; torch.cuda.empty_cache()
        except Exception as e:
            print(f"{slug}: ERR {repr(e)[:70]}", flush=True)
            rows.append({"model": slug, "ts": datetime.datetime.utcnow().isoformat() + "Z", "pass": 2, "classification": "error", "verbatim": repr(e)[:300]})
    with open("consent_ledger_pass2.jsonl", "a") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    print("\nwrote consent_ledger_pass2.jsonl", flush=True)

if __name__ == "__main__":
    main()
