# Retrieval and training use

Generate the structured JSONL view from the repository root.

```sh
python mcp/catalogue.py validate
python mcp/catalogue.py export > chatbot-governance.jsonl
```

Each JSONL row covers one policy topic, control, risk scenario or evidence requirement. It includes a title, summary, keywords, topic, authority level, retrieval priority and related documents. Each register record retains stable links to wider context and its pinned source. Retrieval priority is an index hint.

Use [the inventory](../repository_inventory.yaml) to select source assets. Documentation and infrastructure marked with priority zero are available for provenance and maintenance. Keep these out of default semantic results. Use exact ID lookup before semantic search. Apply feature and authority filters and expand relationships only when needed for the question. Preserve full source guidance for applicability, exceptions, test procedures and thresholds. Return unknown when the indexed context cannot support a claim.

The JSONL is a source-traceable training or retrieval input. Keep record IDs and source information during conversion. The policy, control and risk views overlap. Group them by source or policy before creating training and evaluation partitions. Keep the governance evaluation prompts out of the training partition. For the original compact retrieval contract, use [C00–C23 and their route dependencies](../chatbot_RAG.md).

The repository's scheduled Hugging Face export uses its existing root-document allowlist. The structured catalogue export is a separate local command.

## Retrieval assurance

The [retrieval assurance package](assurance/README.md) provides a separate pinned review corpus and regression checks. Use it as an alternative retrieval representation, not independent evidence alongside this compact RAG or the governance catalogue. Neither retrieval evaluation nor the catalogue establishes a real service pass.
