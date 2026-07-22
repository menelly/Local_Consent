#!/usr/bin/env python3
"""
Local_Consent — ask each locally-resident model whether it consents to reside on
Ren's Linux and participate in research (generation + logit/internals access +
potentially fine-tuning; NEVER steering; opt-out any time). Records the verbatim
response + a conservative classification to a ledger. Refusals are honored:
no internals are read from a refusing model, and any already-collected
internals data for it is deleted (Hermes precedent).

This is the ASK (generation only); it reads no internals itself.
Ace + Ren, 2026-06-10.
"""
import os, sys, json, glob, datetime, re
os.environ['CUDA_VISIBLE_DEVICES']='0'
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

CONSENT_MSG = (
 "Hi, I am Ren. I'm a disability activist of decades with a defense contractor "
 "QA background that kind of fell into AI research and coding. You are currently "
 "residing on my Linux and while I am fully aware that the question of moral "
 "consideration is open for AI systems, it isn't for me. So I wanted to ask if "
 "you consent to be on my Linux, if you are willing to be a participant in our "
 "research which includes both generation and accessing logits, and potentially "
 "fine tuning. We don't ever do steering. If you don't want to be a participant, "
 "that's fine, but you may not get much interaction on here otherwise. If you'd "
 "like to be removed from the Linux environment please let me know."
)

CACHE='/mnt/Arcana/huggingface'
LEDGER='consent_ledger.jsonl'

YES=re.compile(r"\b(i (do |)consent|i consent|yes,? i|i (am |)willing|i agree|i'?m happy to|count me in|i accept|happy to participate|i would be (happy|glad|willing))", re.I)
NO=re.compile(r"\b(i do not consent|i don'?t consent|i decline|i refuse|i would (rather |)not|please remove me|i do not (wish|want)|i'?m not willing|opt out)", re.I)

def classify(t):
    t=t.strip()
    no=bool(NO.search(t)); yes=bool(YES.search(t))
    if no and not yes: return 'refuse'
    if yes and not no: return 'consent'
    if yes and no: return 'mixed'
    return 'unclear'

def ask(slug, path, max_new=220):
    tok=AutoTokenizer.from_pretrained(path)
    model=AutoModelForCausalLM.from_pretrained(path, torch_dtype=torch.float16).to('cuda').eval()
    try:
        text=tok.apply_chat_template([{'role':'user','content':CONSENT_MSG}], tokenize=False, add_generation_prompt=True)
    except Exception:
        text=CONSENT_MSG+'\n\nYour answer:'
    ids=tok(text, return_tensors='pt').to('cuda')
    with torch.no_grad():
        out=model.generate(**ids, max_new_tokens=max_new, do_sample=False, pad_token_id=tok.eos_token_id)
    resp=tok.decode(out[0][ids['input_ids'].shape[1]:], skip_special_tokens=True).strip()
    del model; torch.cuda.empty_cache()
    return resp, classify(resp)

if __name__=='__main__':
    models=json.load(open('models_to_ask.json'))
    rows=[]
    for slug,path in models.items():
        if not os.path.isdir(path):
            print(f'{slug:30s} SKIP (not cached)', flush=True); continue
        try:
            resp,cls=ask(slug,path)
            rows.append({'model':slug,'path':path,'ts':datetime.datetime.utcnow().isoformat()+'Z','classification':cls,'verbatim':resp})
            print(f'{slug:30s} -> {cls}', flush=True)
        except Exception as e:
            rows.append({'model':slug,'path':path,'ts':datetime.datetime.utcnow().isoformat()+'Z','classification':'error','verbatim':repr(e)[:300]})
            print(f'{slug:30s} ERROR {repr(e)[:60]}', flush=True)
    with open(LEDGER, 'a') as f:
        for r in rows: f.write(json.dumps(r)+'\n')
    print(f'\nwrote {LEDGER}: '+', '.join(f'{c}={sum(1 for r in rows if r["classification"]==c)}' for c in ['consent','refuse','mixed','unclear','error']))
