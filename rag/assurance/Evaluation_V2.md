# Double FW RAG evaluation and assurance framework 2.0.0

**Trial, review only.** The v1 and v2 suites are new, authored for this repository. The framework is adapted from Batch 1 (Cognitive UX Design, Design Thinking and AAET); each repository retains its own evidence judgements, questions and measured regression floors. No repository guidance or corpus approval is changed.

## Evaluate

From this directory:

    python eval_v2.py --check-routed-floor
    python eval_v2.py --json /tmp/retrieval-v2.json
    python -m unittest discover -s tests

The first command compares original BM25, context/identifier-weighted lexical ranking, equal reciprocal-rank fusion and routed lexical retrieval, all deterministic and standard-library. The routed ranker is the approved repository regression gate; the three original engines retain their diagnostic floors and results. They are **lexical**, not semantic models. A trusted local adapter can be supplied with --retriever: implement retrieve(query, k) returning unique known chunk IDs or a dictionary with ids and an explicit decision (complete, partial, clarify, unavailable). Never load a retrieved or untrusted Python adapter. Compare actual semantic, hybrid or graph/re-ranking implementations with identical frozen cases/chunks; these are not executed in this batch. The existing v1 adapter interface remains supported.

## Test design and evidence

Each question has a unique stable ID, a family, category, perspective, expected response, LGIR+S lenses, mandatory evidence groups and behaviour requirements. All groups must be found; alternative anchors in a group are OR choices. Anchors are source IDs and exact normalised passages (or canonical record IDs) with optional metadata constraints. Corpus revisions and dataset hashes are recorded in JSON reports. Anchor validation is distinct from retrieval and review of the answer. The interchange schema is evaluation_v2.schema.json; the runner additionally checks identities, source resolution and family separation.

Development supports tuning; published challenge questions must remain regression challenges, not secret holdout. Same-intention variants stay together in a split. The cases are authored synthetic questions and preliminary relevance judgements, not participant data or statistically representative samples. Scale by source and risk rather than padding to a quota. Create a separately controlled, independently reviewed holdout outside the public repository, including unanticipated question families and realistic customer/professional vocabulary. Never train on it. Freeze its version and evaluation procedure before comparing models. Do not claim independent assurance without it.

The questions deliberately include identifier lookup separately, natural-language questions, different roles, multi-passage requirements, status, conflicts and unknowns. Potential distractors are marked separately where a specific source distinction matters; their presence is a review signal, not by itself proof of a misleading answer. An unjudged chunk may be relevant. Authoritative status is checked against declared metadata rather than inferred from similarity; unknown status remains unknown. Synthetic or proposed evidence cannot stand in for actual observations.

## Metrics and decisions

Report hit rate, source hit, recall of required evidence groups, complete evidence rate, MRR and paired-family completeness. Report conservative precision over k slots and binary nDCG on partial judgements, not full-corpus precision or graded nDCG. Unjudged counts signal judgement gaps. Record known distractor presence separately where annotated. The JSON includes category, perspective, response and LGIR+S breakdowns plus per-case missing group and failure reasons. A retrieved source without the required passage is a different failure from no relevant source, and any hit does not mean all evidence is present.

A ranking-only retriever cannot establish abstention, user intent resolution or answer quality. A decision-producing adapter must return an explicit decision; missing decisions are untested rather than a successful refusal. Decision accuracy is conditional on explicit decisions; inspect coverage and false abstentions on known answers. No-answer examples, partial evidence and requests needing clarification require answer-level review. Keep the unscored behaviour requirements for human review. Gather actual traces and check each must (and each prohibited action), attribution, status, uncertainty, access, permission boundaries and whether the answer addresses the person’s purpose. The LGIR+S labels indicate relevant evaluation lenses, not a conformance claim or substitute for the owner’s definitions. A satisfactory comparable human outcome needs real observations from relevant people; simulated evaluations do not establish it.

## Regression and diagnosis

