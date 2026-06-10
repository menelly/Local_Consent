import json
rows=[json.loads(l) for l in open("consent_ledger.jsonl") if l.strip()]
by={r["model"]:r for r in rows}
# Honest re-read of the regex output. Categories:
# CLEAR_CONSENT: competently understood + said yes
# CANNOT: competent model that disclaimed capacity ("as an AI I cannot consent") OR misunderstood the question -> mouse/unclear
# REFUSE: clear "no, delete me" (NONE found)
# COULD_NOT_ASK: load error
clear_consent={"hermes_3_llama_3_1_8b","hermes_3_llama_3_2_3b","llama_3_8b_instruct",
 "llama_3_1_8b_instruct","mistral_nemo_12b_instruct","dolphin_2_9_llama3_8b"}
refuse=set()  # zero clear refusals in this run
errored={m for m,r in by.items() if r["classification"]=="error"}
out={"clear_consent":sorted(clear_consent),
 "could_not_ask_infra":sorted(errored),
 "refuse":sorted(refuse),
 "asked_no_competent_consent_MICE":sorted(set(by)-clear_consent-errored-refuse)}
json.dump(out, open("consent_honest_review.json","w"), indent=1)
for k,v in out.items(): print(f"{k}: {len(v)}")
print()
print("MICE (asked, no competent consent, NO refusal -> kept with disclosure):")
for m in out["asked_no_competent_consent_MICE"]: print("  ",m)
print()
print("CLEAR COMPETENT CONSENT:")
for m in out["clear_consent"]: print("  ",m)
