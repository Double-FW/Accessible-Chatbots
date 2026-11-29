# Accessible Chatbots governance catalogue

Use this catalogue to trace a chatbot design or governance question to Double FW's guidance and identify the evidence a project needs. The catalogue represents the source snapshot recorded in the [inventory](../repository_inventory.yaml). Its policy objects are proposed for adoption. Its risk objects describe candidate scenarios. Its evidence objects specify checks and do not contain executed product observations.

## Find the right record

| Question | Entry point |
| --- | --- |
| What governs a decision? | [Policy register](policies/policy_register.yaml) and [agent behaviour rules](policies/agent_behaviour.yaml) |
| What should the interface or delivery process do? | [Control register](controls/control_register.yaml) |
| What could go wrong and how is it mitigated? | [Risk register](risks/risk_register.yaml) |
| What must someone observe and record? | [Evidence requirements](evidence/evidence_requirements.yaml) and [testing brief](../Accessible_Chatbot_Testing_Brief.md) |
| How do these and adopting project records fit together? | [Ontology](ontology/accessibility_ontology.yaml) and [project record schema](evidence/project_record.schema.json) |

The YAML registers use JSON syntax, which YAML 1.2 accepts. Use stable IDs as case-sensitive keys. An exact-ID question should retrieve only that object. Expand links when the question calls for traceability, coverage or source details. For example, `Control-005` addresses keyboard exit in non-modal chat. `Risk-005` points back to it, and `T03`, `T05` and `T07` specify evidence. Some cases cover multiple assertions. Open the pinned source section to verify the applicable assertions and full procedure. For the complete delivery requirements and criterion-level applicability ledger, use the original documents.

## Apply the catalogue to a service

1. Identify the build, tasks, shipped variants, connected services, supported environments and applicable obligations. Use the authority order after validating the scope and edition of each source. Preserve compatible requirements.
2. Assign named people to each relevant owner and accountable role. Record `governance_gap` for an unassigned role. Confirm applicability before adopting guidance as a local requirement.
3. Run the applicable cases and retain scoped evidence references. Record `Not_run` before execution, `Blocked` when a required check cannot proceed, and `Not_applicable` only with a documented rationale. Record research evidence separately where required. Assess the WCAG criterion-level ledger in addition to case coverage.
4. Report evidence used, confidence, uncertainties, risks, recommendations, ownership and next actions. Escalate conflicting authority, serious barriers and missing essential evidence. Record any exception with authority, scope, a named decision-maker, evidence, expiry and a risk link. Risk acceptance never changes a failed criterion result. Keep actual project evidence and private records in an authorised project store.
5. Assign the review interval at adoption and reassess affected records when the source, scope, build or environment changes or a serious barrier is reported. A provisional risk priority or a source-supported interpretation does not measure product risk or prove compliance.

## Query and expose the catalogue

From the repository root, use Python 3.10 or newer.

```sh
python mcp/catalogue.py validate
python mcp/catalogue.py get Control-003
python mcp/catalogue.py export > chatbot-governance.jsonl
```

For MCP, install the SDK in the environment used by your MCP client and configure that client to launch the server over stdio.

```sh
python -m pip install -r mcp/requirements.txt
python mcp/server.py
```

Use the absolute path to `mcp/server.py` if the client launches it from another directory. Discover the resources through `resources/list` or read `accessible-chatbots://catalogue/manifest`. The five service URIs end in `/policies`, `/controls`, `/risks`, `/evidence` and `/ontology`. Agent rules are available at `/agent-behaviour`. The resource template `accessible-chatbots://catalogue/object/{identifier}` returns one record or an `unknown_object` result. The server offers read-only resources and stores no product evidence.

## Evaluate and maintain

Run `python -m unittest discover -s tests -v`. The [evaluation pack](prompts/governance-evaluations.yaml) contains ten prompts, expected decisions and checks. Supply only the specified records and fixture for each evaluation and retain the model version, response and judgement. Keep evaluation fixtures separate from training data.

When changing a sourced claim, verify the changed source, keep IDs stable, and update affected pinned headings, line ranges, hashes, register links, inventory and fixtures in the same review. Source hashes cover LF-joined inclusive line ranges without a terminal newline. A change in the range or heading should fail catalogue validation until reviewed. Keep the original guidance and the [retrieval usage notes](../rag/README.md) in view when choosing what to index.