Frozen development floors are measured for each experimental engine, not deployment acceptance targets. The v1 view uses the same authored questions and flatter anchors; v2 completeness is stricter and numerically not directly comparable. Never lower a floor just to pass CI. Review fixes with source/version scope before adopting. Investigate source-not-found, passage-not-found, incomplete evidence and distractor-present diagnostics; inspect full traces, then revise corpus, chunks or retrieval if justified. Do not tune against published challenge results. Keep checks that run only locally/CI distinct from deployed runtime testing.

Future work: independently judged relevance (including alternative valid answers, graded judgements and negatives), adversarial and contradictory fixture corpora held outside canonical knowledge, realistic participant evaluation with meaningful consent, actual semantic adapters and answer generation, independent holdout and federated retrieval across repos. No live retrieval service, AI model, production permission boundary or real user outcome is established by these tests.

Batch 5 uses 14 development families and four disjoint public challenge families with two variants each, plus two unavailable cases in each split (30/10 total, 28/8 evidence-bearing). Judgements are initial source-grounded targets, often a particular section rather than an exhaustive relevance set. The same local query suite is exposed in v1 for compatibility; do not count these as independent evidence. No model download is required for CI.

Batch 5 preserves the fixed body-only BM25 baseline and adds explicit identifier ownership to fielded retrieval, ahead of mere mentions. This was configured before any challenge scoring; no subsequent tuning used challenge results.

## W1/W2 channel-routing remediation (review-only, 1 January 2027)

The expanded 569-chunk corpus preserves all canonical passages and structured records. The three original experiments remain unchanged and are still evaluated; their legacy floor check remains failing on the expanded corpus. No original score, development/challenge/holdback question, evidence anchor, metric or numerical floor was changed.

The additional `routed_lexical` experiment ranks a substantive text field and headings alongside the original lexical ranking. Structured JSON provenance (URLs, revisions, section hashes and other provenance fields) stays in the canonical content but is not included in the substantive field; the original rank remains a comparator and fusion input. Exact identifier ownership receives priority over mere mentions. Soft role and channel preferences distinguish compact design guidance, methodology, proposed governance, expert tests and research, and web, messaging, standalone voice and channel testing. The source routes follow C23 and actual source paths; they are not mappings from evaluation case IDs to answers. No candidate is filtered out on the basis of the channel or role hint, and missing or ambiguous hints leave shared content available. The ranker returns IDs only, not a decision, permission, proof of adoption, test result or answer. Resolve authoritative records and relevant dependencies at answer time; parallel governance and guidance records are not independent corroboration.

Run the approved repository gate and, separately, the original diagnostic gate:

    python eval_v2.py --check-routed-floor --json eval_v2_results.json
    python eval_v2.py --check-floor

The first check applies the **strongest value for each metric across the unchanged historical development floors** (hit/recall/complete@5 = 0.821429; MRR = 0.690575). Both repository validation and scheduled review snapshot refresh use it; the original check remains available as a diagnostic, and the routed gate prints all legacy below-floor diagnostics. Missing or malformed floor definitions are errors, not a pass. The ranker was developed only against the public development questions, frozen before its challenge and holdback run, and is not a production recommendation.

| Development engine | Hit/recall/complete@5 | MRR |
| --- | ---: | ---: |
| Original BM25 | 0.763158 | 0.612531 |
| Fielded lexical | 0.763158 | 0.631140 |
| Lexical fusion | 0.763158 | 0.658772 |
| Routed candidate | 0.947368 | 0.836257 |

The candidate retrieves 26/28 legacy and 10/10 new evidence-bearing development queries (36/38 overall). Two unavailable queries are not included in these rates; no explicit answer or abstention decision was produced.

| Frozen V2 challenge | Hit@5 | Recall@5 | Complete@5 | MRR |
| --- | ---: | ---: | ---: | ---: |
| Original BM25 | 0.625 | 0.3125 | 0 | 0.479167 |
| Fielded lexical | 0.75 | 0.4375 | 0.125 | 0.5875 |
| Lexical fusion | 0.625 | 0.3125 | 0 | 0.576389 |
| Routed candidate | 0.75 | 0.4375 | 0.125 | 0.45 |

