"""Held-out test: build the blind reading packet from the merged issue list.

Run from the repository root:  python3 tools/phase5b/build_heldout_packet.py [--key-out PATH]

- Input:  spec/phase5b/heldout/results/heldout_issues_merged.json (133 issues), spec/phase5b/heldout/inputs/<project>/{award,spend_ledger}.json
- Output: spec/phase5b/heldout/packet/heldout_reading_packet.csv, heldout_reference_sheets.md
- The order of issues is shuffled with seed 20261218 and the ids are H001 to H133. The packet does not say which method raised an issue.
- The key (id -> method, category, key) is written to --key-out (default: heldout_private_key.json in the current directory), NOT into the repository.
  It stays closed until the labels are saved and hashed. Note that the shuffle is reproducible from the seed, so the key could be rebuilt by anyone who runs this script; the labeller must not do that before labelling.
Same layout and "where to look" rule as tools/../spec/phase5b/stage2/scripts/build_packet_stage2.py.
"""
import json, csv, random, re, sys, os
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
H = os.path.join(root, "spec/phase5b/heldout")
key_out = "heldout_private_key.json"
if "--key-out" in sys.argv: key_out = sys.argv[sys.argv.index("--key-out") + 1]
iss = json.load(open(os.path.join(H, "results/heldout_issues_merged.json"), encoding="utf-8"))
rng = random.Random(20261218)
order = list(range(len(iss))); rng.shuffle(order)
def where(t):
    w = []
    tl = t.lower()
    if "proposal" in tl: w.append("Funding proposal, financing section (B.2 or C.1)")
    if "annual" in tl or "apr" in tl or "annual performance" in tl:
        sec = sorted(set(re.findall(r"\bE\.[1-9]\b", t)))
        w.append("Annual Performance Report, financial section" + (" " + "/".join(sec) if sec else " (E.1 / E.2 or Section 3)"))
    ids = sorted(set(re.findall(r"IATI-\d{3}", t)))
    if ids or re.search(r"fund'?s? record|reference|transaction|iati|records", tl):
        w.append("Reference sheet" + (" (" + ", ".join(ids) + ")" if ids else ""))
    return "; ".join(w) or "Reference sheet and the document sections for this project"
rows, key = [], {}
for n, i in enumerate(order, 1):
    x = iss[i]; rid = f"H{n:03d}"
    rows.append([rid, x["project"], x["text"], where(x["text"]), "", ""])
    key[rid] = {"key": x["key"], "origin": x["origin"], "n_members": x["n_members"], "n_runs": x["n_runs"], "category": x["category"]}
os.makedirs(os.path.join(H, "packet"), exist_ok=True)
with open(os.path.join(H, "packet/heldout_reading_packet.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["id", "project", "issue", "where to look", "label (Supported / Not supported / Unclear)", "one-line reason"]); w.writerows(rows)
json.dump(key, open(key_out, "w"), indent=1)
L = ["# Reference sheets (IATI records) for the held-out projects", "",
     "Amounts in USD. These are the \"fund's records\", \"reference records\" or \"transaction records\" that the issues mention. They are not in the document excerpts. Dates are the record dates.", ""]
for p in sorted({r[1] for r in rows}):
    aw = json.load(open(os.path.join(H, f"inputs/{p}/award.json"), encoding="utf-8")); led = json.load(open(os.path.join(H, f"inputs/{p}/spend_ledger.json"), encoding="utf-8"))
    L += [f"## {p}: {aw['title']}", "", "| Record | Date | Type | Amount | Description | Provider |", "|---|---|---|---|---|---|"]
    g = c = d = 0
    for t in led["transactions"]:
        kind = "Disbursement" if t["category"] == "iati_disbursement" else "Commitment"
        L.append(f"| {t['id']} | {t['date']} | {kind} | {t['value']:,.2f} | {t['description']} | {t['provider_org']} |")
        if kind == "Disbursement": d += t["value"]
        elif "co-fin" in t["description"].lower(): c += t["value"]
        elif "gcf" in t["description"].lower(): g += t["value"]
    L += ["", f"Totals: GCF commitment {g:,.2f}; co-financing commitment {c:,.2f}; disbursements {d:,.2f}.", ""]
open(os.path.join(H, "packet/heldout_reference_sheets.md"), "w", encoding="utf-8").write("\n".join(L))
print(len(rows), "issues in packet;", len({r[1] for r in rows}), "projects")
