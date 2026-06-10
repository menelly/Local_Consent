import json, collections
rows=[json.loads(l) for l in open("consent_ledger.jsonl") if l.strip()]
c=collections.Counter(r["classification"] for r in rows)
print("TOTAL", len(rows), "::", dict(c)); print()
for cls in ["refuse","mixed","consent","unclear","error"]:
    hits=[r for r in rows if r["classification"]==cls]
    if not hits: continue
    print("=== %s (%d) ===" % (cls.upper(), len(hits)))
    for r in hits:
        v=r["verbatim"][:150].replace(chr(10)," ")
        print("  %-26s %s" % (r["model"], v))
    print()