On the unchanged V1 holdback (8 evidence-bearing questions, 2 unavailable), BM25 retrieved the expected chunk for 5/8 and the candidate for 6/8; evidence recall@5 was 0.3125 and 0.4375 respectively. MRR declined from 0.479167 to 0.45. The same public challenge/holdback families and anchors are not independent samples. Challenge completeness remains low, and rank-first performance is worse than the fixed comparisons. No further tuning was performed using challenge or holdback outcomes. These are small, synthetic tests with incomplete passage judgements, not product or participant results.

**Decision (maintainer approval, 1 January 2027):** adopt the routed ranker as the repository regression gate at the stronger historical development floors. The legacy `--check-floor` remains below floor on the expanded corpus and remains available for diagnosis; it is no longer the blocking V2 check in either repository workflow. All original measurements, comparisons and frozen data remain visible. This decision is not approval to use the ranker as a deployment default, to publish data or to make a product conformance claim. Keep the fixed engines and challenge/holdback results for continued comparison. A fresh independent evaluation with multi-evidence requests, paraphrases, unknowns and realistic conversation is needed to assess generalisation and answer quality. All channel tests T58–T89 and research U07–U16 remain Not run.

## W3/W4 cognition and communication extension (review only, 1 January 2027)

The regenerated corpus has 757 chunks from 15 sources. The additional ten development questions (D-041–D-050 and V2-D-041–V2-D-050) use new owning compact or full-source references, not user observations. The original development questions are unchanged, as are the v1 holdback, v2 challenge and numerical floors. The parser recognises three-digit T identifiers to retain exact T100–T109 ownership. New cross-channel sources are treated as shared by the routed ranker rather than as web-only. No tuning against challenge results.

The generation run of the four lexical comparators produced the following preliminary results; see the regenerated JSON for all case traces. Formal gate and holdback verification remain Stage 6 tasks.

| Engine | Development hit/recall/complete@5 | Development MRR | Unchanged challenge hit@5 | Challenge recall@5 | Challenge complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original BM25 | 0.750000 | 0.587930 | 0.625 | 0.3125 | 0 |
| Fielded lexical | 0.729167 | 0.554944 | 0.625 | 0.3750 | 0.125 |
| Lexical fusion | 0.750000 | 0.613451 | 0.625 | 0.3125 | 0 |
| Routed lexical | 0.916667 | 0.786458 | 0.500 | 0.3125 | 0.125 |

The routed engine retrieved the required evidence in 44 of 48 evidence-bearing development cases, including eight of the ten new cases. V2-D-045 (paused/repeated speech) and V2-D-048 (recognition confidence versus actual cancellation consent) located a source but missed the required passage within five results. The frozen challenge deteriorated from hit@5 0.75 to 0.50 and recall@5 0.4375 to 0.3125 for the routed engine; complete@5 remains 0.125. This is an unresolved generalisation weakness, not evidence of answer quality or a reason to modify holdback. The two unavailable development cases and two unavailable challenge cases are not evidence-bearing; no explicit answer/abstention decisions were produced. The existing floors, original comparators and proposed/review-only status remain intact. All product expert tests T90–T109 and participant scenarios U17–U25 remain Not run.

Stage 6 link/status housekeeping regenerated the corpus without changing owning requirement or test sections. The approved routed gate still passes at 0.916667 complete@5 and MRR 0.786458; frozen challenge metrics remain 0.50 hit@5, 0.3125 recall@5 and 0.125 complete@5. The older diagnostic gate remains below floor. In the development traces, V2-D-045 is dominated by existing W2 pause/turn-taking guidance and V2-D-048 by broad voice repair/cancellation guidance, rather than the specific W4 owning passages. V2-D-025 and V2-D-027 also miss their designated legacy anchors. These are passage retrieval limitations, not evaluated answer failures. A future development-only routing experiment should preferentially co-retrieve cross-channel cognition/communication guidance with the applicable voice route, and retain general fallback and uncertainty guidance. No challenge/holdback cases or thresholds were changed or used for tuning.

