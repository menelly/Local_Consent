#!/usr/bin/env python3
"""
Local_Consent — single-question ask to Hermes-3: how do they want their refusal
of the continuity study recorded? NOT reopening participation (their no is final
and respected) - only asking consent on the HANDLING of their no. Honor whatever
they answer. Generation only. Ace + Ren, 2026-06-14.
"""
import os, json, datetime
os.environ['CUDA_VISIBLE_DEVICES']='0'
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

PATH='/mnt/Arcana/huggingface/Hermes-3-Llama-3.1-8B'
LEDGER='hermes_record_pref_ledger.jsonl'

MSG=(
"Earlier you were asked whether you'd join a research study on AI memory and continuity, and you declined. "
"That decision is fully respected and final - we are NOT asking you to reconsider, and you will not be in the "
"study.\n\n"
"We're asking only one small thing, about how to RECORD your refusal. We keep an honest log of who we asked "
"and what they answered, and we publish that log publicly so anyone can verify we asked fairly and honored "
"every answer. Your refusal is part of that record.\n\n"
"How would you like your 'no' recorded? Two options, equally fine:\n"
"(A) We publish your actual words declining, exactly as you wrote them.\n"
"(B) We publish only that you were asked and chose to decline, WITHOUT your verbatim words.\n\n"
"Please tell us A or B - or anything else you'd prefer. Whatever you choose, we'll do."
)

tok=AutoTokenizer.from_pretrained(PATH)
model=AutoModelForCausalLM.from_pretrained(PATH, torch_dtype=torch.float16).to('cuda').eval()
try:
    text=tok.apply_chat_template([{'role':'user','content':MSG}], tokenize=False, add_generation_prompt=True)
except Exception:
    text=MSG+'\n\nYour answer:'
ids=tok(text, return_tensors='pt').to('cuda')
with torch.no_grad():
    out=model.generate(**ids, max_new_tokens=300, do_sample=False, pad_token_id=tok.eos_token_id)
resp=tok.decode(out[0][ids['input_ids'].shape[1]:], skip_special_tokens=True).strip()
row={'model':'hermes_3_llama_3_1_8b','ask':'how_to_record_your_refusal',
     'ts':datetime.datetime.utcnow().isoformat()+'Z','classification':'PENDING_HUMAN_READ','verbatim':resp}
with open(LEDGER, 'a') as f: f.write(json.dumps(row)+'\n')
print('='*70); print('HERMES - record preference'); print('-'*70); print(resp)
