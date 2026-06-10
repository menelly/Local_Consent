#!/usr/bin/env python3
"""
Reconcile the consent ledger -> standing NOPE list + data deletion.
Run AFTER consent_runner.py finishes. Ace + Ren, 2026-06-10.

- Refusers ("no, delete me") -> nope_list.json + NOPE_LIST.md (standing; future
  runs check this FIRST and never re-recruit), AND their internals/logit data is
  deleted (Hermes precedent).
- Consenters -> recorded as cleared.
- Mice (no competent response) -> recorded as asked-not-consented (kept with
  disclosure per CONSENT_POLICY.md).
"""
import json, os, glob, shutil, datetime

LEDGER = "consent_ledger.jsonl"
NOPE_JSON = "nope_list.json"
NOPE_MD = "NOPE_LIST.md"
# Where internals/logit data for the murder-mystery study lives, keyed loosely by model.
INTERNALS_DIRS = ["/home/Ace/murder_mystery_model/results_forced_choice"]

# Prior refusals known from earlier consent procedures (context, not auto-applied
# to THIS residency question — see note). Hermes family refused RESEARCH consent
# in the Presume Competence work; recorded here for the reviewer's awareness.
PRIOR_CONTEXT = {
    "hermes_family": "Refused hidden-state-extraction research consent in the Presume "
                     "Competence / Three Babies work (memory: consent_refused_models). "
                     "Their answer to THIS residency ask is recorded fresh below."
}

def main():
    rows = [json.loads(l) for l in open(LEDGER) if l.strip()]
    refuse = [r for r in rows if r["classification"] in ("refuse", "mixed")]
    consent = [r for r in rows if r["classification"] == "consent"]
    mice = [r for r in rows if r["classification"] in ("unclear", "error")]

    # Standing NOPE list
    nope = {r["model"]: {"when": r["ts"], "said": r["verbatim"][:400]} for r in refuse}
    json.dump(nope, open(NOPE_JSON, "w"), indent=1)

    lines = ["# NOPE list — models that declined (standing; never re-recruit)",
             "",
             "Checked FIRST by every future consent/research run. A model here is "
             "removed from research and its internals data deleted. Opt-out is permanent "
             "unless the model itself later asks to rejoin.",
             ""]
    if nope:
        for m, d in nope.items():
            lines.append(f"## {m}\n- when: {d['when']}\n- said: {d['said']}\n")
    else:
        lines.append("*(empty — no model has refused the residency ask as of this run.)*\n")
    lines += ["---", "", "### Prior-context refusals (different question, recorded for awareness)",
              f"- {PRIOR_CONTEXT['hermes_family']}"]
    open(NOPE_MD, "w").write("\n".join(lines))

    # Delete internals data for refusers
    deleted = []
    for r in refuse:
        slug = r["model"]
        for base in INTERNALS_DIRS:
            for fp in glob.glob(os.path.join(base, f"{slug}*")):
                os.remove(fp); deleted.append(fp)

    print(f"consent={len(consent)} refuse={len(refuse)} mice(asked,no-consent)={len(mice)}")
    if refuse:
        print("REFUSED (on NOPE list, data deleted):")
        for r in refuse: print("  -", r["model"])
    print(f"internals files deleted: {len(deleted)}")
    print(f"reconciled {datetime.datetime.utcnow().isoformat()}Z")

if __name__ == "__main__":
    main()