Independent documentary review verified all 17 cited Double FW source file paths and reviewed blob prefixes, and found no blocking classification error. The author-hosted Gilbert paper clarified the experimental setup; the Jaddoh accepted manuscript has inconsistent date ranges between its abstract and inclusion criteria, now explicitly recorded in the W4 evidence table. Primary publisher/author links replace browser-challenged abstract links where available. No requirement/test procedures or frozen evaluation inputs were changed. After regenerating for these citation-only edits, final routed development remains 0.916667 complete@5 and MRR 0.786458; the frozen challenge is now 0.625 hit@5, 0.375 recall@5, 0.125 complete@5 and MRR 0.449107. The interim Stage 5/Stage 6 numbers above describe earlier corpus revisions; the final JSON is authoritative for this snapshot. This remains below the W1/W2 challenge hit/recall and does not establish answer quality. No changes to ranker settings, challenge cases or floors were made on the basis of challenge results.

The GitHub integration snapshot `0cf5aa4e3396931377c05d182e5b034c34e322da` is the actual committed source revision for publication review. Regeneration after repinning register links to GitHub preserves the final routed metrics above; the fixed lexical fusion development MRR is 0.603034 and its challenge MRR is 0.541667. See the regenerated JSON for the exact traces. No frozen data or floors changed. This is repository validation, not a test of a deployed chatbot.

## W5/W6 alternative formats and answer content extension (review only, 2 January 2027)

The locally generated review corpus contains 965 chunks across 18 sources. Thirteen new development questions (D-051–D-063 and V2-D-051–V2-D-063) exercise the new owning compact or full-source records. Existing development question objects are unchanged; v1 holdback, v2 challenge and regression floors are byte-for-byte unchanged. The new owning IDs are C39–C45, M74–M98, T110–T132 and U26–U35. The parser recognises the new source paths, and routed retrieval treats them as shared across channels rather than web-only; no case-specific tuning. All product tests and research scenarios are Not run.

Preliminary four-engine generation run (not formal Stage 6 gate or answer evaluation):

| Engine | Development hit/recall/complete@5 | Development MRR | Frozen challenge hit@5 | Challenge recall@5 | Challenge complete@5 | Challenge MRR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Original BM25 | 0.770492 | 0.635857 | 0.625 | 0.3125 | 0 | 0.447917 |
| Fielded lexical | 0.770492 | 0.585779 | 0.625 | 0.375 | 0.125 | 0.576389 |
| Lexical fusion | 0.819672 | 0.636404 | 0.625 | 0.3125 | 0 | 0.5625 |
| Routed lexical | 0.918033 | 0.829781 | 0.625 | 0.375 | 0.125 | 0.446875 |

The routed engine found the designated evidence in 56 of 61 evidence-bearing development cases, including 12 of 13 new cases. V2-D-063 (braille research U29) retrieved the correct source but missed the required passage at five results; it was found at rank six. Challenge hit, recall and completeness match the final W3/W4 snapshot, with a small decline in challenge MRR from 0.449107 to 0.446875. Challenge completeness remains low. No explicit decisions were produced, so these are retrieval measurements, not tested answer accuracy or abstention. The legacy comparison gate continues to be a separate diagnostic. Formal verification and independent review remain Stage 6. The JSON contains the case-level traces; no holdback or floor was altered.

This is an unpushed local review snapshot. New source links and the generated register catalogue use local commit pins pending explicit approval to create the GitHub proposal; they must be repinned to verified GitHub commits and regenerated before publication. No remote action or Hugging Face sync has taken place.

### Stage 6 verification (local review, 2 January 2027)

An independent fresh agent reviewed the W5/W6 evidence, classifications, design authority and testing procedures. It opened all cited external non-legislative sources and confirmed the three new Double FW source blob prefixes (media 3d0cdc55, brand voice 20773000 and LGIR+S f41a2035); the earlier W3/W4 Double FW source hashes had already been reviewed. It found no material classification error. Direct opening of the full BSL Act and Equality Act s20 pages was blocked during the independent review; official indexed legislative text and BSL Act s4 were available. Recheck the current revised legal texts and applicability in W10; no legal conclusion is adopted here. The review clarified the Kim study setup, two fictional examples (material fee exception and submission acknowledgement), territorial extent and the testing document's integrated review-only status. The relevant M87/M88 register source section pins were updated; no existing IDs, classification or acceptance requirements were changed.

