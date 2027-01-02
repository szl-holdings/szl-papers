"""Render a non-normative review from validated local sources. No network."""
from __future__ import annotations

import argparse
from difflib import unified_diff
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import subprocess
import sys

from verify_claims import verify

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
                    encoding="utf-8")


def review():
    for script in ("check_review_ledger.py", "check_locked_claim_contract.py"):
        subprocess.run([sys.executable, str(ROOT / "scripts" / script)], cwd=ROOT, check=True)
    contract = read("metadata/locked-claim-contract.json")
    ledger = read(contract["review_ledger"]["path"])
    evidence = read(contract["kernel_evidence"]["path"])
    carriers = {e["claim_id"]: e["carriers"] for e in evidence["claims"]}
    rows = []
    for entry in ledger["entries"]:
        key = entry["id"]
        rows.append({"id": key, "verdict": entry["verdict"],
                     "scope": entry["proposed_wording"], "carriers": carriers.pop(key)})
    if carriers or sum(len(i["carriers"]) for i in rows) != evidence["carrier_theorem_count"]:
        raise ValueError("unexpected claim or carrier count")
    return {"status": ledger["review_status"], "normative": False,
            "source": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT,
                                              text=True).strip(),
            "lean_pin": contract["kernel_evidence"]["source_commit"],
            "ledger": contract["review_ledger"]["path"],
            "claims": rows, "checks": verify()}


def proposed_revision(out, data):
    # Apply the review to a fresh copy only. The original and its anchors
    # remain byte-pinned until the owner reviews a manuscript migration.
    pub = read("metadata/locked-claim-contract.json")["publication"]
    path = pub["path"]
    src = (ROOT / path).read_text(encoding="utf-8")
    if "sha256:" + sha256(src.encode()).hexdigest() != pub["sha256"]:
        raise ValueError("unreviewed manuscript revision")
    lines = src.splitlines(keepends=True)
    scopes = {item["id"]: item["scope"] for item in data["claims"]}

    def set_line(i, text):
        lines[i-1] = text + "\n"

    set_line(13, "> **Proposed correction for owner review.** v26 groups five design goals. "
             "The eight entries in the disclosure registry concern models of selected operations. "
             "The original source and the published umbrella record remain unchanged.")
    set_line(21, "The first two pillars concern execution and its record. F1 establishes reflexivity "
             "for a pure application and a list map. F4 assumes decreasing edges. F7 drains an "
             "in-memory list. F22 extends a range. F18 counts remaining shards. Deployment "
             "claims about termination, durable delivery, signing and recovery require further "
             "evidence. " + lines[20][lines[20].index("**(P3)"):].rstrip())
    set_line(25, "The registry names exactly eight formulas. The earlier baseline at "
             "`c7c0ba17` counts 749 declarations, 14 distinct axiom names and 163 raw "
             "`sorry` tokens. The declaration-level evidence below uses a later pin.")
    set_line(56, "> v26 adds the scope of F4, F7 and F22 to the discussion of the receipt model. "
             "This draft has no separate DOI.")
    set_line(98, "3. The disclosure list has eight entries. Checking its length is separate "
             "from checking the statements and dependencies of the underlying declarations.")
    set_line(254, "The two locked statements below concern pure expressions and shard counts.")
    set_line(256, "- " + scopes["F1"])
    set_line(257, "- " + scopes["F18"])
    set_line(292, "The following wording comes from the review ledger. The evidence snapshot "
             "for the underlying declarations is `" + data["lean_pin"] + "`.")
    for i in range(294, 302):
        key = lines[i-1].split("**")[1]
        set_line(i, "- " + scopes[key])
    set_line(303, "The statements of F4, F7 and F22 are in "
             "`Lutar/Puriq/Formulas/ProvedFormulas.lean`. Check dependencies per declaration.")
    set_line(315, "| **P1 Protocol-Bounded Execution** | replay model | F1 reflexivity | locked | "
             "termination and recorded-root reproduction |")
    set_line(316, "| **P2 Verifiable Intent-to-Execution** | receipt model | F4, F7, F18, F22 | "
             "locked model statements | persistent ordering, signing and erasure recovery |")
    set_line(432, "| Historical count | `c7c0ba17` | 749 declarations / 14 distinct axioms / "
             "163 raw placeholder tokens |")
    set_line(442, "# Reproduce the historical inventory separately from the evidence snapshot")
    set_line(443, "git show c7c0ba17:.github/scripts/lean_numbers.py  # use on that checkout")
    set_line(445, "# In a separate clean checkout of " + data["lean_pin"])
    set_line(446, "lake build Lutar.Puriq.Formulas.ProvedFormulas")
    set_line(447, "# Inspect the registered declarations in a Lean file importing that module")
    set_line(449, "# The next lines are Lean commands")
    for i, key in enumerate(("F4", "F7", "F22"), 450):
        name = next(c["theorem"] for e in data["claims"] if e["id"] == key
                    for c in e["carriers"] if c["theorem"].endswith(
                        ("f4_khipu_dag_acyclic_preserved", "f7_chaski_fifo_order",
                         "f22_khipu_emit_monotone")))
        set_line(i, "#print axioms " + name)
    set_line(454, "# Conditional Theorem U in Lutar.Uniqueness")
    set_line(455, "#print axioms Lutar.Uniqueness.TheoremU_LambdaUnique")
    set_line(490, "| Eight entries | Carrier snapshot `" + data["lean_pin"] + "` |")
    for i, key in enumerate(("F4", "F7", "F22"), 491):
        set_line(i, "| " + key + " | " + scopes[key] + " |")
    draft = "".join(lines)
    if any(s not in draft for s in scopes.values()):
        raise ValueError("incomplete scope replacement")
    (out / "v26-review.md").write_text(draft, encoding="utf-8")
    delta = unified_diff(src.splitlines(keepends=True), lines, "a/"+path, "b/"+path)
    (out / "v26-wording.patch").write_text("".join(delta), encoding="utf-8")


