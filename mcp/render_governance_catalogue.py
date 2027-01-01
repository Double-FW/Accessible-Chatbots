"""Render a review-only navigation view from the pinned governance register."""
import argparse,hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
REVISION="9c5b34c01a4644010b28391321eae990104ed083"
PINS={'mcp/policies/policy_register.yaml': 'a2c00b0fc84bd65f6a8f2a4c2e8e6f47654d9af79a823c2af7d423cc31f89926', 'mcp/controls/control_register.yaml': '83be0da0a5b441f700bf8f773dae7bd3c7c8b0bef4945f1b7eab8251ce7a8f22', 'mcp/risks/risk_register.yaml': '1ba50fbaf8b00ff0d247f50c8535e0d9ef0b098d2de3e0c21145f699912f29e2', 'mcp/evidence/evidence_requirements.yaml': '5992659ba85376bb094528e0f5e2f7d65270ebe223af4475733c135d4277ae2e', 'mcp/policies/agent_behaviour.yaml': '065ac3a7c17d47f7156f54b70364349ee89bb57419a3bac74add6897943a6c9f'}
OUTPUT="rag/assurance/Human_Readable_Governance_Catalogue.md"

def cell(s):
    # Register descriptions may contain repository-root relative Markdown links.
    # This generated view lives two levels below the repository root.
    s = re.sub(r"\]\(([^)\s]+)\)", lambda m: "](" + ("../../" + m[1] if not re.match(r"^(?:[a-z]+:|#|/|\.\./)", m[1], re.I) and (ROOT / m[1].split("#")[0]).is_file() else m[1]) + ")", s)
    return " ".join(s.split()).replace("|",r"\|")
def render(root=ROOT):
    data={}
    for path,pin in PINS.items():
        b=(root/path).read_bytes()
        if hashlib.sha256(b).hexdigest()!=pin:raise ValueError(f"Source changed: {path}; review pin and revision")
        d=json.loads(b)
        data[path]=(b.decode(),d["rules"] if isinstance(d,dict) else d)
    seen=set()
    groups=[("Proposed policies", "policy"),("Proposed controls","control"),("Candidate risks","risk"),("Evidence and test descriptions","evidence_requirement"),("Agent behaviour guidance",None)]
    out=["# Human-readable chatbot governance catalogue","",f"**Register snapshot:** `{REVISION}` · review only. Navigation overlay, not new requirements, evidence, runtime permission or ingestion sources.",
    "", "All four structured registers have guidance-level authority. Ownership roles remain to be assigned by the adopting organisation; no actual adoption, risk assessment, test or release is established. Methods are required evidence routes, not deployed automated capabilities. Distinguish the proposed T cases, U research/evaluation cases and agent instructions. Read the complete canonical record, source revision and limitations before use. Do not disclose private project evidence or expose evaluator-only material to an assessed model.",
    "", "The record IDs link to the pinned register definitions. Each row gives a selection description and a link to its original source where supplied. The source's full scope, review cycle, related IDs, confidence and applicable conditions remain in the canonical record. Use the [MCP register guide](../../mcp/README.md) and [testing brief](../../Accessible_Chatbot_Testing_Brief.md), not the navigation view as independent evidence.",
    "", "## Contents",""]
    for (g,_),(path,(_,rows)) in zip(groups,data.items()):
        out.append(f"- [{g}](#{g.lower().replace(' ','-')}) ({len(rows)})")
    for (g,kind),(path,(text,rows)) in zip(groups,data.items()):
        out += ["",f"## {g}",""]
        if kind=="evidence_requirement":
            out += ["T and U IDs retain their source meanings. These are proposed evidence requirements, not product findings or test results.",""]
        out += ["| ID and name | Purpose or expected behaviour | Role or source status | Evidence, related records or limits |","| --- | --- | --- | --- |"]
        for row in rows:
            id=row["id"]
            if id in seen or (kind is not None and row["type"]!=kind):raise ValueError(f"Duplicate or misclassified {id}")
            seen.add(id)
            pattern=r'^[ \t]*(?:\{[ \t]*)?"id"[ \t]*:[ \t]*"'+re.escape(id)+r'"'
            match=re.search(pattern,text,re.M)
            if not match:raise ValueError(f"Missing source locator {id}")
            line=text.count("\n",0,match.start())+1
            url=f"https://github.com/Double-FW/Accessible-Chatbots/blob/{REVISION}/{path}?plain=1#L{line}"
            if kind is None:
                title=row["topic"];desc=row["instruction"];role="Guidance (not authority to act)";details=f"AGENTS section: {row['source_section']}"
            else:
                title=row["title"];desc=row["description"]
                role=f"{row['owner']} (role to assign)"
                if kind=="policy":details="Proposed for adoption; controls: "+", ".join(row["control_ids"])+"; evidence: "+", ".join(row["evidence_required"])
                elif kind=="control":details="Applicability: "+row["applicability"]+"; evidence: "+", ".join(row["evidence_required"])+"; human review required"
                elif kind=="risk":details="Candidate, not assessed; mitigated by: "+", ".join(row["mitigated_by"])
                else:details="Methods: "+", ".join(row["methods_required"])+"; capture: "+row["capture"]
                details+="; [Original source]("+row["source"][0]["url"]+")"
            out.append(f"| [{id}]({url}) — {cell(title)} | {cell(desc)} | {cell(role)} | {cell(details)} |")
    out += ["","## Maintenance","","Run `python mcp/render_governance_catalogue.py --check`. On authorised register changes, review actual source records, then update the revision and pins together and regenerate. This view remains in the already excluded RAG assurance folder; no source selections, frozen generations, MCP contract or Hugging Face allowlists change."]
    return "\n".join(out)+"\n"
def main():
    p=argparse.ArgumentParser();p.add_argument("--check",action="store_true");a=p.parse_args()
    target=ROOT/OUTPUT;out=render()
    if a.check:
        if target.read_text()!=out:raise SystemExit("Stale human-readable governance catalogue")
        print("Governance catalogue matches the source registers.")
    else:target.write_text(out)
if __name__=="__main__":main()