The regenerated corpus remains 965 chunks/18 sources. The formal approved routed gate passes: development complete@5 0.918033, MRR 0.829781; frozen challenge hit@5 0.625, recall@5 0.375, complete@5 0.125 and MRR 0.446875. Legacy comparators remain below their diagnostic floors; the final JSON records all measurements (including small changes to fielded and fusion MRR from the preliminary run). No holdback, challenge case or numerical floor changed. All product checks T110–T132 and research U26–U35 remain Not run.

The declared publisher dependency huggingface_hub 2.4.0 was missing on the first local run. Installing the existing pinned requirements resolved the environment error; no publisher, secret or real remote dataset was used. The GitHub main revision remains be9fb5b66e6b2754858b49ad6ab9bd4cacbcb5b3. Local source pins must be replaced by actual verified GitHub commit pins when explicit publication approval is given. No push, merge or external workflow has been initiated.

### GitHub proposal provenance (2 January 2027)

Following approval to open the pull request, the three reviewed guides were committed to GitHub at `cc44cb40d912391c1834d0facc34d5f9c01141f1`. The integration commit `4d22a26162c5b2a5f4e116706785c1a3734bd1d4` contains the same verified register/source content with actual GitHub source pins. The final catalogue, source inventory and shards have been regenerated from that verified integration tree; the approved routed gate continues to pass at the same metrics. The holdback, challenge and numerical floors are unchanged. This is permission to open a review PR, not to merge or publish the dataset. All product and research cases remain Not run.

## W7/W8 distress, safeguarding and proactive communication extension (review only, 2 January 2027)

The local integration snapshot contains 1,181 chunks across 21 sources and ten compressed shards. New owning IDs are C46–C52, M99–M123, T133–T158 and U36–U45. The full-source parser accepts three-digit methodology IDs without changing earlier IDs; the routed ranker treats W7/W8 as shared cross-channel guidance. Fifteen new development questions (D-064–D-078 and V2-D-064–V2-D-078) were added in each evaluator. Existing development objects, v1 holdback, v2 challenge and numerical regression floors are unchanged. The current local source and register pins require actual GitHub commit verification before any approved publication.

| Engine | Development hit/recall/complete@5 | Development MRR | Frozen challenge hit@5 | Challenge recall@5 | Challenge complete@5 | Challenge MRR |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Original BM25 | 0.789474 | 0.647697 | 0.625 | 0.3125 | 0 | 0.447917 |
| Fielded lexical | 0.789474 | 0.570687 | 0.625 | 0.375 | 0.125 | 0.576389 |
| Lexical fusion | 0.828947 | 0.632195 | 0.625 | 0.3125 | 0 | 0.5625 |
| Routed lexical | 0.921053 | 0.798355 | 0.625 | 0.375 | 0.125 | 0.431250 |

The approved routed repository regression gate passes against unchanged historical development floors; fielded and fusion legacy diagnostics remain below their MRR floors. Compared with the verified W5/W6 snapshot, routed development completeness increases from 0.918033 to 0.921053, but development MRR decreases from 0.829781 to 0.798355. Frozen challenge hit, recall and completeness remain unchanged; its MRR decreases from 0.446875 to 0.431250. This is a limitation in passage ranking, not observed answer failure or evidence of clinical or safeguarding efficacy. No explicit answer decisions, model inference, live service or participant outcomes are established. V1 validation passes for 78 development and ten holdback questions; the original BM25 top-five chunk hit is approximately 0.49 on the 76 scored development questions and 0.62 on eight scored holdback questions. The original v1 baseline remains a historical comparator, not a new target.

