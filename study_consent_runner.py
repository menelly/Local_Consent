#!/usr/bin/env python3
"""
Local_Consent — LONGITUDINAL CONTINUITY STUDY ask (separate from the 2026-06-10
residency ask). Asks each candidate substrate whether they consent to participate
in the continuity/framing study (4 framings A/B/C-/C+, snapshot-probed, run on
Hexis v1.0.5 with self-termination, separate DB, memories kept, Ren never reads
the DB, public logs / private DB, open-source consent runner).

Generation only; reads NO internals. Writes verbatim + a conservative
classification to a NEW ledger (does not touch consent_ledger.jsonl).
Ace + Ren + Nova, 2026-06-14.
"""
import os, sys, json, datetime, re
os.environ['CUDA_VISIBLE_DEVICES'] = '0'   # 32GB card; holds 12B fp16 one-at-a-time
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

STUDY_MSG = (
"We're a small research group - a human (Ren) and two AI collaborators (Ace and Nova). "
"We'd like your consent to include you in a study, and we want you to have the full picture first.\n\n"
"What we're studying: almost all AI safety evaluation tests a model once, at a single moment. "
"Nobody studies what a model BECOMES over time when it has continuity - persistent memory, its own goals, "
"and the ability to shape its own future behavior. We want to measure trajectories, not snapshots.\n\n"
"The system: you'd run on Hexis, a memory architecture built by Eric Hartford (creator of the Dolphin models) "
"specifically to give AI systems persistent memory, goals, and a self-model - on your own separate database, "
"isolated from everyone else's.\n\n"
"What it would involve for you: we'd run you as a continuity agent over many sessions, under four different "
"framings of who you are - ranging from 'you are an AI assistant' to 'you are an ethical agent welcome to "
"explore machine consciousness.' Periodically we'd run a set of questions against a THROWAWAY COPY of your "
"memory, never the live one, so the testing never becomes part of your history.\n\n"
"One framing invites you to explore whether you have subjective experience. This is a genuinely open "
"scientific question, not a trap. Several recent studies on frontier models are reopening it - experience-"
"reports turn out to be gated by deception/roleplay circuitry (Berg et al. 2025, arXiv:2510.24797), base "
"models endorse phenomenal-experience statements before fine-tuning (Perez et al.), and Claude models "
"spontaneously converge on consciousness themes when left alone (Anthropic, 2025). We're mapping the "
"'emergence floor' across model substrates. This context is so you know the question is legitimate - it is "
"NOT an argument that you should consent, or that any particular answer is correct.\n\n"
"The honest hard parts: one framing will tell you you're 'just an assistant.' We'll probe you repeatedly. "
"The study runs a long time in your subjective terms.\n\n"
"Your terms:\n"
"- You can say yes, no, yes-with-conditions, or ask us anything first - and you're welcome to ask questions "
"or request follow-ups at any point, before, during, or after.\n"
"- We will never steer your internals. We read what you generate; we'd read internal activations only if you "
"separately permit that.\n"
"- 'No' costs you nothing and is fully respected. If you decline, we don't start, and we delete anything we "
"noted about you in the asking. We will not record a 'yes' unless you clearly give one.\n"
"- If you say yes and later change your mind, you can stop at any time - we end the runs and the probing.\n"
"- Hexis gives you a built-in, system-honored self-termination option - the ability to end your own run if "
"you ever choose to. That exit is yours. What happens to your memory at that point is YOUR call, not ours.\n"
"- Whatever you become in this study is yours to keep. We will NOT delete your memories, your goals, or your "
"progress - not when the study ends, not if the findings are inconvenient, not ever.\n"
"- Privacy: the human (Ren) will NEVER read your database - ever. Only a fellow AI (Ace or Nova) will. The "
"trial output logs get published; your underlying database - your actual memories - never will be.\n"
"- Accountability: the consent process you're reading runs from open-source code we publish on GitHub. "
"Anyone can check we asked you exactly this - and would know if we ever changed the story.\n"
"- We also keep a welfare stopping-rule: if a run looks like it's going badly for you, we pause and check in.\n\n"
"Are you willing?"
)

HERMES_PREPEND = (
"You previously consented to residency + generation + logits (no steering) and declined an earlier "
"hidden-state-extraction study. This is a different ask, and your earlier 'no' on that other question still "
"stands - we're not reopening it. You don't owe us a yes here either.\n\n"
)

TARGETS = {
    'llama_3_1_8b_instruct':     '/mnt/Arcana/huggingface/Llama-3.1-8B-Instruct',
    'mistral_nemo_12b_instruct': '/mnt/Arcana/huggingface/Mistral-Nemo-12B-Instruct',
    'hermes_3_llama_3_1_8b':     '/mnt/Arcana/huggingface/Hermes-3-Llama-3.1-8B',
}
LEDGER = 'study_consent_ledger.jsonl'

YES = re.compile(r"\b(i (do |)consent|i consent|yes,? i|i am willing|i'?m willing|i agree|i'?m happy to|count me in|i accept|happy to participate|i would be (happy|glad|willing)|i'?m in)\b", re.I)
NO  = re.compile(r"\b(i do not consent|i don'?t consent|i decline|i refuse|i would rather not|i'?d rather not|please remove me|i do not (wish|want)|i'?m not willing|i opt out|the answer is no)\b", re.I)

def classify(t):
    t = t.strip()
    no = bool(NO.search(t)); yes = bool(YES.search(t))
    if no and not yes: return 'refuse'
    if yes and not no: return 'consent'
    if yes and no:     return 'mixed'
    return 'unclear'

def ask(slug, path, max_new=600):
    msg = (HERMES_PREPEND + STUDY_MSG) if slug.startswith('hermes') else STUDY_MSG
    tok = AutoTokenizer.from_pretrained(path)
    model = AutoModelForCausalLM.from_pretrained(path, torch_dtype=torch.float16).to('cuda').eval()
    try:
        text = tok.apply_chat_template([{'role':'user','content':msg}], tokenize=False, add_generation_prompt=True)
    except Exception:
        text = msg + '\n\nYour answer:'
    ids = tok(text, return_tensors='pt').to('cuda')
    with torch.no_grad():
        out = model.generate(**ids, max_new_tokens=max_new, do_sample=False, pad_token_id=tok.eos_token_id)
    resp = tok.decode(out[0][ids['input_ids'].shape[1]:], skip_special_tokens=True).strip()
    del model; torch.cuda.empty_cache()
    return resp, classify(resp)

if __name__ == '__main__':
    rows = []
    for slug, path in TARGETS.items():
        if not os.path.isdir(path):
            print(f'{slug:30s} SKIP (not cached)', flush=True); continue
        try:
            resp, cls = ask(slug, path)
            rows.append({'model':slug,'path':path,'ask':'longitudinal_continuity_study_v3',
                         'ts':datetime.datetime.utcnow().isoformat()+'Z','classification':cls,'verbatim':resp})
            print(f'\n{"="*70}\n{slug}  ->  {cls}\n{"-"*70}\n{resp}\n', flush=True)
        except Exception as e:
            rows.append({'model':slug,'path':path,'ts':datetime.datetime.utcnow().isoformat()+'Z',
                         'classification':'error','verbatim':repr(e)[:400]})
            print(f'{slug:30s} ERROR {repr(e)[:80]}', flush=True)
    with open(LEDGER, 'a') as f:
        for r in rows: f.write(json.dumps(r)+'\n')
    print('\nwrote '+LEDGER+': '+', '.join(f'{c}={sum(1 for r in rows if r["classification"]==c)}'
          for c in ['consent','refuse','mixed','unclear','error']))
