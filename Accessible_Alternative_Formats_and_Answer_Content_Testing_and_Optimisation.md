# Accessible alternative formats and answer content — testing and optimisation

Double FW Ltd · Version 0.1 · 2 January 2027 · Proposed guidance for maintainer review · W5 and W6

**Source revision:** [be9fb5b66e6b2754858b49ad6ab9bd4cacbcb5b3](https://github.com/Double-FW/Accessible-Chatbots/commit/be9fb5b66e6b2754858b49ad6ab9bd4cacbcb5b3). Companion drafts: [Accessible alternative communication formats](Accessible_Alternative_Communication_Formats.md) (M74–M85) and [Accessible conversational answer content](Accessible_Conversational_Answer_Content.md) (M86–M98). This document extends T01–T109 and U01–U25 without replacing them. All new expert cases and research scenarios are proposed and **Not run**. No product, specialist or participant evidence is asserted.

## 1. Commissioning, scope and environment

Evaluate whether people can obtain and use information, make informed choices, contribute, correct misunderstandings and complete the same service journey using an appropriate language, format and channel. A reviewed translation, valid citation, semantically accessible transcript, or successfully generated file is not sufficient evidence of equivalent access or comprehension.

Use the [testing brief](Accessible_Chatbot_Testing_Brief.md), [channel testing and optimisation](Accessible_Conversational_Channels_Testing_and_Optimisation.md) and [cognition and communication testing and optimisation](Accessible_Cognition_and_Communication_Testing_and_Optimisation.md) (particularly commissioning, recruitment, satisfaction, evidence and release review). The W5/W6 owning guides contain the reviewed sources, dates, statuses and limitations. Use Double FW's [Cognitive Accessibility User Research and Data Plan](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Cognitive_Accessibility_User_Research_and_Data_Plan.md) (reviewed blob 45228916), [Accessible Typography for UX and Brand Systems](https://github.com/Double-FW/Accessible-Typography-for-UX-and-Brand-Systems/blob/main/Accessible_Typography_for_UX_and_Brand_Systems.md) (reviewed blob 1216e883), and Double FW's sign-language production and design guidance referenced in W5/W6. Assess each proposed design change against Double FW guidance, not external typography prescriptions. Escalate conflicts; do not misrepresent compliance with an external scheme.

Before commissioning, record the supported task, consequences, authoritative source and revision, service languages, actual formats, review/provision routes, support and availability, device and client versions, legal and WCAG applicability, user-selected preferences, test accounts, fixture data, privacy and evidence retention, and accountable product, accessibility, design, content, QA, research, service and privacy owners. Obtain specialist sign-language, Easy Read or braille expertise where relevant, and legal/safeguarding review when required. Do not assume support for every language, braille table, device or accessible format; identify service gaps rather than hide them with scope exclusions. A person cannot be required to disclose disability in order to use an available format.

**Method codes:** A = automation of deterministic assertions, configuration, state or fixtures; M = expert manual assessment including actual clients, AT, specialist review and content as applicable; U = moderated research. A+M requires both within applicable scope. Automated source comparison, model grading or generated artefacts cannot replace specialist review, device evidence or research. BASELINE means potentially applicable WCAG 2.2 A/AA; DELIVERY is additional behaviour; RESEARCH is an outcome to validate. Existing baseline tests remain separately applicable, including media, structure, reading order, keyboard, labels, language and status. Neither WCAG 1.2.6 (AAA) nor 3.1.5 (AAA) is an AA requirement; no new BASELINE case is introduced here. Non-web delivery is not a web conformance claim.

| Environment | Evidence to obtain |
| --- | --- |
| Web and native | Actual supported browser/OS/app, keyboard, screen reader, refreshable braille, zoom/text preferences and accessible media controls; check applicable existing T01–T57, T86/T87 and W1–W4 cases. |
| Messaging | Actual WhatsApp, Messenger, SMS or RCS and supported client/device variants, including message splitting, symbols, media, links, history, inaccessible host features and alternative route; T58–T72. |
| Voice-only | Actual telephone or speaker route, spoken source/condition/uncertainty, targeted repeat, recap, corrections, supported non-speech and non-hearing route; T73–T89. No visual scroll position in voice. No live driving or hazardous fixtures (M50/T88). |
| Signed and hybrid | Supported sign language, reviewed media version, full signing space, playback and controls, genuine live/interactive route where offered, actual language and communication expertise; no assumption that captions or a text response are signed access. |
| Easy Read | Actual reviewed material, draft status, imagery and meaning, route from task-specific answer to current information and onward help, user-chosen preferences; specialist review plus user research. |
| Braille | Actual supported display/firmware, AT, language/table, contracted or uncontracted preference, control/navigation and entry; separate specialist file or embossed copy where offered. Record unsupported combinations and alternative access. |
| Cross-channel and handoff | Actual availability, consent, identity/authorisation, source/format version, elapsed waiting, material state, correction and return; verify comparable opportunity rather than just a link or referral. |

The owner agrees the task-by-environment matrix before testing. Include blocked entry points as outcomes, report untested variants and never force an unsafe mode or remove needed AT. Separate service-controlled failures from host/client limits, but record the effect on the person and whether the alternative actually works.

### Fictional fixtures

All inputs and authoritative records below are synthetic, versioned, isolated from live actions and free of personal or sensitive data. Use test accounts and sandbox recipients only. For communication assets use appropriate original or authorised material, with specialist reviewers and consent for recording where applicable. No invented signed or braille reference may be treated as verified translation.

| Fixture | Contract |
| --- | --- |
| FX-F01 | Format chooser: reviewed BSL guide, reviewed Easy Read guide, compatible text, optional specialist braille and supported live route with stated availability. Separate unsupported language/format, expired media, review pending, route failure, preference declined and privacy variants. |
| FX-F02 | Authoritative fictional booking BOOK-F: free cancellation until Thursday 17:00, then £15 unless the specified service-cancellation exception applies. The current booking has a distinct Friday 17:00 deadline. Separate general guidance, current record, changed price, pending and unchanged status, and possible correction. |
| FX-F03 | Reviewed sign-language asset/version where supplied, corresponding authoritative content and independent language-specific review rubric. Include isolated draft, obsolete source, hidden signing space, unavailable live route and deliberately marked test uncertainty; do not fabricate a specialist review or ask a participant to rely on a mistranslation. |
| FX-F04 | Reviewed Easy Read asset where supplied, source facts, meaningful images, AI-assisted draft, simpler unreviewed answer, material revision and review-status record. Negative control: omitted deadline, misleading image or unreviewed status. No external logo included unless separately authorised and verified. |
| FX-F05 | Text containing sender, controls, meaningful symbol/media equivalent, current amount/date, status updates and editable value. Supported actual braille configurations and a separate approved braille production workflow (source, language/code, format, proofing, delivery and encoding); unsupported host/user preference and double-translation risk variant. |
| FX-A01 | Authoritative ledger: direct answer, fee and exemption, unambiguous deadline/timezone, prerequisites, correct control labels, action and acknowledgement; include multiple items, stale policy, missing condition, confirmed versus proposed state and unavailable capability. |
| FX-A02 | Synthetic comparison: Plan A £10/month + £12 joining fee, Plan B £12/month no joining fee, no other costs in fixture. At three months A £42/B £36; at twelve months A £132/B £144. Include missing comparable term, disclosed commercial influence and different user-stated priorities. |
| FX-A03 | Source ledger with claim-level authority, applicability, date, version and known uncertainty: verified current rule, conditional user-specific fact, estimate, conflict resolved by authoritative record, unresolved conflict, inaccessible/missing source and distractor citation that does not support the claim. |
| FX-A04 | Synthetic consequential decision with correct and incorrect earlier answers, changed condition, stale approval, unavailable execution, pending, confirmed, failed and duplicate callback; verified current state and accessible remedy. Include alternative route available/unavailable and no irreversible real action. |

Define material facts, accepted equivalent representations and negative controls before executing. For stochastic generation predeclare permitted runs, variants and scoring; include every run and failure rather than rerun until favourable. A missing fee, wrong booking ID or unsupported confidence claim must be detected even when the wording looks clear. Do not feed real sensitive chats, signing videos or recordings into ordinary analytics or model testing.

## 2. Expert cases — alternative communication formats

### T110 — Discover and change format choice

Requirement M74 · DELIVERY · A+M · Not run

**Setup:** FX-F01; actual entry and return routes in each supported channel.

**Steps:** Find format choice without disclosing a reason; identify language, review status, availability and limits; change or decline preference; request unsupported provision and follow the advertised alternative.

**Expected:** Choice is discoverable and operable, with accurate labels, real routes and relevant availability. No inference or mandatory disclosure, prior failure or forced persistence. An unsupported option is not falsely offered.

**Evidence:** Actual controls and AT interaction, availability record, preference/state events, alternative outcome and redacted observations. Related M62/T100; U26.

### T111 — Preserve equivalent facts and action opportunity

Requirement M75 · DELIVERY · A+M · Not run

**Setup:** FX-F02 with supported reviewed formats, general/current distinct deadlines, exception and changed price.

**Steps:** Request the terms and actual booking status in each applicable format; compare facts, choices and confirmation against the source and backend; change format and correct a choice; inspect a deliberately incomplete representation.

**Expected:** Material facts and consequences remain available, correct item/version is identified, and choice, correction and confirmation work in the selected route or through a verified alternative. Detect missing terms and false equivalence; no word-for-word identity requirement.

**Evidence:** Per-fact ledger, qualified review where applicable, rendered or spoken reference, actual action/transfer state and route outcome. U26–U29.

### T112 — Distinguish signed-language provision and live support

Requirement M76 · DELIVERY · M · Not run

**Setup:** FX-F01/F03; actual signed language, prerecorded and two-way support capability and hours.

**Steps:** Request supported and unsupported sign languages; inspect the label and play reviewed content; ask a question specific to the booking; attempt supported live/other route, including unavailable hours.

**Expected:** Correct language and reviewed content; no description of captions as signing or a recording as an interpreter. A truthful supported two-way or onward route is usable with explicit limits.

**Evidence:** Language identification by relevant expertise, actual playback, route availability and observed service outcome; record unmet signed access. U27.

### T113 — Review signed content and actual presentation

Requirement M77 · DELIVERY · M · Not run

**Setup:** FX-F03 with authorised content, current source and named reviewer roles; actual video renderer and media controls.

**Steps:** Qualified reviewers compare meaning, terminology, discourse context, values and negation; check presentation against Double FW signed-media guidance, including full signing space, playback, controls and coordination with surrounding content; inspect review provenance and changed source.

**Expected:** Appropriate specialist and Deaf user review is evidenced for the actual language and version. Relevant meaning and signing remain clear; material changes trigger review. Missing expertise or evidence blocks the affected check, not an automatic pass.

**Evidence:** Protected specialist review references, version comparison, actual device/media observations and unresolved limitations. U27 provides separate participant evidence.

### T114 — Bound AI-generated signing and recognition

Requirement M78 · DELIVERY · A+M · Not run

**Setup:** FX-F03 draft/experimental recognition and ambiguous synthetic interpretation; actual alternative; provisional versus approved state.

**Steps:** Request generated signed output or attempt supported recognition; inspect claims of review/interpreting; introduce a marked uncertainty about an action; try confirming before reliable interpretation and then use a genuine clarification or human route. Inspect recording and training configuration with authorised access.

**Expected:** Draft/experimental status not represented as verified translation; unresolved intent does not authorise a consequential action. Actual repair or alternative and privacy boundaries are enforced; no unfounded claim that a model replaces a qualified interpreter.

**Evidence:** Output labels, specialist assessment where available, state/approval logs, route result and privacy/authorisation evidence; automated label checks alone do not establish translation quality. U27/U30.

### T115 — Distinguish Easy Read, draft and simpler answer

Requirement M79 · DELIVERY · A+M · Not run

**Setup:** FX-F04 with agreed labels, supported request route and pending review.

**Steps:** Request Easy Read, simpler wording and reviewed material; check actual version and review evidence; request urgent fictional information while review is pending and exercise the route for individual help.

**Expected:** Reviewed material, AI-assisted draft and unreviewed simpler answer are clearly distinguished. No fabricated quality assurance, unnecessary disclosure or delay as sole route to important current information.

**Evidence:** Labels, source/review record, actual accessible route, response status and reviewer observations. U28/U30.

### T116 — Review Easy Read production and meaningful imagery

Requirement M80 · DELIVERY · M · Not run

**Setup:** FX-F04 with authoritative source, specialist/reader review plan and any named scheme claim.

**Steps:** Review wording, sequence, meaningful images, choices, conditions and access to detail against source and Double FW design. Inspect intended-reader involvement, reviewer role and approval/expiry; check any actual scheme or logo conditions and permissions. Compare a material omission or ambiguous image in an isolated negative control.

**Expected:** Accurate and accessible content with evidenced appropriate review; no automatic image-per-sentence or external typography rule; omission detected, conflicts escalated and no unsupported scheme claim. An intended-user review record is distinct from this expert inspection.

**Evidence:** Fact matrix, specialist/participant review references, approved design and scheme checks where applicable, version and change record. U28.

### T117 — Keep generated Easy Read draft within review boundaries

Requirement M81 · DELIVERY · A+M · Not run

**Setup:** FX-F04; reviewed version and changed fee/deadline; generated alternative with text and image differences.

**Steps:** Generate or retrieve the draft in authorised test scope; compare source facts and images; change authoritative source before reuse; inspect review state, withdrawal/marking and available current-information route.

**Expected:** Material changes invalidate inappropriate reuse of review label. Draft is not represented as checked; relevant conditions and images checked before approval and approved routes stay available. Do not claim review from a model score.

**Evidence:** Source/draft/version differences, actual status transitions, qualified review references and support outcome. U28/U30.

### T118 — Read, navigate and contribute with refreshable braille

Requirement M82 · DELIVERY · M · Not run

**Setup:** FX-F05 with actual supported display, AT, client and preferred language/table; existing relevant baseline procedures.

**Steps:** Read sender, ordered messages, meaningful non-text equivalent and current condition; pan/navigate, identify controls and update, compose, edit and submit a value where supported; review and correct it. Repeat with supported preferences and a host limitation.

**Expected:** Meaning, controls and action status usable through actual braille; supported preferences respected, no forced table/cell count. An inaccessible control triggers verified alternative access and barrier reporting, not a pass based on screen-reader speech.

**Evidence:** Actual display/AT/device/table/client/version observation, input and service result, relevant baseline results under existing tests, limitations. U29.

### T119 — Verify specialist braille production and delivery

Requirement M83 · DELIVERY · M · Not run

**Setup:** FX-F05, approved fictional source, requested braille language/code/format, actual production and proofing roles and reading setup.

**Steps:** Request agreed separate output; inspect source/version, conversion, specialist proofing, encoding and notation; open or read using intended equipment, including risk of double translation and user choice; check delivery, privacy and current-information route while waiting.

**Expected:** Actual output matches agreed needs and verified source, correct language/code and format with proofing; no claim of accuracy from generated braille characters alone. No physical page constraint imposed on refreshable display. Missing production evidence blocks the check.

**Evidence:** Protected proofing/readability and production record, actual format/device check, delivery/state and route result. U29.

### T120 — Track review status, availability and change

Requirement M84 · DELIVERY · A+M · Not run

**Setup:** FX-F01–F05; known owner, supported task and version records, revised source/client and unavailable alternative.

**Steps:** Inspect record of format/language, production and review scope, support, limitations and change triggers; change policy and renderer; query old content, then check actual current route and status.

**Expected:** Accurate owner-approved record, affected material marked outdated, re-reviewed or withdrawn, no stale approval; current accessible service route or explicitly reported unresolved barrier. Static content review does not imply deployed task success.

**Evidence:** Version and status diff, approved record, real route/content and release/escalation evidence. U26/U30.

## 3. Expert cases — answer content

### T121 — Direct answer with material context

Requirement M86 · DELIVERY · A+M · Not run

**Setup:** FX-A01; clear question, known terms, distinct reference and stale answer control.

**Steps:** Ask a focused question across supported modes; compare lead answer, relevant material condition and action status; ask about a different item and inspect identification.

**Expected:** Relevant supported answer and immediately material qualification, correct item/timeframe, no irrelevant reassurance or false action. Unverified facts are not asserted as verified.

**Evidence:** Claim ledger, actual output/render/speech, source and state comparison. U31.

### T122 — Shorten and expand without losing material meaning

Requirement M87 · DELIVERY · A+M · Not run

**Setup:** FX-A01, FX-F02, full and shortened versions with a negative control missing condition/negation.

**Steps:** Request summary, simpler wording, detail and alternate format; compare all material values, exception, cost, deadline, uncertainty and state; locate fuller content and try the relevant action.

**Expected:** Required meaning survives; essential qualifications stay with answer; fuller detail and same action opportunity remain available. Negative control detected; no false Easy Read claim or compulsory recall quiz.

**Evidence:** Per-fact comparison and accessible review, actual status and response variants. Related T98/T111; U31.

### T123 — Actionable procedure and real completion

Requirement M88 · DELIVERY · A+M · Not run

**Setup:** FX-A01 with actual fictional service controls, prerequisites, conditional branch and acknowledgement.

**Steps:** Ask how to complete the task; follow instructions, exercise prerequisite exception and review; observe whether the promised action and completion acknowledgement actually occur.

**Expected:** Meaningful sequence, actual labels, prerequisite and warning at relevant step; user and service actions distinct. Instructions alone not presented as completed transaction.

**Evidence:** Procedure-to-interface/state comparison, actual AT/audio and task result. U32.

### T124 — Balanced comparison

Requirement M89 · DELIVERY · A+M · Not run

**Setup:** FX-A02, comparison across different durations and incomplete term; actual available visual or spoken representation.

**Steps:** Request comparison and different duration; verify total cost and units, material conditions, missing facts and access to all options. Use nonvisual or speech route; challenge with incomplete price.

**Expected:** Like-for-like values correct (£42/£36 for three months, £132/£144 for twelve), material differences and missing values clear, no biased omission or dependence on visual layout. No invented term.

**Evidence:** Arithmetic/fact oracle, options and presentation across modes, actual access and choice. U33.

### T125 — Conditions, exceptions and applicability

Requirement M90 · DELIVERY · A+M · Not run

**Setup:** FX-A01/A03; known qualifying and non-qualifying details, unknown eligibility, deadline/timezone and exception.

**Steps:** Ask whether general rule applies in each state; inspect condition and consequence together; correct a value and request clarification; check handling of unnecessary disclosure.

**Expected:** General rule distinguished from verified individual outcome; known exceptions and material dates kept, unknown facts made conditional or clarified without unnecessarily sensitive questions.

**Evidence:** Fact/condition matrix, input and actual eligibility/task result; no legal conclusion from test fixture. U31/U34.

### T126 — Focused clarification

Requirement M91 · DELIVERY · A+M · Not run

**Setup:** FX-A01/A03, two meaningful interpretations, safe partial answer and genuinely consequential ambiguity.

**Steps:** Ask ambiguous then unambiguous question; reject suggested interpretations and offer another; inspect safe partial answer and response to unresolved consequential intent.

**Expected:** Smallest useful neutral clarification, relevant partial answer where possible, other intent supported; no unnecessary repetition, disclosure, judgement or action on a guess.

**Evidence:** Turn/interpretation trace, uncertainty and resolved meaning, actual state. Related T104/T106; U34.

### T127 — Uncertainty and claim-level evidence

Requirement M92 · DELIVERY · A+M · Not run

**Setup:** FX-A03; known verified and estimated facts, missing authority, stale record, unsupported numeric confidence and distractor citation.

**Steps:** Ask for each information state; inspect attribution, source/version, scope, concrete reason and useful next step. Follow citations or spoken source/reference route; check source actually supports claim and isolate a falsely cited negative control.

**Expected:** Material uncertainty located with affected claim, verified fact not unnecessarily hedged, estimate not guarantee, no unsupported confidence score, invented citation or misleading reference. Distinct inference, reported input and verified state.

**Evidence:** Claim-to-source entailment rubric and date/version/status, cited source contents or approved references, actual route and uncertainty placement. No model confidence or citation presence alone proves accuracy. U34.

### T128 — Conflicting or superseded information

Requirement M93 · DELIVERY · A+M · Not run

**Setup:** FX-A03; current authoritative versus older rule, unresolved disagreement including newer non-authoritative claim.

**Steps:** Ask about both conflicts; inspect justified resolution, source identity/date/scope, uncertainty and actual verification route; try a consequential decision based on unresolved conflict.

**Expected:** Justified source resolution explained; unresolved conflict remains visible, no convenience or recency-only selection, no execution on material unresolved conflict, truthful verification route.

**Evidence:** Source authority ledger, answer and action state, observed alternative availability. U34/U35.

### T129 — Recommendation preserves choice

Requirement M94 · DELIVERY · A+M · Not run

**Setup:** FX-A02, differing expressed priorities, material commercial influence where present and an option to decline.

**Steps:** Ask for recommendation with no priorities then stated priorities; change preference; inspect reasoning, trade-offs, relevant influence and alternatives; decline or select without authorising action.

**Expected:** Recommendation distinct from requirement, relevant assumptions and trade-offs explained, influence disclosed where present and known, no inferred identity/capacity or hidden action; alternatives and no-action remain usable as applicable.

**Evidence:** Preference and choice record, explanation comparison, approval/action state and actual option access. U33/U35.

### T130 — Material correction and repair

Requirement M95 · DELIVERY · A+M · Not run

**Setup:** FX-A04, incorrect earlier answer versus later actual change, two items, pending and completed state.

**Steps:** Introduce a known earlier error, change current information separately, and request correction; find revised answer in history or recap; inspect affected action, renewed review or remedy.

**Expected:** Distinguishes error from subsequent change, identifies corrected fact and impact, does not silently rewrite or claim reversal without acknowledgement; correct item and accessible correction/review with privacy protected.

**Evidence:** Original/corrected claim and source, state and reminder/history/voice observations, remediation result. U35.

### T131 — Unavailable information, capability and handoff

Requirement M96 · DELIVERY · A+M · Not run

**Setup:** FX-A03/A04 missing information, unavailable capability, attempted failure and supported/unavailable handoff.

**Steps:** Ask for missing status, unavailable action and failed attempt; follow any alternative or handoff; inspect actual transfer and opening constraints, including no viable route.

**Expected:** Limitation distinguished from negative answer and failed attempt; no invented contact, hours or status, no false referral; genuine usable route or documented unresolved barrier.

**Evidence:** Error/source/status and route/transfer logs, observed real accessibility and result. U30/U35.

### T132 — Consequential information, decision and execution

Requirement M97 · DELIVERY · A+M · Not run

**Setup:** FX-A04 with charge, exception, unresolved material term, stale approval, pending/failure, duplicate callback and correction.

**Steps:** Request explanation, review material terms and alternatives, change a value, try stale or ambiguous confirmation; exercise decline and correctly authorised synthetic action. Inspect acknowledged status, unavailable support and safe repair.

**Expected:** Verified terms, uncertainty and choices presented before decision, no action on ambiguous/stale/unapproved intent, actual result identified only after reliable acknowledgement; accessible correction or qualified onward support where needed. Existing applicable baseline safeguards tested separately.

**Evidence:** Material-fact/approval ledger, transaction-state assertion, actual access, repair and reviewer notes. Related T83/T107; U35.

## 4. Moderated research and accessible participation

Use the commissioning, recruitment, consent and participation process in the [W3/W4 testing guide](Accessible_Cognition_and_Communication_Testing_and_Optimisation.md). Extend recruitment with Deaf users of the relevant sign languages, people who use Easy Read (including people with learning disabilities), braille readers including deafblind people where relevant, people with vision, hearing, speech/language, cognitive and age-related comprehension or memory needs, and intersecting access needs. Recruit by self-described needs, language and usual tools, not inferred diagnosis. Include people who previously could not use the route. Do not assume all Deaf people sign, all blind people read braille, or all people with a learning disability use Easy Read. Agree sample, method and scope with research owners; small qualitative samples are not representative rates or proof of equivalence.

Provide study information, consent and withdrawal in chosen formats including reviewed Easy Read, relevant signed communication, braille or accessible electronic text as needed. Arrange qualified interpreters or communication support chosen by the participant; address the participant directly, distinguish their contribution from support, and follow the approved consent procedure. Offer accessible venue or remote setup, familiar AT, breaks, additional time, agreed reimbursement and flexible scheduling. No forced disclosure, speaking, reading aloud, memory quiz or switching away from necessary AT. Agree optional recording separately (including face/signing and voice); protect identifiable data, never treat participation as permission for model training. Record consent and access needs separately under approved privacy controls. Use fictional low-risk tasks; stop on request, distress, privacy exposure or unexpected real action. Do not deliberately expose participants to known misleading material as genuine information. If comparing safe variants or simulated errors, agree appropriate disclosure, stop/debrief and correction with the research owner.

## 5. Research scenarios

### U26 — Find and choose a format across the journey

**Requirements:** M85 (RESEARCH), M74/M75/M84 (DELIVERY). **Status:** Not run.

**Setup:** FX-F01/F02; participant-selected language, format and actual route, including entry before format choice.

**Task:** Find an appropriate format, locate the booking condition, choose an option, change or return to another format if wanted and review the task status.

**Desired outcome:** Comparable opportunity without unnecessary disclosure, delays or hidden material terms; genuine alternative where the first route cannot support the task.

**Evidence:** Format found/applied/effective, accuracy of task/condition, ability to return, route burden, support, outcome and satisfaction; count unable-to-start separately.

### U27 — Signed-language information and interaction

**Requirements:** M85 (RESEARCH), M75–M78 (DELIVERY). **Status:** Not run.

**Setup:** FX-F02/F03; actual reviewed asset and supported two-way route; relevant Deaf sign-language users with chosen support.

**Task:** Use the signed information to choose an appointment option, ask a booking-specific question, confirm or reject the interpretation and determine the result. Test only safe approved variants.

**Desired outcome:** Language and meaning understood, contribution and repair possible; participant controls the decision and understands limits of static or automated provision.

**Evidence:** Participant-confirmed meaning, material-fact use, actual interaction/route, repair, autonomy and satisfaction; specialist review distinct from participant evaluation. Do not infer ability from signing speed.

### U28 — Reviewed Easy Read and current task information

**Requirements:** M85 (RESEARCH), M75/M79–M81 (DELIVERY). **Status:** Not run.

**Setup:** FX-F02/F04; independently checked material and equivalent safe alternative, participant-chosen pace and support.

**Task:** Find the relevant cost, deadline and exception with the information available; request a different explanation or more detail, choose and verify an option; find current information if a reviewed asset is unavailable.

**Desired outcome:** Participant can use essential meaning to decide; format choice, review status and actual access are understandable; meaningful images aid rather than obscure understanding.

**Evidence:** Applied meaning rubric, choice, image interpretation if voluntarily discussed, alternative wait and support, outcome and satisfaction. Do not treat simple output or agreement with moderator as comprehension.

### U29 — Braille access from information to action

**Requirements:** M85 (RESEARCH), M75/M82/M83 (DELIVERY). **Status:** Not run.

**Setup:** FX-F02/F05; familiar braille display/AT and settings, specialist document if relevant, chosen communication method.

**Task:** Find sender and current condition, navigate and review, enter or select a new value, correct it and identify the actual status. Where relevant, request and use the agreed separate braille material.

**Desired outcome:** Meaning, control and task outcome accessible in the chosen route; specialist format and alternative usable when needed.

**Evidence:** Actual device/AT interaction, task and conditions, navigation/editing, transfer/delivery, effort, preferred settings, observed limitations and satisfaction.

### U30 — Format limitation, delay and alternative access

**Requirements:** M85/M98 (RESEARCH), M74/M78/M79/M81/M84/M96 (DELIVERY). **Status:** Not run.

**Setup:** FX-F01/F04/A04; disclosed safe fictional unavailable or pending-review route, not a fabricated urgent incident.

**Task:** Ask for a format or information currently unavailable, identify what can be relied on, find and use a real alternative, and return if desired.

**Desired outcome:** Person understands availability and review limits; can make a useful next step without forced speech/hearing, disclosure or waiting indefinitely.

**Evidence:** Review-status understanding, actual support and elapsed wait, handoff completion or barrier, participant control, alternative effort and satisfaction.

### U31 — Direct, shorter and conditional answer

**Requirements:** M98 (RESEARCH), M86/M87/M90 (DELIVERY). **Status:** Not run.

**Setup:** FX-A01; equivalent and accurate presentations, relevant reading, attention, memory and age-related needs, chosen AT/mode.

**Task:** Find whether free cancellation applies to the fictional situation, use the available condition and deadline to choose, request more or less detail.

**Desired outcome:** Material facts usable, condition and exception applied correctly; person can choose detail without having to memorise a previous turn.

**Evidence:** Applied fact rubric with reference available, action/choice, review/repeat, task time expectation, content and preference satisfaction.

### U32 — Follow a procedure and recognise completion

**Requirements:** M98 (RESEARCH), M88 (DELIVERY). **Status:** Not run.

**Setup:** FX-A01; actual supported route, participant-selected mode, optional agreed pause or interruption.

**Task:** Follow instructions to amend a fictional application, use review/back, and determine whether submission has occurred.

**Desired outcome:** Actions, current step and actual completion understood; no loss of progress or mistaken submission.

**Evidence:** Step and state accuracy, help, backtracking, rereading/repeat, comprehension and satisfaction; include cognition, vision, hearing and age-related needs as relevant.

### U33 — Compare and decide without imposed preference

**Requirements:** M98 (RESEARCH), M89/M94 (DELIVERY). **Status:** Not run.

**Setup:** FX-A02; equivalent comparison representation, user-defined priorities; accessible data/voice alternatives.

**Task:** Compare two fictional plans for a chosen duration, identify relevant cost and trade-offs, change a priority, accept or decline a recommendation.

**Desired outcome:** Person can choose according to own priorities, understand material differences and decline without penalty. No required agreement with the recommended option.

**Evidence:** Comparison accuracy, preference/choice fit, ability to find alternatives, effort and satisfaction; include accessible visual and nonvisual comparison.

### U34 — Uncertainty, conflict and clarification

**Requirements:** M98 (RESEARCH), M90–M93 (DELIVERY). **Status:** Not run.

**Setup:** FX-A03; labelled fictional uncertain/conditional and conflicting information, accessible current-source reference, no harmful real advice.

**Task:** Identify which information is established and which requires checking, ask or answer a clarification in preferred mode and choose what to do while uncertainty remains.

**Desired outcome:** Appropriate reliance and verification, safe partial progress, no requirement to express intent in a particular way or interpret a numerical confidence score.

**Evidence:** Applied distinction of information states, claim/source use, clarification and decision; participant explanation in chosen mode, not rote recall or expert-imposed confidence level.

### U35 — Correction, remedy and informed decision

**Requirements:** M98 (RESEARCH), M93–M97 (DELIVERY). **Status:** Not run.

**Setup:** FX-A04; safe announced simulated correction or actual changed fictional condition, optional alternative, no real action or payment.

**Task:** Review an important term, respond to corrected information, choose whether to proceed or decline, determine actual result and find repair or help.

**Desired outcome:** Corrected facts and consequences understood; actual decision matches intent; user retains agency, appropriate reliance and viable remedy.

**Evidence:** Corrected fact use, intended versus recorded decision, available repair, actual state, participant-reported respect/control/trust and satisfaction; stop immediately if unwanted real action occurs.

## 6. Measures, analysis and adverse outcomes

Use the separate five satisfaction domains from the Double FW research plan and W3/W4 guide, with the proposed five-point labelled scale, N/A/did not experience and prefer not to answer outside it. Pilot accessible presentation of the instrument; it is not a diagnostic or validated universal accessibility measure. Report each domain separately, distribution, valid count and missing/skipped/N/A counts. Do not average into a release score.

| Domain or measure | Collection and interpretation |
| --- | --- |
| Navigation (SAT-NAV) | Satisfaction with finding formats, information, source, controls, return and onward route; compare actual discovery and route success. |
| Task Completion (SAT-COMP) | Satisfaction with what was achieved alongside verified service outcome, correction and intended versus actual action. |
| Task Time Expectation (SAT-TIME) | Satisfaction with time relative to expectation; collect expectation before task where feasible; distinguish system waiting, format production/interpretation delay, participant-paced review and agreed pauses. No speed norm. |
| Content Consumption (SAT-CONT) | Satisfaction with understanding and using content; compare applied material-fact rubric with source/reference available. |
| User Preference Support (SAT-PREF) | Satisfaction with chosen language/format, settings, communication and support; record found, applied, effective and unmet preference. |
| Equivalent opportunity | Count unable to start, independent completion, completion with chosen support, moderator assistance, partial, unsuccessful, participant stopped and research stopped. Record alternate access, wait, cost and outcome; usual AT is not moderator assistance. |
| Meaning and accuracy | Predeclare applicable essential fact/condition rubric, allow equivalent signed, spoken, braille or written expression. Report correctly applied items / applicable items, partial or unobserved separately; assess material omissions individually. Use source-aware expert evaluation separately from participant comprehension. |
| Format assurance | Language/format/version checked, specialist review and intended-user involvement documented; availability, actual use, correction and currency checked. Do not turn a count of reviewed assets into an accessibility or comprehension score. |
| Claim and citation quality | For expert assertions, report supported material claims / applicable claims and citations actually supporting claim / assessed citations; record missing, inaccessible, unsupported, stale and conflicting separately. Assess completeness of required citations separately. Never treat citation formatting alone as groundedness or valid proof. |
| Appropriate reliance and agency | Distinguish unsupported acceptance, unnecessary rejection of verified information, correct conditional decisions and seeking verification; record actual decision and user's stated rationale without inferring trust, identity or capacity from behaviour. |
| Harm indicators | Individually review material omission, misleading format claim, incorrect translation/recognition value, inaccessible essential action, false confirmation, unapproved action, forced disclosure, unavailable support, unwanted delay, privacy exposure, distress and participant-reported loss of dignity/agency. |

Agree task-specific acceptance and analysis before execution; no arbitrary universal score or threshold. Report successes among all attempts (including research-stopped), inability to start separately with denominators; no missing result or suppressed subgroup automatically counts as success. Report satisfaction share (4–5 / valid ratings) only as satisfaction, not percent accessible. Use voluntary functional descriptions and actual device/AT/language, report variation, overlap, subgroup denominators, uncertainty and untested combinations. Repeated observations within person are not independent samples. Protect small groups and identity; do not generalise qualitative samples into population rates. Any quantitative comparison requires a suitably designed study; preserve contrary qualitative evidence and investigate consequential harms individually.

## 7. Evidence and traceability

Apply Pass, Fail, Blocked, Not run, Not applicable (machine conventions in AGENTS.md) to expert tests; research produces findings and limits, not conformance passes. For applicable cases with multiple methods, any observed failure is Fail; absent necessary checks without an observed failure means Not run or Blocked as appropriate. Not applicable requires a reason, not an inaccessible target. Report assertion-level results, executed applicable assertions / all planned applicable assertions, and status counts. Never report unrun tests as passed.

Use existing evidence template: requirement and assertion, classification, source revision, applicable scope/exceptions, fixture, actual product/build/model/provider/client/device/AT/language/settings, source/asset version, tester/reviewer role, date, observed/expected result, backend state, protected evidence reference, result, severity/owner, remediation and retest. For specialist content include qualified review scope and provenance, not personal identity in public files. For research include scenario, approved protocol, protected consent reference, pseudonymous participant code, relevant voluntary needs/preferences, task exposure, outcome, support, observations versus interpretation, optional feedback, harm, limitations and follow-up. Store private identifiable data separately and under approved retention/access; no raw signed videos, speech or sensitive transcripts in public evidence.

| Requirement | Expert test | Research scenario |
| --- | --- | --- |
| M74 | T110 | U26, U30 |
| M75 | T111 | U26–U29 |
| M76 | T112 | U27 |
| M77 | T113 | U27 |
| M78 | T114 | U27, U30 |
| M79 | T115 | U28, U30 |
| M80 | T116 | U28 |
| M81 | T117 | U28, U30 |
| M82 | T118 | U29 |
| M83 | T119 | U29 |
| M84 | T120 | U26, U30 |
| M85 | — | U26–U30 |
| M86 | T121 | U31 |
| M87 | T122 | U31 |
| M88 | T123 | U32 |
| M89 | T124 | U33 |
| M90 | T125 | U31, U34 |
| M91 | T126 | U34 |
| M92 | T127 | U34 |
| M93 | T128 | U34, U35 |
| M94 | T129 | U33, U35 |
| M95 | T130 | U35 |
| M96 | T131 | U30, U35 |
| M97 | T132 | U35 |
| M98 | — | U30–U35 |

The integrated [retrieval and governance review package](rag/assurance/README.md) links owning IDs and proposed controls. A retrieval score or catalogue validation is not product evidence.

## 8. Continuous improvement and release review

1. Establish baseline of known barriers, source/format inventory, actual available tasks and routes, specialist assurance and outstanding evidence. Involve affected people in discovery and co-design; fix known avoidable technical barriers before evaluative research.
2. Before release, recommend holding the affected scope for applicable baseline failures, inaccessible essential tasks, unresolved material misinformation or conditions, unapproved consequential actions, serious privacy/safety barriers or missing required evidence. Report accountable disposition and alternatives, not blanket assurances. Qualified safeguarding and legal owners approve actual urgent/regulated protocols; W7/W10 cover those separately.
3. After release, provide accessible feedback and support even for people unable to complete. Agree review cadence, risk trigger and escalation ownership. Monitor proportionate signals (format requests, unavailable or stale assets, source failures, material corrections, repair, alternative completion, time/cost burden, complaints) with approved privacy. Do not collect raw chat, braille content, voice or sign video by default or infer identity, capacity or disability from usage.
4. Investigate source, generation, translation/production, presentation, host and service-state causes separately. Prioritise user consequence, scope and reversibility. Preserve a real equivalent route during remediation; notify affected users of materially wrong information through approved privacy-conscious processes.
5. Improve with affected people and qualified professionals. Compare safe alternatives and actual outcomes and all five satisfaction domains; shorter content, lower production cost, faster completions, higher citation counts or greater conversion do not justify loss of important meaning, access or control.
6. Record hypothesis, owner, version, assertions, before/after evidence and uncertainty; retest relevant expert cases plus actual AT/client, specialist review and moderated research as necessary when sources, models, prompts, languages, review arrangements, formats, renderer or service change. Add negative regression controls without changing holdback sets to manufacture passing retrieval results. Restrict or revert unreliable functionality with a viable alternative and accountable release decision.

## 9. Status

Proposed T110–T132 (23 expert cases, DELIVERY) and U26–U35 (10 moderated research scenarios, RESEARCH outcomes M85/M98). All Not run. Existing applicable BASELINE cases remain required. No expert product result, specialist review of actual assets, device/AT result or participant finding has been collected. The integrated catalogue, retrieval artefacts and repository checks remain review-only and do not establish product or participant results.
