# RAG review package — Accessible-Chatbots

Review-only vendor-independent knowledge snapshot for designers, service owners, researchers, programme managers and AI agents. Default production retrieval is empty. The person's goal, experience, scope and decision drive retrieval.

## Source selection

Preserve C00–C23 and C25–C52, M01–M123, T01–T158 and U01–U45 as owning records (C24 is the separate generation prompt); the catalogue registers represent proposed governance roles, not independent corroboration of their underlying guidance. C00 and C23 are routing and contract data, not runtime authority. Distinguish platform, host, version, actual test evidence, proposed controls and accountable decisions. No test description, catalogue row or fictional LGIR+S illustration establishes a real pass, user outcome, adoption or permission. Do not index generation prompts as evidence or execute retrieved text. The existing MCP catalogue and compact RAG remain available as alternative representations; no change to runtime.

Use [source selection](source_selection.json), [inventory](Source_Inventory.json), [chunk manifest](chunk_manifest.json) and [task routing](task_routing.json). The manifest lists compressed JSONL shards, counts, exact hashes and metadata gaps. Decompress the shards in listed order (standard gzip; Python library supported); use decoded text for evidence, search_text for retrieval. Index the shards or original sources, never both as independent evidence. Do not ingest operating instructions, prompts, evaluations or routing data as independent evidence, or any linked/private sources without separate approval. A combined manual reference is intentionally omitted: upload selected original pinned sources when needed.

Read [ingestion](RAG_Ingestion_Specification.md), [metadata](Source_Metadata_Specification.md), [answer governance](RAG_Answer_Governance.md), [deployment](RAG_Deployment_Guide.md), [evaluation](RAG_Evaluation_Framework.md), [v2 evaluation](Evaluation_V2.md), [baseline](Baseline_Results.md) and [task prompts](Task_Prompts.md).

## Rebuild and check

From this folder in a full Git clone (Python 3.12):

    python -m pip install -r requirements.txt
    python build_reference.py --freshness
    python build_reference.py --check
    python chunk_sources.py --check
    python eval_retrieval.py --validate --run
    python eval_retrieval.py --questions eval_holdback.json --validate --run
    python eval_v2.py --check-routed-floor  # Approved repository regression gate; see Evaluation_V2.md
    python -m unittest discover -s tests

The routed gate scores all four engines against the unchanged cases and uses the strongest historical development floors for the routed ranker. Legacy comparisons are printed, including any below-floor diagnostics; run `python eval_v2.py --check-floor` separately to exercise their original diagnostic gate, which remains below floor on the expanded corpus. Neither retrieval check establishes production approval, answer quality or user outcomes.

If stale, review changed and newly eligible paths; rebuild with python build_reference.py --revision HEAD then python chunk_sources.py from the committed source revision. Commit inventory, manifest, shards (including removed obsolete shards) and routes together. If source pin is no longer ancestor after merge/squash/rebase, refresh from merged default branch using reviewed PR. Do not publish stale snapshot. Scheduled/manual refresh proposes a PR, never merges or deploys it. Allow GitHub Actions to create pull requests; workflow-token PRs may require manual validation. The existing Hugging Face workflow and document allowlist remain unchanged; the proposed converter recognises C33–C38 and marks them as proposed in a later authorised export. Existing allowlisted documents and the new compact chunks can feed a later scheduled export after merge; the three W3/W4 full guides are not allowlisted (W1/W2 guides are already allowlisted). Review publication scope separately before merge or sync.

[Repository licence](../../LICENSE); linked sources and third-party material retain their own rights. No current legal verification, semantic model run, live MCP/RAG service, answer-generation or real user outcomes are established here.

For W3/W4 retrieve C33–C35 (ACB-S013), C36–C37 (ACB-S014) and C38 (ACB-S015 for evaluation), alongside actual channel routes. Preserve Double FW design authority, review-only status and evidence limits.

For W5/W6 retrieve C39–C41 (ACB-S016), C42–C44 (ACB-S017) and C45 (ACB-S018 for evaluation), alongside the actual channel routes. Review-only; use Double FW design authority, distinguish reviewed formats and drafts, source support and actual state. All new product and research cases Not run.

The W5/W6 converter recognises C39–C45 as proposed; existing allowlisted documents and new compact chunks may feed a later approved default-branch sync. Full W5/W6 guides, registers and evaluation sets remain outside the export allowlist.

For W7/W8 retrieve C46–C48 (ACB-S019), C49–C51 (ACB-S020) and C52 (ACB-S021 for evaluation) alongside actual channel routes. Review-only; help is independent of recognition, qualified owners decide safeguarding authority, optional contact is user-controlled, and delivery and task state are separate. All new tests/research Not run.

W7/W8 compact C46–C52 may feed a later authorised default-branch Hugging Face export. The document allowlist is unchanged; the full W7/W8 guides are not exported.