def render(data):
    rows = []
    for row in data["claims"]:
        details = []
        for c in row["carriers"]:
            deps = ", ".join(c["axioms"]) or "No axioms reported"
            details.append(f"<li><code>{escape(c['theorem'])}</code><br>{escape(deps)}</li>")
        rows.append(f'<article><header><b>{escape(row["id"])}</b>'
                    f'<strong>{escape(row["verdict"])}</strong></header>'
                    f'<p>{escape(row["scope"])}</p>'
                    f'<details><summary>Lean declarations ({len(details)})</summary>'
                    f'<ul>{"".join(details)}</ul></details></article>')
    results = "".join(f'<li>{escape(name.replace("_", " "))} · '
                      f'{"pass" if r["passed"] else "fail"}</li>'
                      for name, r in data["checks"].items())
    pin = escape(data["lean_pin"])
    source = escape(data["source"])
    return """<!doctype html><html lang="en"><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>SZL · Claim review</title>
<style>
*{box-sizing:border-box}body{background:#f5f4ee;color:#182f2a;margin:0;font:16px/1.55 system-ui}
main{max-width:1040px;margin:auto;padding:5vw}h1{font:normal clamp(34px,5vw,62px)/1.06 Georgia;margin:.3em 0}
h2{font:normal 28px Georgia}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(340px,100%),1fr));gap:16px}
article{padding:22px;background:white;border-top:3px solid #196357}header{display:flex;justify-content:space-between;align-items:center}
b{font:600 23px ui-monospace,monospace}strong,small{font:bold 13px system-ui;letter-spacing:.08em;color:#814014}
a,summary{color:#075952;text-decoration:underline}summary{cursor:pointer}code,li,p{overflow-wrap:anywhere}
li{margin:.55em 0}ul{padding-left:1.1em}footer{margin-top:2em;border-top:1px solid #afbdb2;padding:1em 0}
</style><main>""" + f"""
<small>SZL HOLDINGS &nbsp; / &nbsp; {escape(data['status'].replace('_',' '))}</small>
<h1>What the proofs establish</h1>
<p>Each card gives the proposed scope of one formula. The verdict describes the original
v26 wording. <b style="font:inherit">EXCEEDS</b> means the claim goes beyond the proof,
PARTIAL means only part is covered and MARGINAL flags a wording risk.
These findings confer no deployment or publication approval.</p>
<section>{''.join(rows)}</section>
<h2>Offline checks</h2><p>These examples test the papers independently of the Lean declarations.</p>
<ul>{results}</ul>
<footer><a href="https://github.com/szl-holdings/szl-papers/blob/{source}/{escape(data['ledger'])}">Review ledger · {source[:10]}</a>
 &nbsp; / &nbsp; <a href="https://github.com/szl-holdings/lutar-lean/tree/{pin}">Lean evidence pin · {pin[:10]}</a></footer>
</main></html>"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("out", type=Path)
    out = parser.parse_args().out
    data = review()
    out.mkdir(parents=True, exist_ok=True)
    dump(out / "verify_results.json", data["checks"])
    dump(out / "claims.json", data)
    (out / "index.html").write_text(render(read(out / "claims.json")), encoding="utf-8")
    proposed_revision(out, data)
