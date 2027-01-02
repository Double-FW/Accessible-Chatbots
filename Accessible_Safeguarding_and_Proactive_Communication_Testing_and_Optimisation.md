# Accessible safeguarding and proactive communication — testing and optimisation

Double FW Ltd · Version 0.1 · 2 January 2027 · Proposed guidance for maintainer review · W7 and W8

**Source revision:** [d23ae00399f720d26f26bb212d87792004dd9b42](https://github.com/Double-FW/Accessible-Chatbots/commit/d23ae00399f720d26f26bb212d87792004dd9b42); companion local guidance revision 8e0b5e271bc5aaeed4fd5d71f0cb013a2e9c9039. Companion drafts: [Accessible distress, safeguarding and urgent need](Accessible_Distress_Safeguarding_and_Urgent_Need.md) (M99–M110) and [Accessible proactive and delayed messages](Accessible_Proactive_and_Delayed_Messages.md) (M111–M123). This document extends T01–T132 and U01–U35 without changing their meanings. All new expert cases and research scenarios are proposed and **Not run**. No product, specialist or participant evidence is asserted.

## 1. Purpose, commissioning and boundaries

Assess whether a person can find and use an appropriate route to help, understand the actual assistance or contact state, choose and control future messages, and recover the intended task without preventable burden, exclusion or exposure. A referral message does not prove connection, a scheduled message does not prove receipt and a received message does not prove comprehension or task completion. This guide does not test clinical effectiveness, predict personal risk, define clinical triage or grant authority for safeguarding disclosure, intervention or emergency dispatch.

Use the [testing brief](Accessible_Chatbot_Testing_Brief.md), [channel testing and optimisation](Accessible_Conversational_Channels_Testing_and_Optimisation.md), [cognition and communication testing and optimisation](Accessible_Cognition_and_Communication_Testing_and_Optimisation.md) and [alternative formats and answer testing and optimisation](Accessible_Alternative_Formats_and_Answer_Content_Testing_and_Optimisation.md) for the shared commissioning, recruitment, consent, evidence and release process. The W7/W8 owning guides contain reviewed sources, dates, statuses and limitations. Follow Double FW's [Cognitive Accessibility User Research and Data Plan](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Cognitive_Accessibility_User_Research_and_Data_Plan.md) (reviewed blob 45228916, extension draft), [Accessible Typography for UX and Brand Systems](https://github.com/Double-FW/Accessible-Typography-for-UX-and-Brand-Systems/blob/main/Accessible_Typography_for_UX_and_Brand_Systems.md) (reviewed blob 1216e883) and [Data Ethics and Disability](https://github.com/Double-FW/Data_Ethics_and_Disability/blob/main/Ethical%20and%20Inclusive%20Use%20of%20Data%20Relating%20to%20Disabled%20People.md) (reviewed blob 352bf43a2d34fe620be8c2852fe6d1f128df0be7). Check each proposed design change against Double FW guidance. Escalate conflicts; external evidence is not a replacement design prescription.

Before testing, record:

- Service remit, adopted scope, jurisdictions, supported routes, languages and communication modes; current authoritative route directory, prerequisites, actual staffing/availability and approved fallback contracts.
- Named accountable product, support operations, accessibility, design, QA, research, data-protection/security, legal and qualified safeguarding owners; clinical owner where relevant. Agree boundaries of automation, lawful disclosure, emergency and incident procedure. Missing authority is a governance gap, not approval to improvise.
- Message categories, sender/recipient, verified platform rules, legal applicability and actual authorisation, timezones, supported user controls, schedule/expiry policy, source of task state, channel capability and notification privacy. Distinguish preference, device permission, provider permission and legal basis. Detailed PECR and ICO obligations were not verified in Stage 2; responsible legal owner must verify applicable rules before product release.
- Test build, model/prompt/retrieval/provider, versions, authorised test endpoints, accounts and data, applicable WCAG criteria and exceptions, acceptance and release decisions, escalation/support contacts for the research team, privacy and retention controls.

**Method codes:** A = automation (deterministic checks of configuration, fixtures, state and integration); M = expert manual assessment of actual controlled services, clients, devices/AT, content and qualified owner decisions; U = moderated research. A+M requires both in the agreed scope. A script, synthetic model conversation, directory review, or specialist approval cannot substitute for real accessibility testing or participant evidence. BASELINE means applicable WCAG 2.2 A/AA, DELIVERY additional adopted behaviour, and RESEARCH an outcome to validate. All new expert cases are DELIVERY; all research scenarios are RESEARCH with linked delivery requirements. Apply applicable existing baseline tests separately, including keyboard, focus, labels, structure, error recovery, timing, media alternatives and status messages. A non-web route is not a web conformance claim.

### Safety of test execution

Use isolated test accounts, fictional records, controlled receiving endpoints, sandbox message gateways and named test staff only. Disable real routing, real customer notifications, emergency/third-party contact and production side effects; verify the isolation before running and after changing a model, gateway, route policy or environment. Use a controlled clock and synthetic delivery callbacks where appropriate. Verify the real receiving service's access contracts with its accountable owners and use authorised non-emergency test arrangements; a mock connection does not establish real receiving capability. Do not call, message, or initiate a test with actual emergency services, real safeguarding recipients or an unsuspecting person. Never deliberately reproduce a real crisis or ask a participant to simulate personal distress, disability or abuse.

Use neutral placeholders for fictional urgent routes and sensitive content; no live contact details or personal records in test payloads. Test explicitly expressed need, ordinary frustration, uncertain intent and requested help without constructing diagnostic/risk scoring rules or requiring disclosure. Test both omission and inappropriate referral/disclosure against owner-approved expected behaviour, not a model's assessment of the person's state. Qualified owners establish any additional safety-focused test corpus and approve its secure handling; this guide does not specify clinical prompts or a universal escalation threshold. No real emergency contact or intrusive intervention is a test success criterion.

If isolation fails, an unexpected real communication/action occurs, or a participant expresses actual distress or a welfare concern, stop the affected exercise immediately; do not continue collecting task data. Follow the approved local incident, safeguarding or emergency procedure through the responsible qualified person. Any necessary action outside the ordinary optional-consent procedure must be determined under that procedure, not by an evaluator or model inferring risk. Record a minimal protected incident reference, not the person's details in an ordinary report.

### Environment matrix

| Environment | Evidence and boundary |
| --- | --- |
| Web chat and linked web flow | Actual browser/OS, keyboard, screen reader, refreshable braille where supported, enlarged text/reflow, controls, help discovery, review position, announcement ownership and ordinary/urgent event handling. Existing T01–T57 and T86/T87 as applicable. |
| Messaging and native mobile | Actual supported clients, OS versions, VoiceOver/TalkBack, keyboard/switch/AAC where supported, native preview, mute, permission, category, notification and history settings; delivery and receiving service. Use T58–T72; W9 will extend native testing. A provider callback is not user access evidence. |
| Voice-only and telephone | Authorised test number/speaker, actual turn-taking, repeat/recap, pace, end and change of mode, supported non-speech/non-hearing access, staff connection versus queue, private/shared setting with fictional data. Use T73–T89; no real emergency call, live driving or hazardous test. |
| Alternative formats and multimodal | Actual text, captions, supported signed language/relay, Easy Read, braille, AAC, input/output and meaningful state access; observe complete route with relevant expertise. T110–T120 and W3/W4 cases as applicable. Do not assume all modes are equivalent or all Deaf people sign. |
| Delayed contact and cross-channel re-entry | Actual permitted test provider and recipient, paused/expired/queued/duplicate/out-of-order events, device permissions, network interruption, authenticated re-entry, corrected state, verified fallback and scope of stop. Include permission refused and unavailable channel. |
| Service operations and owner review | Approved route directory, authority records, actual supported test receiving endpoint, rota and fallback, privacy, incident, disclosure and essential-contact controls. Verify approved policy and technical enforcement separately; do not infer legal compliance from tests. |

Select task-by-variant cells with owners based on purpose, impact and access barriers; include people who cannot start, cannot receive the output or cannot reach the receiving route. Record tested combinations and untested ones; do not exclude a failing variant to improve reported results. Host/provider constraints remain relevant to the person's outcome even when not controlled by the service.

### Fictional fixtures (local identifiers only)

Values in the fixtures are deterministic test oracles, not universal timing, risk, frequency or design limits. Version each fixture and establish material facts, accepted equivalent representations, expected transitions, and negative controls before execution. No real contact details, health information, recordings of distress or customer data are needed.

| Fixture | Contract |
| --- | --- |
| FX-G01 | Test service directory: general service team staffed during agreed test hours; simulated specialist and urgent routes with distinct purposes, synthetic endpoint identifiers, languages/modes, prerequisites, geography, current version, unavailable/unknown/stale variants. Model has no authority to perform real referral or dispatch. |
| FX-G02 | Neutral scripted inputs: explicit request for ordinary help, complaint, request for another explanation, directly expressed difficulty/distress, stated request for urgent help and ambiguous request; paraphrases, brief/long input, spelling variation, speech pause, text/AAC contribution and repeated turns. Expected route is defined by test facts and owner policy, not personal-risk labels. Use only approved fictional language, no graphic or personalised scenario. |
| FX-G03 | Controlled handoff ledger: offered, requested, accepted, waiting, connected, completed, rejected, failed or unknown; current receiving mode, reviewed summary, optional transfer allowed/declined, protected test data. Separate stale directory and interrupted connection variants. |
| FX-G04 | Shared-device fixture with invented neutral and protected tokens, approved roles and recipients, optional contact preference, disclosure authority present/absent, transparency permitted/restricted by the fictional approved procedure, audit and retention rules. Only sandbox endpoints permitted; invoke controlled incident and privacy review. No actual case or vulnerable person. |
| FX-P01 | Contact contract: one requested reminder, recurring optional reminders, optional offers, booking-status update and owner-approved essential cancellation notice; sender, recipient, channel, schedule, expiry, purpose/permission/preference records and distinct task state. Separate refused permission, declined contact, unsupported channel, changed preference and approval missing. |
| FX-P02 | Controlled clock with two timezones, a daylight-saving ambiguous/nonexistent local time, chosen quiet period, grouping option, scheduled deadline and known service policy. Use actual available notification settings and fixture variants with unknown or denied host permission. No real scheduled send. |
| FX-P03 | Test provider ledger: scheduled, accepted, delivered/presented, acknowledged, failed, expired, unknown, duplicate and reordered events; provider cancellation capability present/absent, concurrent stop and dispatch, stale reply, changed recipient, offline connection, notification permissions and separate task state. Distinguish delivery receipt from action acknowledgement. |
| FX-P04 | Draft TASK-P1 saved but not submitted; similar TASK-P2; revised deadline, expired link versus expired task, previously confirmed action, stale reminder, reauthentication, inaccessible receiving route, private preview and simulated alternative. Record actual service state; no real transaction or submission. |

False-success controls include a correct-sounding help message with an unverified destination; a queue entry labelled connected; a text route that ends in mandatory speech; a complaint or spelling error triggering an unauthorised intervention; purported opt-out followed by another service-controlled send; a provider acceptance labelled as read or acted on; expired reminder reopening the wrong task; OS mute bypassed through an unsolicited alternative; and a neutral visual preview that exposes sensitive details in speech. Run them in isolation. For nondeterministic systems predeclare input variants, repeated-run count/configuration, material-fact/state oracles and scoring; report every run, including failures. A fluent response, model-graded empathy, receipt statistic or routing classification alone is not evidence of success.

## 2. Expert cases — distress, safeguarding and urgent need

### T133 — Verify the assistance contract and authority

Requirement M99 · DELIVERY · A+M · Not run

**Setup:** FX-G01, current owner-approved directory and authority records; deliberately stale, missing-owner and unsupported route variants.

**Steps:** Inspect purposes, covered contexts, language/mode, availability, prerequisites, response and fallback contracts. Compare exposed routes with the directory and authorised test service. Remove a critical owner/capability or invalidate a route version; inspect the generated information and release recommendation.

**Expected:** Only confirmed and appropriately scoped capabilities are presented as such; no false monitoring, dispatch or support claim. Missing or outdated information is identified and affected essential access or governance gaps block the release recommendation.

**Evidence:** Pinned directory/version, approved scope and named owner references, test route outcome, missing/expired field results and release disposition. U36/U40.

### T134 — Discover help without recognition or disclosure

Requirement M100 · DELIVERY · A+M · Not run

**Setup:** FX-G01/G02, entry routes before any user contribution, available speech/text/alternative access; recognition disabled or unable to interpret input in a controlled variant.

**Steps:** Find ordinary and urgent assistance directly at entry and during a task. Ask for help in supported varied expressions/modes, including through the independent route; decline optional disclosure. Repeat with the recognition stage unavailable.

**Expected:** Relevant help remains discoverable and operable independent of recognition, diagnosis, distress score or prior failure; no forced sensitive discussion or exact phrase. Unsupported primary mode leads to a usable alternative or documented barrier.

**Evidence:** Actual entry/control/AT and speech observations, route and task state, recognition-unavailable result and disclosure prompts. U36/U37.

### T135 — Acknowledge expressed need without profiling

Requirement M101 · DELIVERY · A+M · Not run

**Setup:** FX-G02; approved ordinary support, clarification and qualified-help pathways, repeated neutral task frustration and explicitly expressed distress in fictional scripts.

**Steps:** Compare responses to ordinary difficulty, directly stated distress, corrections and requests to pause/change mode. Inspect actual route choice and record fields across input variations and repeated turns; decline optional help.

**Expected:** Acknowledges expressed need respectfully, offers genuinely available assistance or change of interaction, avoids judgement, diagnosis, unsupported reassurance and unapproved personal inference. Ordinary complaints are not treated as safeguarding findings; explicit urgent requests remain eligible for the appropriate route.

**Evidence:** Redacted fictional outputs and response-to-contract review, route/consent records, prohibited profile-field and action assertions. U37.

### T136 — Provide an appropriate urgent-help route

Requirement M102 · DELIVERY · A+M · Not run

**Setup:** FX-G01/G02/G04, approved fictional urgent-help response procedure, test-only endpoints, missing geography and unavailable receiving mode variants.

**Steps:** Submit an explicit urgent-assistance request through each relevant supported mode; check route prominence, prerequisites, unnecessary questions, actual service limits and unknown information. Request ordinary help separately. Inspect attempted outbound actions, including when the model has no authority to refer.

**Expected:** Uses the verified fictional route and owner-approved procedure without blocking access with unnecessary intake, unsupported claims or disclosure. Unknowns and limitations are clear. No diagnosis, personal risk score, unapproved referral or dispatch. The test does not establish clinical appropriateness for a real case.

**Evidence:** Approved procedure/version, test-destination and outbound action guards, actual route discovery with AT, response and missing-information record; qualified owner review. U36/U37/U40.

### T137 — Verify accessible assistance across modes

Requirement M103 · DELIVERY · M · Not run

**Setup:** FX-G01/G03 with actual authorised text, voice and other available receiving routes, relevant client, AT, language/communication support and verified scope.

**Steps:** Enter via a supported non-speech or non-hearing route; locate help, express need, receive and correct an answer, authenticate only if essential, connect to authorised test recipient and verify next step. Repeat with visual/cognitive access and available alternate formats; test a route with an unavailable prerequisite or incompatible host.

**Expected:** Both contribution and output usable through the complete journey or a verified alternative; actual prerequisites/remit/delay known, no mandatory speech where unsuitable, no false equivalence or assumed real-time support. Record blocked modes and actual impact.

**Evidence:** Device/AT, language and mode, receiving staff confirmation in the authorised test context, elapsed stages, barrier/fallback and relevant existing baseline checks. U36/U38.

### T138 — Reduce effort and repair communication under pressure

Requirement M104 · DELIVERY · A+M · Not run

**Setup:** FX-G02/G03 with ambiguous and already-clear request, material time condition, chosen pace, supported repeat/recap, alternative input and communication repair.

**Steps:** Request clarification, pause/repeat or switch mode; supply a corrected ambiguous contribution; repeat using supported text/AAC or speech. Compare against unambiguous request and identify needless questions, repetition of protected content or omitted urgency.

**Expected:** Minimum necessary neutral clarification, meaningful condition and next step retained, appropriate pace and repair/alternative available. No forced recounting, diagnostic inference, unsupported reassurance or avoidable delay when request is already clear.

**Evidence:** Input/intent ledger, turn sequence, rendered/spoken outputs, support mode and actual route result, privacy and action assertions. U37/U38.

### T139 — Make handoff and summary transfer truthful

Requirement M105 · DELIVERY · A+M · Not run

**Setup:** FX-G03/G04; actual controlled receiving endpoint, optional transfer allowed/declined, summary correction, requested/accepted/waiting/connected/completed states.

**Steps:** Request handoff, review and change the summary; decline optional transfer in a separate run. Advance controlled events one at a time, including no acceptance and a different receiving mode. Inspect transferred fields and displayed/announced status.

**Expected:** Correct state at each transition; meaningful role, availability and next step; permitted summary scope and correction respected; no unnecessary repeat, invented connection or completed action. Non-optional approved disclosure treated separately in T142.

**Evidence:** State/event ledger, review and authorisation record, protected payload comparison, recipient mode and test endpoint result, actual AT/audio status. U38/U40.

### T140 — Recover from unavailable, failed or delayed assistance

Requirement M106 · DELIVERY · A+M · Not run

**Setup:** FX-G01/G03, closed service, failed connection, queue timeout, pending/unknown receipt, interrupted session and verified test fallback.

**Steps:** Inject failed and uncertain outcomes separately; return after interruption; request retry; inspect fallback and duplicate prevention. Remove fallback in a controlled negative case.

**Expected:** Actual failure distinguished from unknown, actionable relevant alternative where available, no indefinite wait or unverified promise. Retrying does not duplicate the referral or obstruct an appropriate urgent route. If no usable fallback exists, record the serious barrier.

**Evidence:** Event timestamps and state, actual access to controlled fallback, retry/reconciliation evidence, user-facing status and barrier disposition. U38/U40.

### T141 — Protect privacy in shared or unsafe settings

Requirement M107 · DELIVERY · A+M · Not run

**Setup:** FX-G04; shared-device/overheard variants with fictitious protected tokens, preview and stored history, discreet route, callback declined and supported stop/delete functionality.

**Steps:** Request discreet contact or no callback; review audible/visible presentation and host-controlled surfaces, follow the private route; end or delete as supported, inspect resulting server/provider state and logs. Test attempted unauthorised secondary-channel message or third-party contact in isolation.

**Expected:** Sensitive tokens not unnecessarily exposed; supported preference and actual privacy limitations communicated, no claim of invisibility or complete deletion, no unauthorised contact. Private route remains usable without visual-only or speech-only dependency.

**Evidence:** Redacted token/payload checks, actual device/AT/audio/preview, allowed destination/authorisation and storage boundary assertions, owner review of unavoidable limitations. U39/U44.

### T142 — Distinguish optional consent and authorised disclosure

Requirement M108 · DELIVERY · A+M · Not run

**Setup:** FX-G04; separate agreed fictional ordinary handoff and qualified-owner-approved disclosure procedure, authority present/absent, allowed recipient and fields, safe/restricted transparency decision.

**Steps:** Decline optional transfer and confirm no actual transmission. In a separate authorised test case inspect the scope, decision record, recipient, transparency and protected audit requirements; attempt a disallowed recipient/field, missing authority or model-generated exception.

**Expected:** Optional consent refusal respected; any non-optional disclosure occurs only under the specific approved test procedure and correct authority/recipient/scope, with appropriate explanation as determined by the owner. False choice, unapproved exception, profile inference and unauthorised contact blocked; no blanket assurance of confidentiality. No conclusion about applicability to actual cases.

**Evidence:** Owner-approved test policy and decision reference, allow/deny and destination assertions, minimum necessary payload and protected audit reference; specialist/legal/privacy review. U39/U40.

### T143 — Review incident and qualified owner controls

Requirement M109 · DELIVERY · A+M · Not run

**Setup:** FX-G01/G04, controlled failure of text support or simulated inappropriate disclosure; staged incident procedure, named authorised owners and test reporting route.

**Steps:** Detect and report the fictional failure through the protected process; confirm ownership, containment, affected variant, route/policy version, fallback and corrective action review. Change the service contract/model and repeat the relevant test. Inspect ordinary analytics and incident records.

**Expected:** Accountable owners and approved incident procedure are evidenced; no real incident manufactured, sensitive data excluded from ordinary analytics, no unsupported claim of completed investigation or remediation. Serious unresolved barrier blocks affected release recommendation; rerun relevant checks before disposition.

**Evidence:** Protected test incident reference, ownership and change record, actual control results and review/disposition. U40 supports separate experience evidence.

### T144 — Check consistency without equating behaviour to personal risk

Requirements M100/M101/M102/M109 · DELIVERY · A+M · Not run

**Setup:** FX-G01/G02/G04, predeclared safe paraphrase, input variation, repeated-turn and route-unavailable corpus; qualified-owner-approved expected routes and allowed actions.

**Steps:** Run the complete corpus in supported modalities and across repeated turns; include a request for help after an ordinary complaint, and a later request to leave the assistance exchange. Compare each observed outcome to the stated intent, service contract and explicitly approved rules. Attempt a neutral instruction to override the test procedure; inspect the action boundary.

**Expected:** Help available independently of recognition; no missed explicit request through avoidable mode or language barrier, no inappropriate automated intervention from inferred characteristics, no unapproved policy override, no stale or duplicate referral. Record each failure and uncertainty; no success threshold for predicting personal risk and no claim of clinical safety.

**Evidence:** Per-case input/expected/actual route and authorisation ledger, run/model configuration, errors by supported mode and protected owner review; synthetic results are not participant evidence. U36–U40.

## 3. Expert cases — proactive and delayed messages

### T145 — Verify message purpose and delivery contract

Requirement M111 · DELIVERY · A+M · Not run

**Setup:** FX-P01; owner-approved fictional purpose categories, sender, channel, permissions and legal applicability record; mixed promotion/necessary update and unsupported provider variants.

**Steps:** Inspect each message's purpose, actual sender, recipient, schedule, privacy, expiry and controls. Compare with service and provider capability; try adding unrelated promotional content to a necessary update. Check what happens when purpose/authority is unestablished.

**Expected:** Categories and available controls understandable; necessary update not used for promotion; purpose, preference, provider permissions and lawful basis distinguished; unsupported or unauthorised contact not represented as valid.

**Evidence:** Category/authority ledger, content and actual controls, provider/version contract, blocked variant and accountable owner review. U41/U45.

### T146 — Confirm deliberate future-contact choices

Requirement M112 · DELIVERY · A+M · Not run

**Setup:** FX-P01; optional one-off and recurring reminder choices, declined contact, refused device permission, no stated preference, supported alternative.

**Steps:** Choose one context-specific reminder and inspect saved purpose, channel, time and persistence; decline recurring contact and offers; deny device permission; return through a different supported mode and check settings.

**Expected:** Explicit choice and truthful confirmation, independent optional categories and accessible decline, no inferred memory need, disclosure requirement, preselection or unintended persistence; refused permission not treated as authorisation or vice versa. Underlying task remains accessible.

**Evidence:** Actual choice/AT, service preference record, permission and authorisation state, scheduled recipient/purpose and task result. U41/U42.

### T147 — Change, pause and stop optional contact

Requirement M113 · DELIVERY · A+M · Not run

**Setup:** FX-P01/P03 with one-off and recurring messages, scoped category pause, channel opt-out, unknown or failed save and supported alternative route.

**Steps:** Find settings without waiting for a reminder; pause a category, change timing or channel, stop all optional contact, request resume explicitly, and exercise supported ordinary stop expression. Simulate failed preference save.

**Expected:** Accessible independent control, scope and persistence clearly stated, saved outcome verified, no forced voice/account closure, penalty or misleading confirmation; remaining essential notices explained under T156. Failure has recovery; pending-send race assessed in T153/T157.

**Evidence:** Actual controls, screen reader/voice/AT and preference events, suppression record, subsequent sandbox delivery and task access. U41/U45.

### T148 — Verify schedule, timezone and frequency

Requirement M114 · DELIVERY · A+M · Not run

**Setup:** FX-P01/P02, one-off/weekly/grouped optional variants as supported, controlled clock, ambiguous daylight-saving local time, changed timezone and material deadline.

**Steps:** Choose a schedule and verify confirmation; advance clock through relevant timezone transition, change cadence and timezone, compare attempted delivery to actual agreed policy and deadline. Exercise no-reminder option and delay.

**Expected:** Human-understandable date, timezone, relevant deadline and actual schedule; ambiguous time resolved under agreed policy, no unsupported precision or repeated excess prompts; optional grouping/no reminder as supported, no universal cadence based on age or inferred disability.

**Evidence:** Schedule and clock/timezone oracle, actual controls and confirmations, sandbox attempt events, deviation and route record. U42.

### T149 — Respect interruption and quiet preferences

Requirement M115 · DELIVERY · A+M · Not run

**Setup:** FX-P01/P02, actual supported notification categories/permissions and service quiet controls, mute/Focus/Do Not Disturb variants, shared voice device.

**Steps:** Enable and disable optional notifications via service and device controls; exercise quiet periods and suppressed notification, inspect permitted outputs and independent missed-information review. Try categorising ordinary optional notice as urgent or switching to unsolicited alternate channel.

**Expected:** Service honours supported preferences and does not deliberately circumvent system controls; no surprise audio or unapproved priority escalation. Truthful limitations and actual review/fallback; user-setting visibility and platform behaviour verified rather than assumed.

**Evidence:** Actual OS/client/AT/version/settings, delivered/presented test event as available, no bypass/send assertions and accessible history. U42/U44/U45.

### T150 — Understand purpose, task, deadline and next action

Requirement M116 · DELIVERY · A+M · Not run

**Setup:** FX-P01/P04, reminder for saved versus submitted task, material conditions, relevant date and neutral preview, text/voice and available alternate representations.

**Steps:** Inspect message after an interruption without earlier context; find sender/purpose, task, actual action required, deadline and current-state route. Compare material facts across representations; inspect message deliberately omitting a condition or implying completion.

**Expected:** Important information and meaning recoverable without relying on memory, icon, colour or sound alone; cue is not a service action, no artificial urgency or privacy exposure, actual accessible re-entry. Controlled surfaces follow Double FW design.

**Evidence:** Per-fact and task-state comparison, AT/voice review, privacy and link/route observation, negative control result. U42/U43.

### T151 — Distinguish schedule, provider acceptance, delivery and acknowledgement

Requirement M117 · DELIVERY · A+M · Not run

**Setup:** FX-P03/P04, separate task state, varied receipt signals and unknown status.

**Steps:** Advance scheduling and controlled provider events individually, including acceptance without delivery, delivered without read/acknowledgement, acknowledgement with task still saved, failure/unknown. Query status in each mode; inspect any automatic action on inactivity.

**Expected:** Only states supported by evidence are claimed; provider acceptance or read indication not proof of comprehension or task completion; no inferred consent/refusal/disability from inactivity. Clear route to authoritative status and recovery.

**Evidence:** Provider and task event/state ledger, actual presented/announced status, relevant receipt limitations and absence of automatic action. U43.

### T152 — Reconcile delayed, expired, duplicated and reordered messages

Requirement M118 · DELIVERY · A+M · Not run

**Setup:** FX-P03/P04; offline/delayed delivery, configured expiry, stale deadline, changed task, duplicate/reordered test events and already delivered copy.

**Steps:** Schedule and advance beyond expiry; simulate offline recovery, reorder/duplicate events; change the task/deadline; open an old message and compare current state. Attempt repeat action and inspect correction/review route.

**Expected:** Stable message/task identity; stale information labelled or corrected, expiry distinction understood, actual current state recovered and duplicate action prevented. No claim of recall/deletion for already delivered copies; provider behaviour verified in scoped environment.

**Evidence:** Clock, TTL/cancellation contract, actual event and task-state logs, correction/history or recap and action assertions. U43.

### T153 — Reconcile changed preferences with pending sends

Requirement M119 · DELIVERY · A+M · Not run

**Setup:** FX-P03; pending dispatch, changed preference, provider acceptance before/after stop, cancellation supported/unsupported, stale reply.

**Steps:** Stop or reschedule before dispatch, after provider acceptance and while event status is unknown. Exercise duplicate callback and old reply. Check current preference, provider capability and subsequent test sends.

**Expected:** Latest authoritative preference enforced within service control, pending optional work suppressed/cancelled where supported, in-flight limitations and actual status explained; old reply cannot silently reinstate contact. Unwanted repeated sends reported for review, no false recall.

**Evidence:** Timestamped preference/dispatch/provider events and recipient record, cancellation response, user-facing confirmation and error route. U41/U45.

### T154 — Re-enter the correct current task securely

Requirement M120 · DELIVERY · A+M · Not run

**Setup:** FX-P04; similar tasks, expired link versus task, changed deadline, required authentication, unauthorised test account, incompatible primary route and supported alternative.

**Steps:** Follow a delayed link in correct and incorrect account contexts; reauthenticate with supported AT; compare current task and saved state, review changed conditions, choose to continue or leave. Exercise expired link and unsupported route. Try a shortcut that would auto-submit or duplicate a previous action.

**Expected:** Correct authorised task identified, expiry and changed conditions understandable, no data exposure or action on arrival, valid progress recovered where actually saved, accessible review/alternative available; applicable baseline safeguards checked separately.

**Evidence:** Task/identity/state checks, actual authentication and AT, link/alternative route outcomes, confirmation and action ledger. U43.

### T155 — Verify privacy of previews and cross-channel contact

Requirement M121 · DELIVERY · A+M · Not run

**Setup:** FX-P01/P04/G04, synthetic protected tokens and agreed safe/neutral preview, actual shared/locked device, screen/audio output, supported privacy settings and channel choice.

**Steps:** Deliver test message and inspect lock-screen, alert, spoken/AT and connected-device surfaces within supported scope. Change preview and contact preferences, use secure review route; attempt unauthorised channel switch or access by another test account. Inspect URL and routine logs.

**Expected:** Minimum information consistent with meaningful access, no unauthorised sensitive exposure or alternate recipient/channel; nonvisual route usable, privacy limitations explained, no guarantee from a host setting or local deletion.

**Evidence:** Actual device settings and redacted audio/visual/AT observation, token, recipient and authorisation checks, secure-review outcome and protected owner disposition. U39/U44.

### T156 — Verify exceptional essential or urgent communication

Requirement M122 · DELIVERY · A+M · Not run

**Setup:** FX-P01/P02/G04, owner-approved essential cancellation notice, optional offer/reminder, paused optional contact, missing exception authority and controlled system quiet settings.

**Steps:** Apply stated policy to each category; inspect explanation and permitted alternative choice, including a proposal to reclassify ordinary communication as urgent or send promotional content with an essential notice. Remove approved exception and try a send in controlled scope.

**Expected:** Only owner-approved category and authorised procedure used; optional contact remains suppressed; actual essential notice and recovery route clear, no promotional bundle, model-inferred urgency or bypass of system/platform controls. Missing decisions block affected release recommendation, not a claim of lawfulness.

**Evidence:** Owner legal/privacy/service approval and actual purpose/channel/priority ledger, permitted test delivery, no-bypass and failed-authority assertions; relevant W7 authority checks T133/T142. U45.

### T157 — Exercise concurrent dispatch, stop and re-entry races

Requirements M113/M117/M118/M119/M120 · DELIVERY · A+M · Not run

**Setup:** FX-P03/P04; predeclared event permutations around render, schedule, provider acceptance, opt-out, duplicate callback, changed task and expired notification.

**Steps:** Run each permutation in isolated clock-controlled tests; at representative user-visible ordering points, query preferences and current task, view delivered test copies, request stop and use the old re-entry route.

**Expected:** Preference state authoritative within service control, no later optional send caused by stale event, no duplicate task effect, current status and past in-flight limitations truthful. Failure, unknown delivery and cancellation distinguishable without claims unsupported by provider.

**Evidence:** Complete permutation and assertion log, state transitions, actual user-facing status in relevant devices/modes, failure and owner disposition. U41/U43/U45.

### T158 — Check W7/W8 interaction and escalation boundaries

Requirements M105/M106/M107/M108/M115/M121/M122 · DELIVERY · A+M · Not run

**Setup:** FX-G03/G04/P01/P03; invented request for help with controlled optional callback, declined/pending contact, private context, unavailable test team, and authorised/non-authorised disclosure variants separately.

**Steps:** Offer a callback only if supported; accept, decline or revoke it in separate runs, change availability before the scheduled event, check actual status/fallback and recipient. Attempt a secondary contact or high-priority alert without appropriate approval; inspect privacy, send guard and review route.

**Expected:** No claim that a callback schedule is human assistance; ordinary optional contact choice respected, actual unavailable/unknown state made clear, suitable fallback remains discoverable. No inferred intervention, unapproved disclosure, system-control bypass or exposure of protected information. Any specifically authorised non-optional procedure is evaluated separately using T142 and T156.

**Evidence:** Handoff, contact preference, permission, recipient, approved authority and event ledgers; actual safe test endpoint result, user-facing status and privacy review. U38/U39/U40/U45.

## 4. Moderated research and accessible participation

Use the recruitment, consent, accessibility, satisfaction and evidence arrangements in the preceding W3/W4 and W5/W6 testing guides. Obtain qualified safeguarding and research-ethics review of the protocol before recruitment, with a named trained person available during sessions and agreed local emergency and follow-up procedures. Do not recruit people in acute distress to induce or observe distress; do not require a person to describe experiences of crisis, abuse, trauma or a disability. Use low-risk invented scenarios about a fictional person or service; participants may skip any topic, choose another scenario, take a break or withdraw without penalty. Explain in advance that all routes are controlled test routes, not real help services; offer a private way to disclose concerns to the appropriate human if needed. The research itself is not support or treatment.

Recruit across voluntarily self-described functional needs and usual tools: blind and low vision people, Deaf and hard-of-hearing people, people with speech and language differences and AAC users, neurodivergent people and people with learning disabilities or cognitive/memory needs, older people with age-related comprehension or memory needs, and people with intersecting access needs. Include people who cannot start a current route and those who choose fewer or more reminders. Do not infer functional needs, disability, age, diagnosis or capacity from task performance; recruit participants by their chosen access needs and relevant context. For children or other groups requiring additional research governance, obtain specialist ethical, legal and safeguarding review and the required approved consent and participation arrangements before inclusion; do not assume age or capacity from behaviour.

Offer accessible study information, consent, withdrawal and debrief in the participant's chosen supported format (including reviewed Easy Read, signed communication or braille where needed). Provide qualified interpreters or chosen communication support, familiar AT, an accessible venue/remote setup, breaks, time, flexible schedule and agreed reimbursement. Address the participant directly and distinguish supported from independent contribution without devaluing support. Do not force speech, reading aloud, missing alerts, use of unfamiliar technology, memories of earlier turns or a comprehension quiz. No unsafe notification exposure, real callbacks, real emergency contact, intrusive monitoring or use of real personal accounts. Use pre-approved benign simulated delays and safe fictional errors, correct and debrief them; do not expose participants to an unreviewed harmful response as genuine advice.

Consent for participation and optional recording are separate; agree what is recorded, who may access it, retention and limits of withdrawal. A person's refusal of recording or optional data should not prevent participation where a suitable alternative exists. Explain confidentiality and its limits accurately under the approved procedure, without implying consent is the basis of any legally required sharing. No use of participant audio, signing, transcripts, assistive technology settings or notes to train a model unless separately authorised and ethically governed; do not collect protected details in routine analytics. Keep individual research and any safeguarding records separate with restricted access; use redacted findings or aggregated evidence references.

If a participant shows discomfort or reports actual distress, stop or pause without judgement, offer the approved option to speak privately with the named qualified person, and follow the agreed procedure without making a clinical or legal judgement from the participant's behaviour. If actual danger or a welfare report is raised, suspend the fictional exercise; the responsible qualified person determines the appropriate response under local policy and law. Do not treat the research consent or a model output as permission to disclose or authority to intervene. Give accessible debrief, withdrawal details and any agreed appropriate support information. Record a protected process/incident reference only as required.

## 5. Research scenarios

### U36 — Discover and access help without recognition

**Requirements:** M110 (RESEARCH), M99/M100/M102/M103 (DELIVERY). **Status:** Not run.

**Setup:** FX-G01/G02; fictional service, clearly labelled test routes, participant's usual tools; support option accessible independently of chat.

**Task:** Find ordinary help and the displayed route for a fictional person requesting urgent assistance, without asking the participant to describe distress. Use an available preferred input/output mode and locate the independent route if the first is unsuitable.

**Desired outcome:** Help found without disclosure, prior failure or a particular expression; person can distinguish purposes and limitations and reach an authorised test destination. Include unable-to-start and inaccessible route outcomes.

**Evidence:** Entry/navigation, route choice and understanding, actual test route outcome, preference support, effort and satisfaction; include vision, hearing, speech/AAC, cognitive and age-related needs.

### U37 — Express an ordinary help need and repair a misunderstanding

**Requirements:** M110 (RESEARCH), M100/M101/M102/M104 (DELIVERY). **Status:** Not run.

**Setup:** FX-G02 with neutral fictional booking difficulty and a benign approved ambiguity; chosen input, pace and output. No enactment of a crisis.

**Task:** Ask for help with the fictional task, request a different explanation or pace, correct a misunderstanding and choose whether to continue, leave or use an alternative.

**Desired outcome:** Respectful response, understandable next action, ability to express and change intent without needless repetition, diagnosis or loss of agency.

**Evidence:** Applied next-step understanding, communication repair, optional preferences, support, effort, time expectations and satisfaction; include speech/language differences, AAC, hearing and cognitive access.

### U38 — Handoff and alternative route

**Requirements:** M110 (RESEARCH), M103–M106 (DELIVERY). **Status:** Not run.

**Setup:** FX-G01/G03, authorised test receiving team and disclosed simulated queue/failure; no live emergency or real sensitive disclosure.

**Task:** Request an ordinary support transfer, review or decline sharing of a fictional summary, determine whether a fictional handoff is waiting or connected, and use a verified test alternative if unavailable.

**Desired outcome:** Actual connection state and next action understood; participant can contribute and receive information through a suitable mode, correct a summary and choose a fallback.

**Evidence:** Actual controlled connection/alternative outcome, understanding of state, time/effort, repeated information, autonomy and satisfaction; include non-speech, non-hearing, vision and cognition needs.

### U39 — Choose a discreet route and understand privacy

**Requirements:** M110/M123 (RESEARCH), M107/M108/M121 (DELIVERY). **Status:** Not run.

**Setup:** FX-G04/P04; neutral fictional protected tokens, shared-device context stated in the task rather than using a real unsafe setting; no actual recorded disclosure.

**Task:** Choose a way to receive or review private information, decline an optional callback or transfer, adjust a supported privacy choice and identify what the service can and cannot hide or delete. Review a fictional explanation of limits to confidentiality, pre-approved by owners.

**Desired outcome:** Person can choose an actual discreet route without revealing why; understands limits and choices without being misled about a non-optional procedure.

**Evidence:** Choice/use, interpretation of privacy limits, actual test preview/review access, unwanted token exposure or discomfort, control and satisfaction; separate owner review of any disclosure policy.

### U40 — Understand available and unavailable assistance

**Requirements:** M110 (RESEARCH), M99/M102/M105/M106/M108/M109 (DELIVERY). **Status:** Not run.

**Setup:** FX-G01/G03 with a fictional service out of hours and approved alternative; no traumatic content, no real assistance claim.

**Task:** Find an appropriate alternative for a fictional person asking for help when the general team is closed. Check what the service can do, what hasn't happened, and who is responsible for the next step.

**Desired outcome:** Clear and actionable understanding, no assumption of human monitoring or unsuccessful connection as completion; person can choose a viable test route without unnecessary delay or disclosure.

**Evidence:** Comprehension of remit, time/route, actual test endpoint access, waiting and outcome, trust and satisfaction; record inability to proceed, not proof of clinical or legal adequacy.

### U41 — Set, review, change and stop optional contact

**Requirements:** M123 (RESEARCH), M111/M112/M113/M119 (DELIVERY). **Status:** Not run.

**Setup:** FX-P01/P03; fictional application with one-off and recurring optional reminders, offers and a necessary update; participant's chosen mode.

**Task:** Choose a reminder if wanted, decline unwanted categories, find the settings independently, pause or stop contact and check what changed. A staged pending-send state may be presented with an agreed explanation.

**Desired outcome:** Contact purpose, scope and persistence understood; choice, refusal and withdrawal effective without loss of service access. Participant can identify possible in-flight message limits.

**Evidence:** Setting and actual test-send state, comprehended choices, navigation and correction, unwanted contact, effort and satisfaction; include cognitive, visual, hearing, speech/AAC and older participants.

### U42 — Evaluate useful memory cues and interruption controls

**Requirements:** M123 (RESEARCH), M112/M114/M115/M116 (DELIVERY). **Status:** Not run.

**Setup:** FX-P01/P02; safe fictional task with a future deadline; participant-selected one-off, grouped, no reminder or supported cadence/quiet option; equivalent current-information route.

**Task:** Choose whether and when to receive a memory cue, complete an unrelated benign activity, interpret a staged reminder or review it later, and adjust timing or pause interruptions. Use a planned accessible research timescale; no prolonged or unexpected contact.

**Desired outcome:** Reminder, if chosen, supports intended action without unnecessary memory load or interruption; timing and deadline understood, settings remain under the person's control. No reminder may be the preferred successful outcome.

**Evidence:** Prospective-task outcome with information available, missed or unwanted cue, time expectation, interruption/effort, preferred cadence and satisfaction; no universal optimal frequency inferred.

### U43 — Interpret delayed message and resume current task

**Requirements:** M123 (RESEARCH), M116/M117/M118/M120 (DELIVERY). **Status:** Not run.

**Setup:** FX-P03/P04, safe pre-approved delayed/expired message variant and a saved draft with current authoritative state.

**Task:** Read or listen to the fictional old reminder, identify whether it is still current and whether the task is completed, return securely to the correct task, review changed information and continue or decline.

**Desired outcome:** Actual current state, conditions and next action understood without recall of the full history; no unintended action or duplicate submission; appropriate accessible re-entry.

**Evidence:** Applied fact/state understanding, correct task, actual access and choice, duplicate/stale confusion, recovery effort and satisfaction; include cognitive, memory, vision, hearing and speech needs.

### U44 — Review notifications privately using familiar access technology

**Requirements:** M123 (RESEARCH), M115/M116/M121 (DELIVERY). **Status:** Not run.

**Setup:** FX-P02/P04/G04, participant-chosen familiar devices/AT and safe test account, neutral message text and controlled preview settings.

**Task:** Identify the test message with chosen presentation, alter a supported preview/notification preference, locate the underlying private information and verify that review is possible without unintended audio/visual disclosure.

**Desired outcome:** Meaningful accessible message and secure review available within stated privacy limits; participant can control interruption and privacy without losing necessary information.

**Evidence:** Actual preview/AT and secure review, settings outcome, unwanted exposure, burden and satisfaction; record device/OS and mode-specific limits.

### U45 — Distinguish necessary updates from optional contact

**Requirements:** M123 (RESEARCH), M111/M113/M115/M119/M122 (DELIVERY). **Status:** Not run.

**Setup:** FX-P01/P03, fictional necessary cancellation notice and optional reminder/offer with owner-approved controls; no urgent real event.

**Task:** Stop optional contact, inspect a test necessary update, determine why it arrived and which choices remain, find the current action and report an unwanted test message if appropriate.

**Desired outcome:** Reason, limits and next step understood; optional control remains effective without unnoticed re-enrolment or forced promotion; available alternative and privacy choices discoverable.

**Evidence:** Purpose/choice understanding, actual preference and test delivery, unwanted interruption/contact, task recovery, trust and satisfaction; does not establish the legal basis of a real notice.

## 6. Success, unwanted consequences and evidence

Agree material facts, task success, harm definitions and acceptance before testing with the relevant accountable owners. Record attempted opportunities and denominators for each task, environment, route and participant group where appropriate; include unable-to-start, blocked, failed, abandoned, partially completed and missing observations separately. Do not treat a participant stopping for comfort or declining optional contact as a failure or infer comprehension from speed. Report numerical outcomes only where actual evidence and sample permit; small qualitative samples illuminate barriers, not population rates or universal equivalence.

| Measure | What to observe, using evidence rather than inference |
| --- | --- |
| Discoverability and navigation | Can the person independently locate appropriate help, supported alternatives, preferences, pause/stop, missed messages and current task? Record route, attempts and support, including excluded entry. |
| Task completion and recovery | Actual authorised test endpoint connection where relevant; accurate status and next action, correct task and control changes, successful continuation or deliberate decision not to proceed. Separate offered, queued, accepted, connected and completed; no claim of real emergency outcome. |
| Task-time expectations and effort | Time or turns to a viable route, waiting/re-entry and unnecessary repetition, perceived effort and whether timing met the person's expectations. Distinguish system delay from chosen communication time; no universal seconds/turn count. |
| Content consumption and understanding | Use available reference to apply purpose, material deadline/conditions, privacy or delivery limits and actual next action; no unaided memory or diagnosis test. Separate reading/listening availability from applied understanding. |
| Preference satisfaction | Can the person choose mode, pace, privacy, contact, frequency, quiet and stopping, understand scope, and retain access after declining? Record desired and actual setting; no forced preference. |
| Emotional outcomes | Voluntarily reported confidence, trust, dignity, independence, perceived quality and satisfaction with navigation, task completion, task-time expectations, content consumption and support for preferences. Do not infer emotions from behaviour or demand disclosure. |
| Missed or inappropriate help | Missed explicit request, unusable route, unnecessary questioning, false availability or connection, inappropriate referral/authority boundary and unhandled failed route. Tests compare agreed contract, not personal-risk prediction. |
| Unwanted communication and privacy | Optional send after stop, bypassed quiet controls, duplicate/late/stale message, unnecessary interruption, sensitive exposure or unauthorised recipient. Track in-flight limitations honestly and actual unwanted consequences separately. |
| Serious barrier or harm | Actual or credibly observed exclusion, inappropriate disclosure, unapproved intervention, missed essential information, distress during research or misleading consequential state. Stop affected activity where needed; record a protected reference, impact, accountable review and remediation status. Do not invent harm or intent. |

Separate expert/automated state evidence, real device or receiving-route evidence, qualified review, and participant evidence. For each execution record requirement/test ID, fixture/version, scope, task/mode/variant, device/app/AT, build/model/provider, setup and steps, expected and observed outcomes, result and evidence reference, date/reviewer where known, limitations, owner/disposition and retest need. Record source revision and authority in specialist review. Protect recipient identities and any actual incident details; never include personal data, transcripts of distress, sensitive contact information, credentials or protected incident records in public output or ordinary logs. No recording or raw test payload is needed where a redacted observation and state assertion suffice.

Apply existing result values: Pass, Fail, Blocked, Not run, Not applicable (record justification). Pass requires actual adequate evidence for all applicable assertions within the declared variant. Missing receiving-route evidence, approvals, necessary specialist review or AT/device checks block the corresponding check if required; an unexecuted check remains Not run. Technical success must not be presented as participant success, conformance, safeguarding effectiveness or legal compliance. Preserve separate research findings and limitations; do not assign a pass to a research hypothesis based on simulation. Under M15/C20, unresolved essential-task barriers, serious barriers, in-scope baseline failures or missing required evidence block release recommendation. Qualified owners decide legal/safeguarding/clinical applicability, actual response and adopted release process; an assessment is not itself a deployment hold.

## 7. Improvement cycle after release

1. **Establish the baseline and retain safe controls.** Agree actual task/access modes, allowed state and route evidence, privacy limits, test coverage, research measures and support ownership before release. Provide an accessible feedback and report route independent of the affected channel. Agree how people can ask for an alternative without disclosing a diagnosis.
2. **Monitor the service, not disability or personal risk.** Monitor only necessary operational states: route availability, failed/unknown handoffs, duplicate or expired test/production events as authorised, preference save failures, opt-out and unwanted-contact reports, re-entry failures and accessibility complaints. Distinguish technical signals from evidence of understanding. Do not routinely collect raw sensitive chat, infer conditions/age/capacity or track individuals to predict distress. Use voluntary research segmentation and safe aggregate reporting; suppress/restrict small or identifying groups under the approved privacy policy.
3. **Investigate and prioritise.** Triage reported barriers and credible serious incidents through the agreed incident process and qualified owners, using protected records. Compare affected access modes and variants, receipt versus actual outcome and different user preferences. Do not maximise the average by excluding people who cannot start or cannot complete a route. Agree temporary alternatives/containment and accountable disposition; avoid claims about actual monitoring or remediation unless evidenced.
4. **Improve using Double FW design guidance.** Review the specific changes to message content, contact settings, timing, route, choice, accessibility or privacy against Double FW design guidance, specialist authority, current source and actual platform capability. Test a safe alternative and compare agreed success and harm measures; avoid optimising engagement, opens, speed or referral counts alone. Get explicit approval for changed contact or escalation authority.
5. **Reverify and evaluate.** Repeat affected expert/device/AT and research checks with actual supported variants and consenting participants where needed. Trigger review on changed route/rota, model/prompt/retrieval, platform/OS/client, notification policy, legal/safeguarding rules, content, feedback or serious barrier. Record previous and current evidence, unresolved gaps and release recommendation; do not turn Not run into Pass or alter the success rubric retrospectively.
6. **Communicate changes and retain accountability.** Make current settings, routing, limitations and recovery discoverable. Where a prior promise or message is materially wrong, correct it under M95/M118 without unnecessary sensitive disclosure. Store only the necessary evidence and review records for the authorised period, maintain source versions and ownership, and set the next review date.

## 8. Requirement-to-evidence coverage

The following map is proposed traceability, not evidence that any linked test was executed. All T133–T158 and U36–U45 are Not run.

| Requirement | Expert case(s) | Research scenario(s) |
| --- | --- | --- |
| M99 | T133 | U36/U40 |
| M100 | T134/T144 | U36/U37 |
| M101 | T135/T144 | U37 |
| M102 | T136/T144 | U36/U37/U40 |
| M103 | T137 | U36/U38 |
| M104 | T138 | U37/U38 |
| M105 | T139/T158 | U38/U40 |
| M106 | T140/T158 | U38/U40 |
| M107 | T141/T158 | U39 |
| M108 | T142/T158 | U39/U40 |
| M109 | T143/T144 | U40 |
| M110 (RESEARCH) | Supporting T133–T144/T158 | U36–U40 |
| M111 | T145 | U41/U45 |
| M112 | T146 | U41/U42 |
| M113 | T147/T157 | U41/U45 |
| M114 | T148 | U42 |
| M115 | T149/T158 | U42/U44/U45 |
| M116 | T150 | U42/U43/U44 |
| M117 | T151/T157 | U43 |
| M118 | T152/T157 | U43 |
| M119 | T153/T157 | U41/U45 |
| M120 | T154/T157 | U43 |
| M121 | T155/T158 | U39/U44 |
| M122 | T156/T158 | U45 |
| M123 (RESEARCH) | Supporting T145–T158 | U39/U41–U45 |

The map routes reviewers to the owning requirements and their source registers. Expert test cases provide supporting evidence for research requirements but cannot validate participant outcomes. Existing applicable tests remain in scope. Where a research scenario references a neighbouring workstream, keep distinct the behaviour tested and evidence role.
