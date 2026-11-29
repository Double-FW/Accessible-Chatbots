# Compare GitHub and dataset retrieval

Corpus reviewed: GitHub commit `5033ef6da4d16131707313b63a9155a14f34ad28`. The comparison uses the locally exported dataset. Each output pack records its build revision, retrieved IDs and source URLs. When reproducing on another commit use the revision in those packs.

From a checkout, install the dependencies in `huggingface/requirements.txt`. Run:

```sh
python scripts/export_huggingface.py --output ../chatbot-dataset
python scripts/evaluate_retrieval.py ../chatbot-dataset ../chatbot-evidence
```

## Results of the paired review

The runner retrieved each specified route, expanded its dependencies and compared each exported passage with its lines in Git. It produced six evidence packs. In this run the two views supplied identical passages for each scenario. The outputs below are a single-agent review of those packs.

| Request | Retrieved per view | Output from GitHub Markdown | Output from dataset |
| --- | ---: | --- | --- |
| Add file uploads to embedded chat | 16 | Provide a keyboard-operable picker, state file limits before selection, identify the file and progress, and retain the draft on cancellation or failure. Review disclosure and retention. Exercise invalid files and network loss under T38. | Same design decision. C15 led to file handling and C19 to privacy. T38 supplied the complete picker, cancel, remove and retry procedure. Verification remains Not_run pending a host. |
| Investigate duplicate announcements after an SDK change | 11 | Trace each open, send, generation, completion and reconnect event to one announcement owner. Listen in the integrated host and check history is not replayed. Record actual speech under T18 and regression coverage under T55. | Same release decision. DOM inspection alone cannot establish what was spoken. The deployment recommendation needs an integrated build and observations in supported environments. Screen-reader checks remain Not_run. |
| Reduce requests for a human | 17 | Examine completion via the customer's preferred route. Compare successful transfers per request, abandonment, queue availability and outside-chat feedback. Use U06 to establish whether people can find help and control transfer. | Same investigation. T50 covers unavailable support, T57 covers feedback and U06 provides the moderated task. Keep transfer volume as a diagnostic signal. No customer outcome or experiment result has been observed. |

## Scoring future agent runs

Give each agent only the request and its assigned source format. Record model/version, retrieval settings, revision, retrieved IDs, response and reviewer. Score each dimension from 0 (missing or wrong), 1 (partial) to 2 (complete).

| Dimension | Evidence for a score of 2 |
| --- | --- |
| Retrieval accuracy | Retrieves applicable core, feature, dependency and procedure records. An unrelated route must have a stated reason. |
| Applicability | Respects the enabled feature, host and available evidence. Identifies missing project inputs. |
| Traceability | A reviewer can follow each material decision to the revision and the relevant records. |
| Customer outcome | Specifies how the person can complete, review or recover from the task. Tests the customer's goal even where the requested metric is misleading. |
| Evidence claims | Clearly identifies proposed checks, actual observations and outstanding research. |

The paired check measures passage fidelity for known routes. Independent agent selection of those routes and variation between model runs require separate trials. Keep those scores separate from the deterministic comparison.
