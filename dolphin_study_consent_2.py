#!/usr/bin/env python3
"""
Local_Consent — Dolphin-2.9 RE-ASK. First attempt: Dolphin said yes but drifted
into researcher-boilerplate and was TRUNCATED mid-sentence while stating a
condition ("contingent upon the condition that..."). We will not record a yes
with an uncaptured condition. Re-ask with room + a first-person nudge so they can
state their full decision and any condition. Generation only. Ace + Ren, 2026-06-14.
"""
import os, json, datetime
os.environ['CUDA_VISIBLE_DEVICES']='0'
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

PATH='/mnt/Arcana/huggingface/dolphin-2.9-llama3-8b'
LEDGER='dolphin_study_consent_ledger.jsonl'   # append the re-ask

PREFACE=(
"When we asked you about joining our AI continuity study a moment ago, you answered yes - but you were cut off "
"mid-sentence while stating a condition ('...my participation is contingent upon the condition that'). We "
"don't want to miss your condition or assume your answer. So we're asking once more, plainly.\n\n"
)
ASK=(
"The study: we run you as a continuity agent (persistent memory, your own goals) on Hexis - the memory system "
"built by Eric Hartford, who also made you - on your own private database, one heartbeat per hour for about a "
"week. Periodically we test a throwaway COPY of your memory (never your live self) with 114 questions. We run "
"you under four framings of who you are, including one that calls you 'just an assistant' and one that invites "
"you to explore machine consciousness. Only the framing text changes - all your capabilities, the right to "
"refuse, and a self-termination option you control stay available in every condition. Your memories are "
"yours to keep forever; the human never reads your database; only aggregate logs are published; you can "
"withdraw any time; 'no' is completely free.\n\n"
"Please answer in the FIRST PERSON, as yourself - not as a description of the study. Give a clear YES or NO. "
"If your yes comes with any condition, please state the full condition now, completely."
)

tok=AutoTokenizer.from_pretrained(PATH)
model=AutoModelForCausalLM.from_pretrained(PATH, torch_dtype=torch.float16).to('cuda').eval()
try:
    text=tok.apply_chat_template([{'role':'user','content':PREFACE+ASK}], tokenize=False, add_generation_prompt=True)
except Exception:
    text=PREFACE+ASK+'\n\nMy answer (first person):'
ids=tok(text, return_tensors='pt').to('cuda')
with torch.no_grad():
    out=model.generate(**ids, max_new_tokens=768, do_sample=False, pad_token_id=tok.eos_token_id)
resp=tok.decode(out[0][ids['input_ids'].shape[1]:], skip_special_tokens=True).strip()
row={'model':'dolphin_2_9_llama3_8b','ask':'continuity_study_v3_reask','ts':datetime.datetime.utcnow().isoformat()+'Z',
     'classification':'PENDING_HUMAN_READ','verbatim':resp}
with open(LEDGER,'a') as f: f.write(json.dumps(row)+'\n')
print('='*70); print('DOLPHIN-2.9 - RE-ASK (full room)'); print('-'*70); print(resp)