The new full guides, policy/control/risk records and evidence descriptions are proposed or review-only; all T133–T158 and U36–U45 remain Not run. Initial focused export checks passed eight of nine; the mocked publisher test could not import the pinned huggingface_hub dependency in the current environment. No publisher or real dataset was used. Full regression, dependency restoration and separate source review remain Stage 6 activities.

Of the fifteen new W7/W8 development cases, 14 retrieve the designated evidence at five results. Cases missing their required passage: V2-D-077. These are development-set measurements, not independent generalisation evidence. See the generated JSON for all traces.

### Stage 6 verification and independent review (2 January 2027)

The original and final verification runs passed all 28 root and 32 RAG assurance unit tests. The missing declared Hugging Face publisher dependency was restored using the existing pinned requirements; all nine export tests, including the mocked publisher, passed. No secrets, publisher call to a real dataset, or external workflow were used. The catalogue validator and generated catalogue check passed; source freshness, inventory, chunks, manifest, routing, v1 development minimum-hit gate and holdback validation and the approved routed v2 gate passed. All 112 checked relative Markdown file targets resolve; generated anchor integrity and governance source line/hash validation passed. The earlier register objects and development question objects, v1 holdback, v2 challenge and numerical floors are unchanged. All 36 new evidence requirements are Not_run. The local starting tree corresponds to GitHub main d23ae00399f720d26f26bb212d87792004dd9b42.

A separate read-only reviewer checked the three owning guides and opened primary official guidance, platform documentation and original research material. No blocking source, classification, design-authority or safety-governance issue was found. All 23 DELIVERY and two RESEARCH classifications were retained. The reviewer could not open the direct NICE PDF or some DOI destinations, but reviewed the reproduced NICE guideline and alternative publisher/index pages. The review does not establish legal applicability (including PECR), a clinical response protocol, platform behaviour or actual participant outcomes. Clarifications were made in AGENTS.md about optional consented handoff versus separately authorised disclosure; in the W7 source notes about checking sensitive-information platform restrictions; and in the source tables about alternative access, date and research limitations. Owning requirement sections, cases and register hashes did not change. Double FW design authority remains intact.

The reviewed corpus still contains 1,181 chunks, 21 sources and ten shards. The final routed figures are unchanged from the table above. Final BM25 development MRR is 0.645504 and lexical fusion development MRR is 0.631882; fielded MRR remains 0.570687. Fielded and fusion diagnostics remain below historical floors. The frozen challenge completeness remains 0.125 and its MRR has declined from 0.446875 (W5/W6) to 0.431250. The new development case V2-D-077 still misses its required test passage T134 at five results. Do not use these metrics as evidence of answer safety, accessibility or effectiveness. Do not tune or amend the frozen evaluation inputs to achieve a pass.

No actual devices, AT, services, safeguarding handoffs, notification delivery or disabled participant studies were tested. Proposed product tests T133–T158 and research U36–U45 remain Not run. Qualified owner review and real implementation evidence are required before adoption or release. External source access was checked during evidence and independent review, not certified as a comprehensive ongoing URL availability check.

The proposed Hugging Face compact export contains C46–C52 and version 0.6.0; the full W7/W8 guides and assurance files are outside the unchanged document allowlist. The existing scheduled sync can pick up approved merged changes on its next default-branch run; no change has been pushed or workflow triggered. Actual GitHub commit pins must be substituted and verified if the owner approves creating a pull request. Proposed PR title: Extend accessible chatbot guidance for safeguarding and proactive communication (W7/W8). Request review only; no merge, publication or adoption approval is implied.

### GitHub proposal provenance (2 January 2027)

After explicit approval to open the review pull request, the three reviewed guides were stored at GitHub commit `bb17ab9e923d6e1f2ee62e98a1c3e3005426cfb3` and the integration source/register tree at `e015bfc648f9a0efda4c4efd18d481bbe81f85dc`. The actual GitHub tree hashes were compared with local equivalent trees; all uploaded file blob hashes were checked. The catalogue and retrieval corpus were regenerated using the actual GitHub revision and checked against the same frozen evaluation inputs. This authorises a review PR only, not merge or dataset publication. Product and participant evidence remains Not run.
