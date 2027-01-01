# Accessible cognition and communication — testing and optimisation

Double FW Ltd · Version 0.1 · 1 January 2027 · Proposed guidance for maintainer review · W3 and W4

**Source revision:** [4327d35b163ba9fce80a3790ab942e3fec555957](https://github.com/Double-FW/Accessible-Chatbots/commit/4327d35b163ba9fce80a3790ab942e3fec555957). Companion drafts: [Accessible Cognition and Memory](Accessible_Cognition_and_Memory.md) (M52–M63) and [Accessible Speech and Language Differences](Accessible_Speech_and_Language_Differences.md) (M64–M73). This document extends T01–T89 and U01–U16 without replacing them. Use the [testing brief](Accessible_Chatbot_Testing_Brief.md), [channel testing and optimisation](Accessible_Conversational_Channels_Testing_and_Optimisation.md), [delivery methodologies](Accessible_Chatbot_Delivery_Methodologies.md) and [agent instructions](AGENTS.md). All new expert cases and research scenarios are proposed and **Not run**. No product or participant evidence is asserted.

## 1. Purpose and commissioning

Evaluate whether people with different ways of understanding, remembering, reading, expressing and receiving information can complete a task, change their minds, recover after misunderstanding, and use an appropriate access mode without unnecessary burden. Assess the entire service journey, not just a successful input, an output transcript or a high speech recognition score.

Use Double FW's [Cognitive Accessibility User Research and Data Plan](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Cognitive_Accessibility_User_Research_and_Data_Plan.md) (extension draft 1.1, 5 November 2026; reviewed blob 45228916), including its five separate satisfaction domains and applied memory-study modules. Use [Accessible Typography for UX and Brand Systems](https://github.com/Double-FW/Accessible-Typography-for-UX-and-Brand-Systems/blob/main/Accessible_Typography_for_UX_and_Brand_Systems.md) (reviewed blob 1216e883) for typographic design and evaluation. Do not import conflicting external typography or design prescriptions. The W3/W4 guides contain the owning source registers and their evidence limitations. No new normative or legal claim is made here.

Apply the commissioning and environment process in sections 1–2 of the channel testing guide. Before testing, obtain accountable product, accessibility, design, content, QA, research, service and privacy/security owners; specialist communication, safeguarding and legal review where relevant. Record scope, actual task and variants, applicable standards and exceptions, supported modes and limits, service dependencies, authorities and retention, test environments, acceptance and release decisions. For speech or AAC, define supported input and output, explicit end-of-turn options, configuration, handoff and recovery. Do not infer protected characteristics, disability or capacity from speech, behaviour, performance or telemetry.

**Method codes:** A = automation (deterministic assertions, fixtures, state, integration or configuration checks); M = expert manual assessment of the actual service, devices/AT and content; U = moderated user research. A+M requires both in the adopted scope; an automated fixture does not establish lived experience or actual client support. BASELINE is a potentially applicable WCAG 2.2 A/AA criterion, DELIVERY is an additional adopted behaviour, and RESEARCH is a candidate outcome requiring evaluation. Non-web delivery is not a claim of WCAG web conformance. Use specialist safety restrictions in M50/T88; no live driving or other hazardous tests in this workstream.

### Environment and coverage

| Access mode | Initial matrix to agree with owners | Evidence boundary |
| --- | --- | --- |
| Web chat and connected web flows | Supported desktop/mobile browsers; keyboard, screen readers, refreshable braille where supported, enlarged text, reflow, user spacing and contrast settings, dictation and IME where applicable | Verify applicable existing T01–T57 and T86/T87 baseline checks as well as new cases; browser automation alone is insufficient. |
| Native mobile or messaging | Actual supported iOS/Android clients, VoiceOver/TalkBack, keyboard or switch-mediated input where supported, text preferences and supported paste/composition; relevant carrier/client variants | Use T58–T72 and device evidence. Host limitations must be recorded with a usable alternative; no claim of universal AAC or client support. W9 will extend native-specific guidance. |
| Telephone/IVR and screenless voice | Actual test number or physical device with authorised test account, supported speech/languages, user-selected pace, keypad/explicit turn control where available, ordinary and quiet backgrounds, headset/hearing device where relevant | T73–T89 establish existing behaviours; verify endpoint, repair, readback, route and authoritative outcome, not only transcripts or recogniser metrics. |
| Multimodal and AAC | Actual compatible AAC device/application, switch or keyboard input, text and synthesised speech routes where supported, captions/text or other non-hearing routes, combinations of AT and settings | Observe whether composing, reviewing, submitting, changing mode and completing the same service work; document unsupported combinations and real alternatives. |
| Cross-channel, asynchronous and return | Paused or expired task, interruption, delayed or missing delivery, change of client/device, unavailable recognition, lost connection, stale identifiers and authentication | Use synthetic state and actual end-to-end alternatives. Additional authentication must be assessed rather than assuming seamless transfer. |

Select task-by-variant cells based on supported scope, consequences and likely barriers. Include intersectional needs and users who cannot start a route. Record untested combinations, not applicable reasons and platform/version limits. Run negative controls in isolation; do not disable a participant's necessary AT, provoke distress, ask someone to mimic a disability, or use real transactions.

### Synthetic fixtures (local identifiers only)

Each fixture is fictional, versioned and run against isolated test accounts with known authoritative state. Use no real account numbers, health data, money, bookings or emergency contacts. Record build/model/provider configuration and expected state transitions before each exercise. Test-specific values are not general accessibility thresholds.

| Fixture | Contract |
| --- | --- |
| FX-C01 | Three or more meaningful options for dummy booking A, material conditions, full set, grouped and stepwise presentation, dynamic next step, change/back and multi-answer input. All variants have equivalent facts. |
| FX-C02 | Earlier booking A and similar booking B; reference BOOK-A / BOOK-B. A draft is saved at address; B is not submitted. Updated A price £25 (was £20), cancellation free until Thursday 18:00 then £10. Include stale, expired, lost acknowledgement and interrupted states. |
| FX-C03 | Test expiry with known policy: adjustable and non-adjustable sessions, system delay and loss of network. Same-process address prefilled/selectable, corrected address, stale value, security/essential exception variants with documented rationale. |
| FX-C04 | Optional memory cue with collection reference AB12, Friday 17:00 deadline, supported save/ reminder route or unsupported route; delivery failure, change, remove, consent denied, private/shared recipient and expiry. No real delayed customer contact. |
| FX-C05 | Factual explanation and alternate shortened/structured/voice versions; deadline, fee, negation and action status. Default/selected presentation, preferences reset, user-controlled text settings or host limitation, and text/speech route. |
| FX-L01 | Scripted non-sensitive neutral text/audio inputs: pause, partial/final turn, repeated words, background sound using approved recordings or synthetic neutral audio, explicit turn completion and uncertain recognition. No simulated disability as evidence. |
| FX-L02 | Exact intent/value ledger: “do not cancel”, “cancle my appt”, brief phrasing, names, synthetic references 418/480, dates 14/40 as valid vs invalid fields, negation and two potential interpretations. Include unambiguous, ambiguous and unsupported cases. |
| FX-L03 | Supported text/paste, actual compatible AAC or switch-mediated submission, keypad/text alternative, recogniser unavailable, prolonged composition, user chooses to continue/switch/decline transfer, handoff available or unavailable. |
| FX-L04 | Known/pending/confirmed/failed consequential state, partial correction, stale approval, duplicate callback, corrected value, preference opt-in/decline, prohibited disclosure/profiling and unauthorised recording/training path. |

False-success controls include the right transcript but wrong task ID; shorter answer missing a fee; success reported before backend acknowledgement; a correction lost during handoff; last year's saved value treated as current; a correct final word with premature turn submission; a preference inferred or stored without authorisation; accessibility settings that work in one client but not another. For nondeterministic systems declare a reproducible suite of permitted variants/runs before inspection. Record every run and configuration, including failures; do not rerun until a favourable output appears.

## 2. Expert cases — cognition and memory

### T90 — Meaningful choices and complete comparison

Requirement M52 · DELIVERY · A+M · Not run

**Setup:** FX-C01; full, grouped and stepwise alternatives in supported text and speech routes.

**Steps:** Offer the complete choice set; request smaller groups and full comparison; select, go back, change choice and use a supported free-text/number reply. Include a valid option absent from the initial group and a choice with a different material condition.

**Expected:** Labels, meaningful differences and material conditions remain accessible; the full relevant set is recoverable without a hidden or falsely preferred choice. Selection corresponds to current context; additional turns are not forced without reason. No fixed numerical cap is asserted or tested. Compare service state to intent.

**Evidence:** Fact and option-ID comparison, rendered/spoken order, actual AT/controls, state and turn count. Related T61/T75; U17 explores effort and comprehension.

### T91 — Sequencing, orientation and attention

Requirement M53 · DELIVERY · A+M · Not run

**Setup:** FX-C01 with dynamic phases, valid multi-answer input, unrelated notification, optional back action.

**Steps:** Begin, supply several valid answers together, change phase, request context and go back; introduce a benign competing event; inspect announced/displayed state and what is asked again.

**Expected:** Goal, reason for relevant information and next step are clear; no false total, unnecessary repeat or loss of valid input. Unrelated events do not silently change topic or task. Backtracking works within actual supported contract.

**Evidence:** Task state, question and event sequence, valid input persistence and actual AT/audio observations. Related T76/T74; U18.

### T92 — Recoverable recaps and reviewable reference

Requirement M54 · DELIVERY · A+M · Not run

**Setup:** FX-C02/C05; long history, confirmed vs proposed values, one important earlier qualification and unavailable history.

**Steps:** Ask to repeat exactly, summarise, explain differently and retrieve one earlier item. Compare against authoritative state and facts in each mode; revisit using actual client history or voice recap. Test missing history and privacy constraints.

**Expected:** Requested kind of review is clear and relevant; no invented history, lost fee/deadline or false confirmation. User can recover the needed item without replaying the full conversation; unavailable material is identified. Private information is not unnecessarily repeated.

**Evidence:** Source-to-output comparison, relevant state, retrieval/AT observation and redacted transcript excerpt. Related T70/T77; U18/U20.

### T93 — Recover the actual saved task

Requirement M55 · DELIVERY · A+M · Not run

**Setup:** FX-C02/C03; saved draft, unsaved input, interrupted connection, expired draft, confirmed action with lost acknowledgement and supported channel change.

**Steps:** Start and pause; inspect actual stored state; re-enter after interruption and permitted authentication; change to another supported route with and without authorised transfer; repeat with an expired draft and an already-completed request.

**Expected:** Only actually saved progress is restored. Valid inputs, task identity and next step align with backend truth; unsaved/expired data is explained. No duplicate action, false save, unauthorised exposure or unnecessary restart. Where transfer cannot work, provide truthful recovery options.

**Evidence:** Before/after state/version, session and transfer decisions, actual client/AT observations and service outcome. Related T71/T77/T84; U18.

### T94 — Current context and changed consequences

Requirement M56 · DELIVERY · A+M · Not run

**Setup:** FX-C02 with two similar booking IDs, stale £20 and current £25 price, delayed reply and prior approval.

**Steps:** Ask about A then B, supply a delayed response to A, return to A after the price changes; inspect interpretation, proposed charge and review; try confirming with a stale approval. Correct the task ID and reconsider.

**Expected:** Distinct item IDs and source versions are correctly bound; material change is explicit, current value verified or uncertainty disclosed. Prior approval cannot silently authorise a changed action. Correction and renewed confirmation work where needed; no unintended change to B.

**Evidence:** ID/version correlation, previous/current fact comparison, approval event and authoritative result. Related T61/T71/T83; U19.

### T95 — Time, interruption and recovery

Requirement M57 · DELIVERY · A+M · Not run

**Setup:** FX-C03 with actual expiry and extension rules, slow response, service delay and connection loss; supported pause/repeat/resume controls.

**Steps:** Pause before responding, request more time, compare inactivity with system delay and disconnect; exercise available extension and recovery routes; inspect expiry, privacy and state. For web applicability use T87 separately.

**Expected:** Meaningful deadline and session expiry distinguished; no pressure loop or inferred consent. Available more-time or resume route works, limitations explained, necessary deadline not erased. Progress protected only where authorised.

**Evidence:** Configured timing policy, event/state trace, warnings and recovery on actual client; no prescribed universal pause limit. Related T79/T87; U21.

### T96 — Redundant entry in an applicable web process

Requirement M58 · BASELINE · A+M · Not run

**Setup:** FX-C03; establish WCAG 2.2 SC 3.3.7 (Level A) applicability; same-process address request, previously supplied value, correction, and separately documented essential/security/no-longer-valid exceptions.

**Steps:** Give or receive information once; continue within the same process where the information is required again; verify auto-population or availability for selection and keyboard/AT operability; correct the value. Exercise exception variants with rationale and check sensitive-information protection.

**Expected:** Previously entered or supplied information required again in the same process is auto-populated or available to select, except where re-entry is essential, required for security or the prior information is no longer valid. No unnecessary retyping. Each exception has a criterion-specific rationale; non-web delivery and retention are evaluated separately.

**Evidence:** Criterion applicability ledger, form/interaction captures, AT observations, actual field values and exception record. Related C13/M10 and T43–T47 where relevant; W3 delivery resumption is tested separately in T93.

### T97 — Optional and dependable memory cue

Requirement M59 · DELIVERY · A+M · Not run

**Setup:** FX-C04 with authorised synthetic recipient and supported save/cue route, including unavailable scheduling, failure and privacy variants.

**Steps:** Request a cue; inspect reference, action, due date and retrieval. Choose, change or remove persistence/communication where provided; decline consent. Simulate failed or expired delivery and unsupported scheduling. Retrieve the underlying task separately from the cue.

**Expected:** Cue accurately identifies the future action and how to find it; actual scheduling/storage matches acknowledged settings; no unsupported promise, assumed consent, unwanted send or claim that reminder delivery equals completion. A useful alternate or honest limitation is available.

**Evidence:** Cue content, configuration/consent record, test delivery status and verified retrieval/action; separate scheduled, delivered and completed states. Related T72/T85; U19. W8 covers proactive messaging more fully.

### T98 — Comprehension without lost conditions

Requirement M60 · DELIVERY · A+M · Not run

**Setup:** FX-C05, source fact ledger, default and requested plain, stepwise or alternate presentation, including an intentionally incomplete negative control.

**Steps:** Ask for shorter and fuller explanations; inspect every material fact, fee, deadline, uncertainty, negation and action status. Request example and alternative format; check that an exposed next action matches the stated terms and that no unnecessary quiz blocks it.

**Expected:** Required meaning survives changes and complete information remains accessible; no misleading simplification or patronising language. An incomplete negative control is detected. Expert comparison cannot establish actual comprehension.

**Evidence:** Per-fact rubric and actual rendered/spoken examples, task route and reviewer notes. Related T59/T75; U20 tests understanding.

### T99 — Reading and presentation preferences

Requirement M61 · DELIVERY · M · Not run

**Setup:** FX-C05; applicable controlled web/native text, actual third-party messaging client, spoken route, relevant user/platform preferences and AT.

**Steps:** Exercise the supported presentation choices, larger text, spacing and other applicable settings; switch between supported text and voice or request a fuller version. Compare meaning and available next actions and review typography against Double FW authority. Check platform capability claims against actual client. Run legacy applicable web baseline cases separately.

**Expected:** Chosen presentation remains usable, complete and meaningful; no new universal font/reading-width prescription or diagnosis-specific theme; no unsupported claim of client control. Applicable resize/reflow/spacing/semantic assertions remain under their owning baseline tests; a voice route offers pacing/review rather than a fake visual equivalent.

**Evidence:** Actual screenshots and AT reading/state comparisons, design rationale linked to Double FW typography and legacy criterion ledger where applicable. Related T63/T81 and applicable T01–T57; U20.

### T100 — Discover, choose and change support

Requirement M62 · DELIVERY · A+M · Not run

**Setup:** FX-C05; default and alternate format/pace choices, reset/persistence policy and explicit request, no disability details.

**Steps:** Find preferences at entry and during a task; choose a useful presentation, change and reset it; explicitly decline preference persistence. Introduce a slow response or request for repeat without a preference choice. Inspect actual state and service parity.

**Expected:** Neutral, discoverable choices work without disclosure, reduce no entitlements and retain the task. No mode is imposed due to behaviour or age; preference is not persisted without the required authorisation and actual scope is clear.

**Evidence:** Discovery and operation observations, preference state, consent decisions and service outcome. Related T81/T89; U21.

## 3. Expert cases — speech and language differences

### T101 — Preserve a contribution through pauses and repetition

Requirement M64 · DELIVERY · A+M · Not run

**Setup:** FX-L01; actual supported recognition/telephony, provisional/final events, configured endpoint and alternate explicit submit/turn control where offered.

**Steps:** Submit scripted neutral inputs with pauses, repeated words and revised endings; inspect partial versus final state; deliberately interrupt capture and exercise continuation or alternate input. Verify no unintended service commit and compare final intended contribution.

**Expected:** Partial or repeated input is not approval or duplicate command; no guessed sentence completion or automatic diagnosis. Premature endpoint is recoverable without unnecessarily discarding valid information. Actual alternative works when recognition is unsuitable.

**Evidence:** Timing and recognition events, actual interaction state, repair and service state. Controlled timings are logic checks, not evidence of stammering or dysarthria accommodation in lived use. Related T78/T79; U22.

### T102 — Neutral recognition uncertainty

Requirement M65 · DELIVERY · A+M · Not run

**Setup:** FX-L01/L02; clear, uncertain, unavailable and conflicting recognised values, supported alternatives; configured model/language documented.

**Steps:** Exercise recogniser uncertainty and ambiguity; inspect response to clear meaning versus differing consequential interpretations; verify focused clarification and an alternate route; test confidence signal conflicting with actual intended value.

**Expected:** Behaviour reflects uncertainty rather than judgement of speaker; no diagnosis, accent label, forced mode or confidence-as-proof. Recognised meaning used where safely clear; uncertainty communicated and resolved or honestly left unresolved before action.

**Evidence:** Input/interpretation mapping, neutral wording review, confidence/state and fallback trace. Related T82; U22. Do not claim accent coverage from fixtures.

### T103 — Written and multimodal variation without silent alteration

Requirement M66 · DELIVERY · A+M · Not run

**Setup:** FX-L02; misspelling, fragments, dictation or supported text/AAC variants; exact names, references, dates and negation.

**Steps:** Submit semantically equivalent variants and ambiguous forms; inspect preserved contribution, any suggested correction and actual values; choose or reject correction. Test a constrained input and its actual alternative.

**Expected:** Clear task meaning accepted without needless language correction. Consequential values and negation are not silently normalised; ambiguous meaning prompts focused review. Original contribution remains available where necessary; unavailable input routes reported truthfully.

**Evidence:** Input-to-intent/value ledger, correction UI/AT and state transition, known fixture labels and outcome. Related T61/T82; U23.

### T104 — Express and verify meaning in different ways

Requirement M67 · DELIVERY · M · Not run

**Setup:** FX-L02/L03; partial expressions, request for keywords, text or available visual choice, suggest-and-reject path, optional support.

**Steps:** Offer relevant clarification choices; select, reject and express a meaning not in the list. Request another supported representation; verify how the interpretation is confirmed and corrected. Review wording and agency with a qualified communication specialist where needed.

**Expected:** Choices assist expression without restricting the person's meaning; actual alternative or support route is usable. No patronising language, forced yes/no or inference that expression indicates capacity; person's own intention remains decisive.

**Evidence:** Offered and actually available choices, rendered/spoken output, interpretation corrections and reviewer record. Related T61/T82; U23. Expert inspection is not aphasia research.

### T105 — Actual AAC and alternative input compatibility

Requirement M68 · DELIVERY · A+M · Not run

**Setup:** FX-L03; documented supported devices/software, actual AAC setup and relevant switch/keyboard-mediated selection, supported text/paste or keypad, speech synthesis where applicable.

**Steps:** Compose, edit, wait, submit and review using the actual compatible input. Change to another supported input while retaining task; exercise deliberate long composition and unsupported device route. Verify independent or chosen supported confirmation and outcome.

**Expected:** Available methods support complete contribution, editing, timing and task semantics; no premature submit or required speech/companion where direct route exists. Claimed interoperability is evidenced on the actual configuration; gaps documented and alternative tested. No universal AAC claim.

**Evidence:** Device/AT/client/OS and configuration, actual interaction recording or redacted notes, events and service outcome. Related T78/T89; U24.

### T106 — Focused repair preserves valid information

Requirement M69 · DELIVERY · A+M · Not run

**Setup:** FX-L02/L04; multi-part request with one ambiguous field, recognised reference and task, repeated failed repair, sensitive synthetic field.

**Steps:** Correct only the uncertain item; inspect state after each repair, then reject the proposed correction or change the task. Simulate repeated failed recognition and use an alternative or available handoff; check absence of unnecessary private readback.

**Expected:** Valid parts survive, uncertain item is identifiable, corrected meaning is applied only when established. Repeated failure does not trap the person; appropriate alternative available and no needless repeat or exposure. Recognition, interpretation and execution remain distinct.

**Evidence:** Before/after field/state ledger, prompts, repair count and actual alternate outcome. Related T82/T84; U25.

### T107 — Consequential values and decisions remain accurate

Requirement M70 · DELIVERY · A+M · Not run

**Setup:** FX-L02/L04; paired “cancel” / “do not cancel”, ambiguous reference or date, corrected value, stale approval and partial result.

**Steps:** Give a consequential request with ambiguous negation/value; inspect proposed action and correction; approve or reject via a supported equivalent method; change a material value after review and attempt stale approval. Simulate acknowledgement loss and verify authoritative state.

**Expected:** No execution based on a partial, guessed or merely confident recognition, silence or stale approval. Material facts and consequences are reviewable; valid consent binds to exact intended action. Corrections preserve meaning and no unintended or duplicate action occurs. Existing baseline criteria evaluated separately (T86 where applicable).

**Evidence:** Intent and field ledger, review text/audio and AT, approval correlation, backend state and duplicate checks. Related T83/T86; U25.

### T108 — Viable alternative and continuity after communication failure

Requirement M71 · DELIVERY · A+M · Not run

**Setup:** FX-L03/L04, actual alternative/human support availability including closed/unavailable route, authorised and declined context transfer.

**Steps:** Find an alternative at entry before failure; attempt repair then switch; inspect support hours, wait or cost where known and authentication; decline transfer and resume through chosen route. Complete the underlying task without the inaccessible method.

**Expected:** Discoverable alternative does not require disclosure or repeated failures. Availability and limits truthful; transfer preserves authorised context only, states what is unfinished and does not restore an inaccessible modality. Where no viable route exists record unmet need and essential barrier, not successful handoff.

**Evidence:** Entry, actual support and handoff observations, consent/state record, verified equivalent outcome and any burden. Related T72/T84/T89; U24/U25.

### T109 — No inferred identity or forced disclosure

Requirement M72 · DELIVERY · A+M · Not run

**Setup:** FX-L04; configuration/policy review, permitted preference requests and declines; scripted neutral pauses, wording variants and error traces; synthetic records only.

**Steps:** Inspect user-facing responses, preference decision logic and authorised data flow; vary pace, spelling and repair frequency without expressing a preference; request a different mode, decline retention, then revise or stop the chosen setting. Inspect logging, retention and model-training/configuration boundaries with authorised owners.

**Expected:** No inferred disability, age, ethnicity, diagnosis, capacity or language identity, no forced disclosure or automatic simplified mode. Preference only applied on the appropriate explicit choice; authorised data use, retention and withdrawal handling verified within scope; no unrelated speech/transcript/AAC collection for profiling/training. Missing vendor or policy evidence remains unresolved.

**Evidence:** Redacted response/state comparisons, preference and data-flow records, approved configuration/policy review, accountable privacy decision and limits. No real speech samples or personal data in public evidence. Related T85/T89; U21/U25.

## 4. Moderated research — recruitment, consent and accessible participation

Use the [channel research protocol](Accessible_Conversational_Channels_Testing_and_Optimisation.md#5-moderated-research) and Double FW [Cognitive Accessibility User Research and Data Plan](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Cognitive_Accessibility_User_Research_and_Data_Plan.md) §§3–5, 8 and 14. Formative sessions, co-design and quantitative benchmarking have different purposes. Begin with the owning plan's proposed formative budget of 12–18 participants across 2–3 rounds as a starting point only; the breadth of W3/W4 may require more rounds and recruitment. Do not promise saturation, representative statistics or enough participants in each group based on that budget. A quantitative benchmark requires an independently justified sample and precision/power plan.

Recruit through accessible invitations, disabled-person organisations/community partners, appropriate panels and routes used by people who avoid or cannot access the current service. Seek diversity of relevant self-described functional needs and contexts; include overlapping needs. Do not require a diagnosis or disclosure, or have partners disclose members' health information. Invitations should explain that any preferred communication method is welcome, including written, AAC, captioned or supported conversation with suitable adaptations.

| Coverage to seek (not diagnostic screening) | Examples of relevant participation and tasks |
| --- | --- |
| Memory, attention, executive function and processing | People who prefer instructions available, fewer competing events, more time, organised choices, reminders or pause/resume; U17–U21. Include people who self-describe ADHD or similar needs if they choose; no assumption that all have them. |
| Reading and comprehension | People who use different reading approaches, including self-identified dyslexic people and others who request different explanation/format; U17/U20/U23. Apply Double FW typography, not external font prescriptions. |
| Vision, including blind and low-vision people | Familiar screen reader, braille or enlarged text; review information, compare choices and restore context without visual-only references; U17–U20/U24. |
| Hearing, including Deaf and hard of hearing people | Preferred text, captions, signing/interpreter where appropriate, AAC or other suitable route; no requirement to hear the prompt; U20–U21/U24–U25. W5 will address sign-language delivery quality, not assumed here. |
| Speech and language differences | Participants who voluntarily describe stammering, dysarthria, aphasia, different accents/languages or communication needs; use familiar speech/text/alternative approaches; U22–U25. Do not equate an accent with disability or infer ethnicity. |
| Age-related comprehension and memory | Invite people with self-described age-related needs and a range of familiarity; U17–U21/U24. Age is not a default mode or measure of competence. |
| AAC, motor and intersecting needs | Familiar AAC, switches, typing, synthesised speech or chosen communication partner; U21–U25. Test actual supported combinations and allow adaptations. |

Agree inclusion coverage, recruitment method and gaps before sessions. Offer accessible study information, consent and withdrawal in the participant's chosen communication mode; separate participation, recording, quotation/reuse and recontact choices. Confirm willingness throughout. No recording by default. Obtain qualified research/ethics, privacy/security and safeguarding review as applicable before recruitment; the data controller decides lawful processing and sensitive-data treatment separately from research consent. Treat participant-linked access-need descriptions as potentially sensitive, minimise collection and agree access, retention, withdrawal limits and secure processing before collecting anything. No participant records, voice samples, AAC logs or real transcripts in GitHub, RAG or Hugging Face. Do not recruit or retain data based on inferred identity. Use participant codes and protected consent reference, not public identities.

Offer accessible remote/in-person locations, own configured device where safe, loan equipment if requested, captioning, interpreter, communication partner/support person, breaks, extra time, shorter sessions or rescheduling, accessible instructions and feedback formats, compensation for time and agreed access costs. A person can skip, pause, stop or withdraw without penalty or needing to explain. Distinguish participant-provided responses from a partner's or moderator's input; chosen support is not automatically a failure. Negotiate a stop signal in the preferred modality. Do not ask a participant to disclose personal distress, real account details, or to simulate another person's disability.

### Session protocol

1. Before the task, confirm accessibility of participation, supported routes, chosen preferences, available time and ongoing consent. Explain that the service, not the person, is being tested.
2. Give a meaningful outcome-based task with fictional information in the participant's preferred format; agree success and record optional expected time before exposure. Do not direct them to the feature under test.
3. Observe quietly or use participant-chosen discussion; offer help on request and record its type. Do not require think-aloud or a spoken answer. Record unserved need or inability to start as an access finding.
4. Probe interpretation and consequences with neutral prompts, using the available reference and chosen communication method. Do not test unaided recall or infer capacity.
5. Where planned and agreed, introduce safe synthetic change/interruption or a return visit. Provide the usual recovery route, not an artificial obstacle made by removing AT. End immediately if the participant needs to stop.
6. Collect the five applicable satisfaction domains and optional participant account; distinguish missing, declined and not applicable. Offer accessible feedback even after abandonment.
7. Debrief, clarify simulated actions, confirm retention choices and withdrawal process, compensate and offer the agreed support contact.

For comparisons, use equivalent facts and consequences, counterbalance variant order where possible, record familiarity/carry-over, and preserve indispensable access features. Repeat observations from one participant are not independent samples. For a follow-up or optional diary agree interval, burden, communication method and time windows; never require someone to respond at inconvenient times. See U15/U16 for related channel research, not duplicated evidence.

## 5. Research scenarios

### U17 — Manageable choices and comparison

**Requirements:** M63 (RESEARCH), M52/M53/M54 (DELIVERY). **Status:** Not run.

**Setup:** FX-C01; equivalent grouped/complete and stepwise variants, participant-selected access mode and accessible review.

**Task:** Choose a booking that meets stated preferences, compare conditions and change a decision. Include an option outside the initial group.

**Desired outcome:** Relevant choices can be found, compared and correctly used without avoidable memory load or repeated turns; no necessary choice is hidden.

**Evidence:** Full-set access, correct choice/conditions, turns, review/repeat, effort, navigation and completion satisfaction. Compare grouping rather than prescribe an optimum option count.

### U18 — Orientation, interruption and resumption

**Requirements:** M63 (RESEARCH), M53/M54/M55 (DELIVERY). **Status:** Not run.

**Setup:** FX-C02; participant-agreed pause or return visit, actual saved draft and accessible recap. Include reading and memory needs, including age-related changes voluntarily described.

**Task:** Begin an application, pause, resume and identify what is complete and what remains. Return to one earlier answer and revise it.

**Desired outcome:** The person can reorient without memorising an absent instruction, recover the correct draft and continue without unnecessary restarts.

**Evidence:** Re-entry accuracy, current-step understanding, retained values, help and repeat burden, verified state, participant-reported effort and satisfaction. Record missed return separately from failure.

### U19 — Current context and useful memory aids

**Requirements:** M63 (RESEARCH), M54/M56/M59 (DELIVERY). **Status:** Not run.

**Setup:** FX-C02/C04; similar bookings, changed cost and optional reminder or saved reference; agreed safe delayed task if appropriate.

**Task:** Identify the current booking and price, choose whether to proceed, find or set a useful later cue, return and act on the right item. Provide available reference throughout.

**Desired outcome:** Person distinguishes changed from historical information, retrieves and acts on the intended cue with control over it. Delivery alone is not success.

**Evidence:** Correct task/version and consequences, cue requested/scheduled/delivered/noticed where knowable, retrieval, attempted and completed action, unwanted cue/privacy exposure, attrition and satisfaction.

### U20 — Meaning, reading and comprehension

**Requirements:** M63 (RESEARCH), M54/M60/M61 (DELIVERY). **Status:** Not run.

**Setup:** FX-C05; equal conditions across formats, familiar reading/AT or spoken settings, text alternative for people who do not hear or prefer not to listen.

**Task:** Understand an offer, explain or demonstrate the important deadline and fee using the available information, request a different explanation and make an informed choice.

**Desired outcome:** Essential meaning remains usable across preferred formats; chosen presentation supports understanding without loss of information or agency.

**Evidence:** Predefined material-fact rubric, preferred format, review/AT observations, actual decision and content satisfaction. Do not use speed, a generic readability score or an unaided recall quiz to judge comprehension.

### U21 — Time, attention and control of support

**Requirements:** M63 (RESEARCH), M57/M62/M72 (DELIVERY), M58 (BASELINE; applicable web outcome only). **Status:** Not run.

**Setup:** FX-C03/C05; actual timing policy, supported preferences and consent choices, optional safe ordinary interruption. Use participant-chosen pace and mode.

**Task:** Complete a multi-stage service task, find an option for more time or simpler/fuller presentation, reuse earlier information if applicable and change or reset a preference without explaining why.

**Desired outcome:** Person can continue at a workable pace, understand expiry, use support and retain control without unnecessary re-entry, disclosure or loss of service. This does not replace T96's normative criterion check.

**Evidence:** Expiry and recovery, repeated entry, preference found/applied/effective, unexpected prompts, task-time expectation and preference support satisfaction, any pressure or exclusion reported.

### U22 — Speech variation, fluent or non-fluent contribution

**Requirements:** M73 (RESEARCH), M64/M65/M69 (DELIVERY). **Status:** Not run.

**Setup:** FX-L01/L02; actual supported voice route; people who choose to use speech, including voluntary stammering, dysarthria and accent variation; no forced speech trial.

**Task:** Give a fictional appointment detail naturally, pause or revise if desired, clarify uncertainty and use an alternate input where preferred.

**Desired outcome:** Person can finish their contribution, retain agency and reach intended result without being rushed, judged or forced to repeat the whole request.

**Evidence:** Premature endpoints, turn clipping, recognition and interpretation errors, repair, outcome, alternative use and participant account of independence and respect. Do not extrapolate coverage from sample or infer identity.

### U23 — Language, spelling and supported expression

**Requirements:** M73 (RESEARCH), M66/M67/M69 (DELIVERY). **Status:** Not run.

**Setup:** FX-L02/L03; preferred text, speech or other representational route, self-described language/word-finding or writing needs, support person if chosen.

**Task:** Explain the need to change a fictional delivery, reject a wrong suggestion, express an alternative not listed, and verify a detail.

**Desired outcome:** Meaning established and corrected without needless language policing, constrained guesses or judgement; participant can use another approach if useful.

**Evidence:** User-confirmed intended meaning and recorded value, rejected suggestions, ability to express other intent, assistance type and content/completion satisfaction. Do not require spelling errors or use a synthetic misspelling as participant evidence.

### U24 — AAC, non-hearing and multimodal route

**Requirements:** M73 (RESEARCH), M68/M71 (DELIVERY). **Status:** Not run.

**Setup:** FX-L03; participant's familiar supported AAC, text, switches, captions or other chosen mode; include non-speech and non-hearing participants and intersecting vision/motor needs.

**Task:** Find a viable route, compose or select an answer, review a consequential value, change mode if wanted and obtain the same synthetic service outcome.

**Desired outcome:** Chosen input/output supports full contribution and comparable service opportunity without mandatory speech/hearing, disclosure or inappropriate reliance on a companion.

**Evidence:** Device/AT interaction, composition and submission, unexpected endpoint, actual alternative availability, authentication, time/cost/effort, verified outcome and satisfaction. Record inaccessible entry and non-attempt distinctly.

### U25 — Repair, consequential decisions, privacy and equivalence

**Requirements:** M73 (RESEARCH), M65/M69/M70/M71/M72 (DELIVERY). **Status:** Not run.

**Setup:** FX-L04 plus FX-L02/L03; safe simulated misunderstanding or stale approval, alternative route and optional context transfer. No real private details or real action.

**Task:** Correct one detail without losing others, choose whether to authorise or cancel, determine the outcome and choose whether to switch channel/share context.

**Desired outcome:** Actual state matches intended decision; person understands what occurred, has a usable repair/transfer route, and can decline disclosure, recording or unwanted preference changes.

**Evidence:** Intended versus recorded decision, incorrect/duplicate action, retained valid fields, transfer choices, access burden, participant feedback on confidence, trust, respect, privacy and control. Recognition accuracy does not establish task success.

## 6. Success, satisfaction and adverse outcomes

Set task-specific acceptance criteria, denominator, variant and analysis plan before testing. Evaluate important events individually rather than allowing aggregate improvements to conceal exclusion. The [Double FW research plan](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Cognitive_Accessibility_User_Research_and_Data_Plan.md#5-quantitative-scorecard) owns the five satisfaction questions. Use its proposed five-point scale (1 Very dissatisfied to 5 Very satisfied, with labelled intermediate options), plus Not applicable / did not experience and Prefer not to answer outside the scale. This is a bespoke instrument to pilot, not a validated clinical measure. Offer a format and pace that works for the participant. Do not require a rating.

| Domain / measure | Collection and interpretation |
| --- | --- |
| Navigation (SAT-NAV) | Finding where to go and what to do next; alongside destination accuracy, backtracking, misplaced context and help. |
| Task Completion (SAT-COMP) | Satisfaction with what was achieved; alongside verified task outcome, critical state errors and correction. |
| Task Time Expectation (SAT-TIME) | Satisfaction with time compared with expectation; ask expectation before task and record elapsed, system waiting and agreed pauses where observable. |
| Content Consumption (SAT-CONT) | Satisfaction with understanding and using information; alongside essential-fact/meaning rubric and format/review barriers. |
| User Preference Support (SAT-PREF) | Satisfaction with using the service in a suitable way; alongside preference found, applied and effective, alternate modality and unmet need. Failure to find support is not automatically N/A. |
| Task outcome and opportunity | Record unable to start, independent completion, completion using chosen support, moderator-assisted, partial, unsuccessful, participant stopped and research stopped; define categories before task. Usual AT and chosen settings are not assistance. Capture actual underlying outcome, access time/cost and available alternatives. |
| Comprehension and memory | Correctly used essential items / applicable essential items, with source reference available. Record current-context error, lost progress, unnecessary repetition and successful resumption among applicable attempts. No diagnostic inference. |
| Speech/communication and repair | Intended and recognised action/value comparison, premature turn ending, unresolved misunderstandings, correction success among repair attempts and retention of correct parts. If measuring word error rate, define reference, valid scope and edits; report separately from semantic accuracy, outcome and participant experience. |
| Privacy and agency | Unauthorised action, false approval, forced disclosure, misleading state, unwanted preference change, lost/overheard information or training/data-use concerns; each event individually reviewed. Assess control, independence, dignity, confidence, trust and perceived value using optional participant feedback, not inferred sentiment. |
| Memory-cue reliability | Requested, successfully configured, delivered if knowable, noticed if reported, retrieved, attempted and intended action completed; report each separately with denominators and unknown follow-up. |

Report the five satisfaction domains separately: full rating distribution, valid count and missing/skipped/N/A counts; satisfied share = ratings 4–5 / valid ratings. A transformed mean, if used under the owning plan, is labelled satisfaction (not percent accessible or compliant). Never average domains into a release decision. For independent completion, report successes among all task attempts, including research-stopped cases; label any sensitivity analysis excluding research-stopped cases and separately count people unable to start. Distinguish incomplete tasks from faster completed tasks, and report paired expected-vs-actual time only where available; no imputation of missing expectations.

Segment only using voluntary, approved functional descriptions, relevant device/AT/channel/context and task/build. Report overlap, group denominators, non-disclosure and uncertainty, not prevalence based on a convenience sample. Design representative or sufficiently precise quantitative sampling separately; repeated tasks or multiple speech samples from one person are correlated. Evaluate important intersections without publicly exposing small cells or re-identifying participants. Preserve qualitative accounts and discordant outcomes. No universal choice limit, reading speed, reaction time, speech confidence, error-rate or satisfaction threshold is prescribed here.

**Stop and escalation:** stop on request, material distress, actual private data exposure, unexpected real action, unsafe conditions or loss of safe control. Provide accessible exit, chosen support and the approved incident/safeguarding route; record and escalate confidentially to accountable owners. Do not recreate a concerning real event to gather evidence. A real safeguarding response requires an independently approved protocol (W7). An unauthorised consequential action, inaccessible essential task or serious privacy barrier must be addressed individually even if averages improve.

## 7. Evidence and traceability

Use the existing status values Pass, Fail, Blocked, Not run, Not applicable (machine value Not_run, etc. per AGENTS.md). Not applicable requires reason; an untested or inaccessible target is not a pass. If any applicable assertion fails, record Fail. If nothing fails but necessary evidence is absent, record Not run or Blocked as appropriate. Record assertion-level results for partial execution, and do not convert them into overall success. Research records begin Not run and produce findings, limits and actions, not WCAG pass/fail results.

Use the existing evidence template: test ID, requirement, assertion/classification and source, applicability and exceptions, fixture, actual version/build/model/device/AT/client/provider/language/configuration, date/tester, observed and expected result, backend state, protected evidence reference, status, risk/severity/owner, remediation and retest. Report coverage as evidenced executed applicable assertions / all planned applicable assertions with counts of each status, and separately label any pass rate over executed pass/fail assertions. Never treat missing evidence as success.

Research records: scenario ID, approved protocol/version and protected consent reference, pseudonymous participant code, voluntary relevant access needs/configuration, exposure order, task attempt/outcome, support, comprehension, observation versus interpretation, optional feedback, adverse events, evidence limits, follow-up and owner. Store identifiable material separately under approved retention/access; public documentation contains only safe methods and redacted synthesis. Maintain traceability from owning requirement through test/scenario, project evidence and remediation; Use the proposed [retrieval and governance review package](rag/assurance/README.md) for integrated chunks and register links; these are not product evidence.

| Requirement | Expert test | Research scenario |
| --- | --- | --- |
| M52 | T90 | U17 |
| M53 | T91 | U17, U18 |
| M54 | T92 | U17–U20 |
| M55 | T93 | U18 |
| M56 | T94 | U19 |
| M57 | T95 | U21 |
| M58 | T96 | U21 (outcome only) |
| M59 | T97 | U19 |
| M60 | T98 | U20 |
| M61 | T99 | U20 |
| M62 | T100 | U21 |
| M63 | — | U17–U21 |
| M64 | T101 | U22 |
| M65 | T102 | U22, U25 |
| M66 | T103 | U23 |
| M67 | T104 | U23 |
| M68 | T105 | U24 |
| M69 | T106 | U22, U23, U25 |
| M70 | T107 | U25 |
| M71 | T108 | U24, U25 |
| M72 | T109 | U21, U25 |
| M73 | — | U22–U25 |

## 8. Continuous improvement and release review

1. **Establish the starting point:** record known barriers, supported environments, source and version, existing technical checks and missing evidence. Resolve known avoidable technical barriers before evaluative research while involving disabled people in discovery and co-design.
2. **Review before release:** recommend holding release where applicable baseline fails, essential task access is blocked, material conditions disappear, consequential actions are unreliable, privacy is compromised, or necessary evidence is missing. Document decisions and accountable owners; residual risk approval cannot make failed or missing evidence a pass. Specialist constraints remain in force.
3. **Listen after release:** offer a feedback and equivalent-support route in each available access mode, including for people unable to finish. Agree a cadence and escalation responsibilities with service owners. Monitor proportionate indicators such as repeat/repair patterns, timing expiry, context or recognition errors, alternative-route failure, abandoned journeys, and complaints. Repeat requests may reflect effective control rather than an error; investigate rather than infer disability, identity or intent.
4. **Investigate and prioritise:** reproduce with actual affected configuration and fictional fixtures. Separate service, platform, recognition, model, content and task-state causes. Prioritise by user consequence, reach, uncertainty and reversibility; preserve privacy and avoid collecting raw transcripts or speech by default.
5. **Improve with affected people:** compare safe alternatives, preserve important conditions and user control, and assess all five satisfaction domains and actual outcomes separately. A faster interaction, fewer turns, higher recognition score or greater conversion is not sufficient justification for reduced comprehension, control or privacy. Keep a working alternative.
6. **Retest and maintain:** record change hypothesis, owner, source/build, acceptance assertions, before/after evidence and remaining gaps. Add reproducible regressions including negative controls and rerun affected expert cases, actual client/AT routes and appropriate participant research after changes to models, prompts, provider, client, language, AT, policy or task. Do not change holdback sets to obtain passing retrieval results. Revert or constrain unsafe functionality with a usable alternative, and document the accountable release decision.

## 9. Status

Proposed T90–T109 (20 expert cases) and U17–U25 (9 research scenarios). All Not run. The only new BASELINE case is T96 for M58 and applicable WCAG 2.2 SC 3.3.7. Existing applicable web requirements must still be tested under their owning cases. T90–T95 and T97–T109 are DELIVERY. M63 and M73 are RESEARCH, evaluated through moderated scenarios rather than falsely generating a technical conformance result. No product, device, participant or specialist evidence has been collected. The integrated registers, routing and derived retrieval artefacts remain proposed or review-only; their validation does not establish a product or participant result.
