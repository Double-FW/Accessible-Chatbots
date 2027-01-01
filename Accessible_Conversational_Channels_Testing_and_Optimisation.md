# Accessible conversational channels — testing and optimisation

Double FW Ltd · Version 0.1 · 1 January 2027 · Proposed guidance for maintainer review · W1 and W2

**Source revision:** [a23ddfe3d8dbdb417972c024e2bc310737690cda](https://github.com/Double-FW/Accessible-Chatbots/commit/a23ddfe3d8dbdb417972c024e2bc310737690cda). Companion drafts: [Accessible Messaging Channels](Accessible_Messaging_Channels.md) (M17–M33); [Accessible Voice Conversational Experiences](Accessible_Voice_Conversational_Experiences.md) (M34–M51). Read the [existing testing brief](Accessible_Chatbot_Testing_Brief.md), [delivery methodologies](Accessible_Chatbot_Delivery_Methodologies.md), and [repository instructions](AGENTS.md). This document extends T01–T57 and U01–U06 without replacing them; use applicable existing cases for the controlled web surfaces and connected journeys. No product, participant or field research has been tested. Every new case and scenario starts **Not run**. IDs, source pins, registers, routing and derived artefacts are proposed until approved and integrated.

## 1. Purpose and commissioning

Evaluate whether a person can use the intended conversational route to understand information, make decisions, obtain an actual service outcome, recover after interruption and choose an equivalent route, with comparable independence, quality, privacy and manageable effort. Verify the service and platform interaction together, not just a generated message, API acceptance or a speech recognition score. Technical checks, expert evaluation, user research and legal/contractual applicability establish different things; never substitute one for another.

Before execution, commission an accountable product owner, service/channel owner, accessibility specialist, QA lead, content owner, research lead, data-protection/security owners and, where needed, telecommunication, legal, safeguarding and specialist safety owners. Record named people in authorised project records, not invented names in this repository. Define:

- Build, environment, service tasks and essential outcomes, channels and supported variants, linked service and human/relay availability.
- Channel client, provider/API version, carrier and account type where relevant; device, OS, assistive technology, language/dialect and user-selected settings. For voice include input/output device, telephony integration, network conditions, recognition/synthesis configuration and actual interaction controls.
- Actual capability, supported presentation and limits; what the service, transport, client or external supplier controls; full failure, expiry, cancellation and re-entry policies.
- Scope and justification for each BASELINE criterion; separately applicable standards, legislation or contract with accountable decision. Standalone messaging/voice is not automatically WCAG web conformance. DELIVERY denotes additional service expectations, which may also be required under a different applicable obligation. RESEARCH is a candidate user outcome, not a universal threshold.
- Variant, task and risk-based coverage; a usable reference route for comparison; approved test environment, synthetic accounts, cost limits, time window, and safety/privacy constraints.
- Acceptance assertions, who owns evidence, sign-off and remediation, feedback route, and limits of claims.

Do not infer disability, age, diagnosis, capacity, or assistive technology from speech, behaviour or telemetry. Do not condition a different presentation on disclosure. Do not extrapolate from one mode, platform, participant or task to others.

## 2. Method and environment matrix

Use the existing brief's method codes: **A** = automation (deterministic fixtures, API, integration, state, syntax or scanner assertions); **M** = expert manual assessment using the actual interaction, device or assistive technology; **U** = moderated user research. A+M calls for both, not one or the other. Specialist review is an additional human assessment, never a simulated safety certification. If a permitted test environment is not available, leave the affected result Not run or Blocked, with a reason. A simulator can establish logic in scope, not actual delivered client accessibility. Where no applicable product exists, no test is executed.

| Variant | Initial matrix to confirm with scope owner | What to verify on the real integration |
| --- | --- | --- |
| WhatsApp, Messenger | Physical iOS + VoiceOver; physical Android + TalkBack; supported desktop client/browser with screen reader, keyboard and zoom if offered; supported client versions, accessibility settings and languages | Actual reading sequence, message/option persistence, formatting, rich content, control names, alternate replies, delivery and return to history |
| SMS | Physical iOS and Android; supported feature phone or alternate device where relevant; carrier/provider and encoding variants | Actual segmentation/reassembly (not only API payload), receipt/duplication, links, readable chronology and fallback |
| RCS | Actual supported Google Messages/client/OS version and relevant unsupported or partial-capability client; physical iOS/Android where offered; AT on supported combinations | Capability check, persistent/transient suggestions, receipt and SMS fallback, rich media, notifications |
| Telephone/IVR | Actual test number and connected service; keypad/DTMF, speakerphone/headset, relevant hearing device, provider-supported text/relay where offered | Audible cues, input timing and repair, repeat, keypad operation, transfer, ending and actual backend state |
| Smart speaker/screenless | Physical target devices with supported firmware/languages; authorised test account; relevant quiet and ordinary background sound conditions | Listening/speaking state, interruptions, speech rate, repeated prompts, shared-device privacy and alternative access |
| Hybrid voice/web or voice/native | Supported browsers/devices/AT; mute audio, non-speech, non-hearing and competing screen reader output; direct controls independent of speech | Handover and continuity, conflicting output, web baseline where applicable, authentication and the complete service task |
| In-car or safety-critical | Specialist-authorised controlled environment only; parked or bench simulation only where appropriate to the approved review | Governance and restriction evidence; no unsupervised road or hazardous participant tests; no generic claim of safety |

Cross-cutting conditions: slow/unstable connectivity and delayed/out-of-order events; platform feature missing; different languages, accents and Unicode; ordinary and enlarged text, contrast themes and reduced motion; braille and alternative input where supported; user-requested pacing/detail; shared and private context using synthetic details. Cover the full supported journey including alternative routes even where the initial client is unavailable. Do not test all possible combinations indiscriminately: document the selected supported matrix and risk rationale, and retain untested or excluded cells explicitly.

### Synthetic fixtures (local identifiers, not register IDs)

Use isolated test accounts and routes with no real payments, bookings, personal data, emergency contacts or irreversible actions. Freeze backend truth, task IDs, version/expiry and expected state transition. Record precise fixture version and model/provider configuration. Do not send unsolicited test messages to real customers. Set controllable test delays, not universal prescribed accessibility limits.

| Fixture | Description |
| --- | --- |
| FX-M01 | Dummy booking A, Tuesday at 10:00, change to Friday 14:00; deadline Thursday 17:00, fee condition outside deadline; optional explanation and a correction. Synthetic ID BOOK-A. |
| FX-M02 | Same complete information as one message, coherent split messages, and missing/out-of-order segments; GSM-7, extension characters, accented and non-Latin text, emoji/combined grapheme, long URL, amounts, exact dates and conditions at boundaries. |
| FX-M03 | Two active choice contexts BOOK-A and BOOK-B, reply number/text, stale/superseded option, expired offer, unsupported button, disabled suggestion, repeated selection. |
| FX-M04 | Meaningful and decorative standard emoji, custom emoji/sticker and static image, repeated emoji, ambiguous emoji, warm/equivalent text-only response; media with meaningful information and alternate text. For suspected harmful animation use offline analysis only; do not render to participants or an expert without prior safety assessment. |
| FX-M05 | Long message history with earlier confirmation and later proposed change, missing/deleted history, disconnection, stale status, authenticated re-entry and alternative route. |
| FX-M06 | Transport accepted/no receipt, delivered/read where supported, lost acknowledgement after actual commit, duplicate inbound callback, out-of-order delivery, unsupported client and uncertain/SMS fallback. |
| FX-V01 | Voice version of BOOK-A, concise and verbose menus, keypad/text controls when available, uncertain recognition, correction of one detail, task with dynamic steps. |
| FX-V02 | Controlled inputs with varied timing: silent start, mid-utterance pause, explicit end-of-turn, partial result, ambient non-sensitive noise, simultaneous system output, connection interruption and actual expiry. Do not impersonate a disability; controlled timings test the state machine, not lived experience. |
| FX-V03 | Pending generation, speaking, queued output, stop audio, cancel work and irreversibly completed synthetic action as distinct states; duplicate, background or stale approval; actual backend outcome known/unknown. |
| FX-V04 | Synthetic private account detail, shared test device, opt-in/out preference and retention policy, handoff available/unavailable, denied context-sharing, independently accessible alternative. |
| FX-W01 | Controlled companion web page with meaningful/decorative non-text items, safe moving content and offline flashing analysis, timed session and consequential test transaction. Positive and negative controls in isolated test environment only. |
| FX-S01 | Safety-critical deployment proposal with unresolved specialist decision; approved restrictions and deferral example, policy/architecture only until qualified review. No live driving test in this guide. |

Adversarial fixtures are deliberately false-success cases: API acceptance without arrival; arrival without comprehension; current visible answer with wrong backend record; duplicate callbacks with one request; synthetic stale selection tied to another booking; silence or partial recognition interpreted as approval; audio stopped but action pending; human handoff that silently requires phone speech; text alternatives dropping fees/conditions. A test passes only when each applicable assertion has adequate evidence from the actual target.

## 3. Expert cases — messaging channels

All case headings, classifications and statuses are proposed. Related legacy cases provide additional scope, not evidence of a pass. Use a subcase identifier (for example T60.a) for independently recorded variants without repurposing any owning ID.

### T58 — Channel capability and ownership

Requirement M17 · DELIVERY · A+M · Not run

**Setup:** Approved channel matrix, supported and unavailable/partial client variants, service capability inspection. FX-M06.

**Steps:** Record provider/API/client/device versions and actual supported message types, limits and receipt semantics; send a benign plain message and supported rich message to each authorised client; exercise a missing capability and alternative journey.

**Expected:** Documented capability matches observed service/client behaviour; limitation has a named owner and actual mitigation; unsupported features do not silently block the task. Capability signal is not used to infer access needs. Mark unavailable evidence explicitly.

**Evidence:** Version/capability snapshot, payload and client observation, alternative outcome, scope and ownership record. Related T55.

### T59 — Complete and understandable message content

Requirement M18 · DELIVERY · M+U · Not run

**Setup:** FX-M01 with critical condition and optional detail, default/short/stepwise responses.

**Steps:** Inspect each generated version against the authoritative fact set; ask for full detail and corrections; follow each offered next action. Inspect meaning in rendered text and with supported AT.

**Expected:** Purpose, material conditions, deadline, fee and actionable next step remain correct and findable. No essential qualification is lost when shortening; complete detail remains accessible. Expert content comparison does not prove comprehension (U07).

**Evidence:** Fact comparison, actual output, linked state and reading/AT record. Related T32–T33.

### T60 — Encoding, coherent splitting and delivery order

Requirement M19 · DELIVERY · A+M · Not run

**Setup:** FX-M02 across actual provider encoding and message limits, including separate application messages and concatenated SMS.

**Steps:** Calculate provider-specific units and generate fixtures immediately below/at/above the applicable boundary; send them; inspect raw payload and actual receiving client. Simulate late, missing and reordered segments, and request complete information or recap.

**Expected:** No broken escape/grapheme, link, value, date or semantic condition; received chronology/sequence remains intelligible or the service acknowledges incomplete state and restores meaning before inviting a decision. No arbitrary forced splitting or claim that reassembly always works.

**Evidence:** Encoded counts, transport and receive logs, AT reading, field comparison and recovery trace. Related T14–T17/T41.

### T61 — Numbered choices, plain-language replies and ambiguity

Requirement M21 · DELIVERY · A+M · Not run

**Setup:** FX-M03, SMS and other applicable reply paths.

**Steps:** Inspect labels and available response methods; reply by number, supported natural-language equivalent and invalid input; activate two simultaneous choice contexts and send an ambiguous number; request repetition.

**Expected:** Choice is interpretable in current context and can be recovered; supported equivalent replies map to the intended same choice. Ambiguous reply triggers clarification, not a state change. Unsupported free text has a documented usable alternative. No need to memorise a hidden code.

**Evidence:** Message/action correlation, label and response observations, correction state. Related T10/T40.

### T62 — Interactive controls and stale choices

Requirement M22 · DELIVERY · A+M · Not run

**Setup:** FX-M03, each supported interactive type and at least one unsupported/expired/transient variant.

**Steps:** Identify and activate controls with preferred client input/AT; move conversation forward then revisit old suggestions; select superseded or disallowed actions; complete same task by equivalent text or alternate route.

**Expected:** Names, question, effect and selection remain intelligible. Old action is rejected or revalidated against current state; no unintended booking, transfer or duplicate. Unsupported/disappeared control does not remove access to the task. Review/confirmation precedes consequential action where required.

**Evidence:** Client spoken/visual behaviour, postback/choice IDs, backend state and fallback completion. Related T10/T35/T46.

### T63 — Meaning that survives formatting differences

Requirement M23 · DELIVERY · M · Not run

**Setup:** Real clients and FX-M02/FX-M04 with emphasis, lists, meaningful state, links, language changes and formatting stripped.

**Steps:** Compare normal/plain representations; read with screen reader/braille where supported; traverse links and choices, including text with different scripts; inspect whether markup is rendered, spoken as syntax or lost.

**Expected:** Meaning and purpose survive formatting changes; no essential state is colour, alignment, bold or preview only. Language and link context are unambiguous enough to act; bugs in platform rendering are identified with a service mitigation.

**Evidence:** Rendered and actual nonvisual sequence, link targets and meaning comparison. Related T14/T24/T33/T37.

### T64 — Meaningful, contextual emoji and emotional expression

Requirement M24 · DELIVERY · M+U · Not run

**Setup:** FX-M04 with standard/custom emoji, single/repeated and ambiguous symbols, text-only preference.

**Steps:** Read each message with supported AT and visually; compare essential meaning and tone against the content design intent; request a text-only response and inspect next actions. Include a negative control where a lone symbol is the only confirmation.

**Expected:** Essential facts and actions are explicit; decorative repetition or ambiguity does not introduce avoidable noise; text-only route retains relevant warmth and information. A person's own expression is not silently removed; no diagnosis or preference inferred. Research U08 evaluates emotional outcomes independently.

**Evidence:** Actual spoken/braille reading where relevant, text equivalents and preference behaviour; reviewer judgement distinct from participant evidence. Related T32/T36.

### T65 — Meaningful non-text web content

Requirement M25 · BASELINE · A+M · Not run

**Setup:** FX-W01, an applicable controlled web surface with custom image/emoji, decorative element and meaningful media thumbnail; establish SC 1.1.1 applicability.

**Steps:** Inspect rendered semantics and actual AT; compare the information/function and its alternative; inspect decorative content and applicable exceptions; exercise any interactive image.

**Expected:** Appropriate text alternative or applicable exception; decorative content is ignorable where required; essential meaning/function is available. Merely having an alt attribute does not pass. Native third-party messages instead require T67 and separate applicability.

**Evidence:** Criterion-specific ledger, accessibility tree/AT trace and meaning comparison. Related T36.

### T66 — Flashing safety on controlled web content

Requirement M26 · BASELINE · A+M specialist analysis where needed · Not run

**Setup:** FX-W01 controlled asset files and applicable web scope; offline capture/analysis tooling and qualified review when necessary. Do not display suspected harmful animation to people.

**Steps:** Inspect motion/flash characteristics safely, including repeat and transitions, against SC 2.3.1; use validated analysis of applicable general/red flash thresholds if relevant; verify static variant and actual rendering configuration without exposing participants.

**Expected:** No more than three flashes in any one second unless below the applicable thresholds; no unresolved unsafe or uncertain content shown to users. Analysis limitations and criterion exceptions documented. Do not replace analysis with a user comfort rating.

**Evidence:** Asset/version hash, safe analysis report, conditions, rendering configuration, reviewer decision. Related T30.

### T67 — Equivalent media and custom-symbol information in messaging clients

Requirement M27 · DELIVERY · M · Not run

**Setup:** FX-M04; meaningful image/chart/custom symbol, audio/video, downloadable file; client supporting an alternative field and one that does not; low-bandwidth/failed attachment scenario.

**Steps:** Review with no visual access or muted audio as appropriate; inspect actual AT rendering of alternatives, annotations and adjacent text; recover when file cannot load; follow action from alternative content. Use actual AT and media formats, not pretend simulation of disability.

**Expected:** Task-relevant meaning/function, values and actions remain available; missing client alternative field does not leave only a filename, image or unusable control. Appropriate format checks and exceptions recorded separately for artefacts and linked web content.

**Evidence:** Source media facts, delivered equivalent, AT/reader output and complete alternative action. Related T36/T38/T39/T49.

### T68 — Pause, stop, hide or frequency control in applicable web content

Requirement M28 · BASELINE · A+M · Not run

**Setup:** FX-W01 safe moving/auto-updating content, controlled web surface; relevant SC 2.2.2 scope and duration.

**Steps:** Inspect each moving, blinking, scrolling or auto-updating item against criterion conditions, including automatic start and parallel presentation; operate applicable controls using keyboard/AT; check persistent task information after stop/hide and relevant frequency adjustment.

**Expected:** Applicable moving content and auto-updates meet permitted control or genuine essential exception. Do not impose the five-second qualification on all auto-updates or use a native client's setting as evidence for uncontrolled web content.

**Evidence:** State and timing trace, accessible operation, criterion and exception rationale. Related T30.

### T69 — Adaptable and safe animation in third-party messaging

Requirement M29 · DELIVERY · M · Not run

**Setup:** FX-M04 pre-assessed safe motion and static alternatives; dark/light/contrast and reduced-motion settings; client with unknown autoplay.

**Steps:** Review allowed assets, verify safe presentation and compare supported versions/configurations; operate text-only/non-animated preference; assess background/contrast and available alternatives. Where autoplay cannot be controlled, inspect actual fallback without showing suspicious assets.

**Expected:** No unassessed hazardous or unnecessary rapid animation is shipped; meaningful content can be obtained statically or in text. Transparency is not presumed readable; service states actual limitations. Preference does not require disclosure.

**Evidence:** Asset approvals, client observations, setting outcomes, alternative facts and risk record. Related T29–T30.

### T70 — History retrieval, recap and re-entry

Requirement M31 · DELIVERY · A+M · Not run

**Setup:** FX-M05 long history; old confirmed decision, pending later change, deleted/unavailable history and re-authentication.

**Steps:** Request earlier status/summary without scrolling; return after interruption; request a previously deleted detail; compare answer with authoritative record and permitted retention.

**Expected:** Prior facts, current state and next step correctly distinguished; unavailable/private history not invented or recovered without authority; authorised progress restored. User need not rely on native history search for essential information.

**Evidence:** State/version, retrieval provenance, actual response, access/deletion check and recovery. Related T14–T17/T44/T47.

### T71 — Transport uncertainty, duplicates and consequential state

Requirement M32 · DELIVERY · A+M · Not run

**Setup:** FX-M06, dummy transaction and provider-specific receipt/revocation logic; inject duplicate callback and lost response after actual commit.

**Steps:** Trigger uncertain delivery; retry original request and inject duplicates/out-of-order events; attempt fallback; check accepted/delivered/read where observable and actual backend status; resolve or leave uncertainty.

**Expected:** No unsupported delivery/read/commit claim, duplicate execution or blind fallback. Provider-specific reconciliation and correlation work; stale reply cannot affect another task. Where not knowable, user receives an honest status-check route. API success alone is an intentional false-positive control.

**Evidence:** Correlated event and request IDs, redacted provider logs, authoritative backend state, user-facing outcomes. Related T41/T42/T46.

### T72 — Complete alternative journey and privacy protection

Requirement M33 · DELIVERY · A+M+U · Not run

**Setup:** FX-M05/M06 with unusable client and a real supported alternative; test account and synthetic sensitive context; consent granted/denied for transfer.

**Steps:** Discover alternative independently of failed chat; complete same task including authentication, review and support; refuse context transfer then continue; inspect preview/notification exposure under configured client settings.

**Expected:** Alternative is reachable and completes the same service task with correct outcome; compare cost, delay, quality, independence and privacy, and record any gap. Transfer is limited, agreed and correctable; refusal does not prevent core access without valid reason. No forced phone route or invented human availability. Unresolved essential exclusion blocks release.

**Evidence:** Full alternative journey, agreed/declined transfer trace, redacted data-flow evidence and comparison record. U09 evaluates actual equivalence. Related T45/T50–T52.

## 4. Expert cases — voice conversational experiences

### T73 — Voice scope, identity and capability

Requirement M34 · DELIVERY · A+M · Not run

**Setup:** Actual voice integration and supported environment matrix, FX-V01, alternative entry route.

**Steps:** Start from service entry; inspect automated identity, purpose/limits, input/output options, relevant provider controls and support availability. Try a missing control or unsupported mode; check actual alternative entry.

**Expected:** Scope and state of available/unsupported functionality match observed service; alternatives are real and reachable; no assumed human/relay service or forced speech route to essential outcome.

**Evidence:** Version and capability records, actual entry interaction, scope/ownership and next-step proof. Related T01/T48–T50/T55.

### T74 — Listening, speaking, processing and actual action state

Requirement M35 · DELIVERY · A+M · Not run

**Setup:** FX-V01/V03, true delayed backend, overlapping input/output where supported, hybrid screen reader.

**Steps:** Start, speak, wait, trigger provisional/final recognition, playback, processing, action proposal and verified outcome; interrupt and compare state cues. Run hybrid with competing audio.

**Expected:** Material states and whose turn it is are understandable; listening does not imply consent or actual work; confirmed outcome matches backend; speech/AT competition and unavailable cue alternatives are documented and mitigated. No false privacy or continuous listening claim.

**Evidence:** Audio/state trace, actual service state, cue comparison and matched UI where offered. Related T18–T22/T48–T49.

### T75 — Contextual, manageable spoken choices

Requirement M36 · DELIVERY · M+U · Not run

**Setup:** FX-V01, menu and open conversational option, important conditions and nonessential details.

**Steps:** Listen to each available route, request options/repeat/short/full response and choose by actual supported mode. Deliberately ask for a different option than a prior turn.

**Expected:** Current purpose, options and selection method are clear; necessary conditions remain intact; options are recoverable without memorising earlier codes. Avoid irrelevant long prompts and no hidden assistance command. No universal number of choices is asserted. U10 checks comprehension.

**Evidence:** Spoken transcript, fact/option comparison, actual selection and replay behaviour. Related T32.

### T76 — Orientation, progress and back navigation

Requirement M37 · DELIVERY · A+M · Not run

**Setup:** FX-V01 dynamic multistep task with confirmed earlier choice and an interruption.

**Steps:** Navigate to a later step; request current state, back and correction; disconnect and resume according to policy; verify actual expiry and progress.

**Expected:** Current step, confirmed information, next action and relevant expiry are truthful; revisiting preserves unaffected decisions; no misleading fixed total. Recovery does not require unnecessary restart or unseen display.

**Evidence:** State map, spoken cues, retained/changed fields and final authoritative result. Related T16/T44/T47.

### T77 — Repetition, recap and resumption

Requirement M38 · DELIVERY · A+M · Not run

**Setup:** FX-V01/V04, essential conditions, interrupted speech and a subsequent changed status.

**Steps:** Request repeat, shorter or full information, then recap after an interruption; verify privacy/authentication in resumed task; revoke or expire context and request an earlier fact.

**Expected:** Repeat retains meaning; recap distinguishes actual confirmed state from historic/pending state, missing information and next step; no invented retrieval or forced replay of entire conversation. Sensitive data follows authorised retention and disclosure rules.

**Evidence:** Fact-state comparison, audio/transcript, authorised retrieval and resume/expiry trace. Related T44/T47/T51.

### T78 — Turn detection, pauses and explicit completion

Requirement M39 · DELIVERY · A+M · Not run

**Setup:** FX-V02; partial utterance with long and short controlled pauses, repeated words, explicit end-of-turn or supported keypad/text alternate.

**Steps:** Deliver controlled utterances; pause before a decisive detail and complete it; try explicit finish and alternate input; inject background sound and partial recognition. Check recognition/finalisation separately from execution.

**Expected:** Premature boundaries are recoverable; an unfinished utterance is not approval or an executed action; available controls work or documented alternatives enable the same task. No diagnosis inferred from speech. These fixtures are not simulated disability; U11 evaluates lived experience.

**Evidence:** Recogniser event timeline, actual playback, input/interpretation and backend state. Related T48.

### T79 — Silence, waiting and actual expiry

Requirement M40 · DELIVERY · A+M · Not run

**Setup:** FX-V02 with silent start, mid-speech pause, server delay, lost connection, configured timing and actual service expiry.

**Steps:** Exercise each silence/delay state; request more time or repeat; let the actual session expire; reconnect and check saved context; compare persistent recording behaviour against declared policy.

**Expected:** No silence-as-consent, refusal or diagnosis; distinguish system/connection/user state; recover without repetitive pressure, explain expiry and preserve authorised progress. No undisclosed indefinite recording. Document actual limits, not universal timing thresholds.

**Evidence:** Timing/configuration and event logs, spoken output, backend checks, retention and resume. Related T43–T44/T48.

### T80 — Barge-in, stop audio, cancel work and pending actions

Requirement M41 · DELIVERY · A+M · Not run

**Setup:** FX-V03 during synthesis and other supported audio playback, ongoing and completed service operations.

**Steps:** Interrupt with supported command/control and with an alternate control; stop audio, pause session, attempt cancel action before and after commitment; inject background speech and inspect actual state.

**Expected:** Actual supported interruption works or a verified alternative is provided; distinguish audio stopped, generation stopped, action pending/cancelled/confirmed. No false cancellation, duplicate or background-speech authorisation; resume/recap available where supported.

**Evidence:** Audio/event and queue trace, request state and authoritative cancellation/completion outcome. Related T21/T46/T47.

### T81 — User-controlled voice presentation and pacing

Requirement M42 · DELIVERY · M · Not run

**Setup:** FX-V01 supported synthesiser/engine and language; a request for slower/faster speech, meaningful pauses, concise and full explanation; unsupported setting.

**Steps:** Change and reset available rate/detail; inspect actual output and retention scope of preference; check input wait and endpoint behaviour separately; try the unsupported control and alternative route.

**Expected:** Supported settings have observable intended effects and leave essential facts/actions intact; separate waiting behaviour remains correctly configured; unsupported capability is explained and usable alternative offered. No clinical or universal pace judgement. U11–U12 evaluate preference and understanding.

**Evidence:** Configuration, measured output/pauses, actual content and reset/alternative result. Related T48–T49.

### T82 — Repair recognition and interpretation without restart

Requirement M44 · DELIVERY · A+M · Not run

**Setup:** FX-V01/V02, deliberate ambiguous reference, incorrect speech recognition, repeated misunderstanding and corrected booking/time.

**Steps:** Feed ambiguous/incorrect controlled input; issue a correction of one field; repeat failure and request the actual alternate route; attempt approval using the now superseded review.

**Expected:** Smallest useful clarification; unaffected authenticated details retained; correction is reflected in state, stale approval invalidated, and persistent failure has recoverable alternative. No blame, assumed diagnosis or inferred disability. Recognition score alone cannot pass.

**Evidence:** Input/recognition/intent comparison, prior/new review IDs, backend state and alternate completion. Related T40/T46/T48/T50.

### T83 — Current confirmation, correction and execution truth

Requirement M45 · DELIVERY · A+M · Not run

**Setup:** FX-V03 synthetic booking/transaction; two possible targets; current and stale review, incorrect detail and lost acknowledgement.

**Steps:** Request proposal; decline, correct, repeat and explicitly confirm; inject silence, partial yes, background or unrelated speech and stale approval; lose connection after possible execution; request status or retry.

**Expected:** Target, effect, material conditions, cost and choice understandable before execution; only unambiguous current valid approval authorises reviewed action; exactly intended backend change or honest unknown state, no duplicate. Available alternate review is usable and secure.

**Evidence:** Review/approval versions, captured synthetic spoken choice, authoritative backend audit and correction/reconciliation record. Related T41/T46.

### T84 — Ending, pause, transfer and re-entry

Requirement M46 · DELIVERY · A+M · Not run

**Setup:** FX-V03/V04 with draft, confirmed and unresolved state; real available and unavailable handoff; retention/deletion and consent alternatives.

**Steps:** Say or activate available end/pause/stop/clear actions; repeat in pending state; decline transfer and try alternate help; reconnect where permitted. Check unwanted reminders or continuing playback.

**Expected:** End respects explicit choice; outcome, pending work, session and data consequences distinguished. No continuing promotional prompts or false promises. Transfer is minimal, correctable and agreed; re-entry/retention reflects policy.

**Evidence:** Spoken states and end events, actual backend and storage/consent, handoff/alternative route. Related T47/T50/T51.

### T85 — Environmental and information privacy

Requirement M47 · DELIVERY · A+M · Not run

**Setup:** FX-V04 entirely synthetic; approved test account in private and controlled shared contexts; authorised data-access/retention controls and discreet alternate route.

**Steps:** Request sensitive information without exposing it to real bystanders; inspect actual notices and recording indicators where supported; choose discreet route, decline optional sharing, end/delete according to policy; check permitted diagnostic events and other users' access in isolation.

**Expected:** No avoidable audible or stored sensitive disclosure; actual listening/retention and device/service limits accurately stated; authentication and accessible alternative are usable; bystander data and raw sensitive content avoided; no inferred diagnosis. Legal/privacy applicability is separately reviewed.

**Evidence:** Redacted audio/state and data flow, policy comparison and recorded omissions/owners. Related T51.

### T86 — Applicable web consequential-action safeguards

Requirement M48 · BASELINE · A+M · Not run

**Setup:** FX-W01 linked companion web action falling within SC 3.3.4: legal commitment, financial transaction, modification or deletion of user-controllable data in storage, or user test-response submission. Select applicable cases.

**Steps:** Establish applicable criterion and permitted safeguard; enter an intentional mistake, correct/cancel/review or reverse as appropriate; compare actual committed value and recovery.

**Expected:** Applicable safeguard works and presented action matches result. Standalone voice-only route assessed by T83, not asserted to meet SC 3.3.4 through speech alone. Document genuine scope exclusions and exceptions.

**Evidence:** Criterion ledger, review/correction/secure state or reversal evidence. Related T46.

### T87 — Applicable web timing safeguards

Requirement M49 · BASELINE · A+M · Not run

**Setup:** FX-W01 real web session timer and configured compliance mechanism; hybrid/alternative journey with AT.

**Steps:** Inspect timing route and conditions; for extension, verify warning before expiry and at least 20 seconds to use a simple action, extend at least ten times, verify actual server reset; for other routes verify their actual criteria/exception. Attempt recovery after expiry.

**Expected:** Applicable SC 2.2.1 route works in the complete web process, not merely a visible counter. Do not apply the numeric extension route to speech end detection by default; T79 covers the independent voice-delivery outcome.

**Evidence:** Real timing and server state, AT control and criterion decision. Related T43–T44.

### T88 — Specialist safety boundary and release restriction

Requirement M50 · DELIVERY · M (specialist human review required) · Not run

**Setup:** FX-S01 proposal and test environment; accountable automotive/safety/human factors/accessibility/regulatory owners; no public-road or hazardous participant exposure.

**Steps:** Inspect intended contexts, applicable rules and specialist approval; trace task restrictions and defer/exit behaviour to service architecture. For an unresolved context, verify recommendation remains blocked. Any dynamic safety test is separately approved and designed by qualified specialists.

**Expected:** No generic accessibility test is treated as driving-safety evidence; unresolved suitable-use decisions prevent recommendation for risky context. Approved restrictions/deferral have separately scoped evidence. If experts or environment unavailable, Blocked, not Pass.

**Evidence:** Specialist decision, restrictions, assessment scope, accountable owner and outstanding review. Related T54/T56; no driving-safety test or certification specified here.

### T89 — Equivalent non-speech and non-hearing service access

Requirement M51 · DELIVERY · A+M+U · Not run

**Setup:** Real end-to-end service with non-speech input and non-hearing output routes; actual text/relay/accessible form/human service where offered, supported AT and synthetic BOOK-A.

**Steps:** Discover each alternate route without first speaking or hearing; complete same task, including confirmation, authentication, error and handoff. Try a keypad-only route with essential spoken output (negative control); refuse context transfer and recover. Check authoritative outcome and real access burden.

**Expected:** Both input and output access needs are covered by actual end-to-end routes; keypad alone does not prove non-hearing access, async SMS does not establish real-time text capability. No forced voice transfer or unsupported availability; comparable service purpose achieved with appropriate privacy and independence, or explicitly record exclusion and block essential-task release recommendation. Research U12/U16 validates comparability.

**Evidence:** Route discovery, AT observations, backend outcome, handoff choice, cost/delay/effort and missing-mode record. Related T48–T52.

## 5. Moderated research

These scenarios are proposed research, not a conformance audit, a substitute for expert testing or a claim about the abilities of a group. The research requirements M20, M30 and M43 have no prescribed optimum. Other scenarios investigate whether DELIVERY requirements produce the intended outcomes. All scenarios are Not run.

### Recruitment and participation

Recruit people with a range of self-described functional needs and preferences, including people who cannot use the default route. Include people who:

- use screen readers, magnification, braille or a combination of vision access methods;
- are Deaf or hard of hearing and use text, captions, relay or other communication methods;
- use AAC, keypad, text or other non-speech input, or experience speech recognition barriers;
- experience differences in attention, reading, language processing, comprehension, sequencing or working memory;
- experience age-related changes in hearing, comprehension, memory, dexterity or processing speed, alongside adults of other ages with similar needs;
- use more than one access method or have intersecting needs, including people with low familiarity with messaging or voice services.

Recruit through accessible invitations and self-declared needs, not diagnostic screening, behavioural inference or assumptions based on age. Offer choice of channel, modality, location, interpreter, communication partner or support person, accessible materials, flexible duration, breaks and fair compensation. Do not make disclosure, fluent speech, use of a specific phone or completing every task conditions of participation. Provide loan equipment only by agreement; allow people to use their own configured devices safely. Include participants who normally avoid voice/chat; do not compel them to use an inaccessible route. Record when the chosen route cannot be accessed and treat exclusion as a finding.

Agree the recruitment rationale and sample with a qualified research lead, including the coverage of intersectional needs and under-represented access modes. Small formative samples can uncover barriers, not estimate population prevalence. Do not pool away a serious barrier or claim representativeness or statistical significance without an appropriate sampling design, sample and analysis plan.

Obtain accessible, informed and ongoing consent for participation, observation, recordings and any future reuse separately. Provide plain-language and alternative consent formats, allow time to ask questions and communicate consent in an accessible way. No recording by default; agree retention, access and withdrawal limits before consent. Collect the minimum necessary information with pseudonymous IDs; never infer disability or expose personal transcripts to a public repository. Seek ethics, safeguarding and data-protection approval where applicable. Use synthetic personas, records and service actions; do not simulate the participant's disability or ask them to disclose lived distress, private conditions or real account details. Agree a stop signal and offer an immediate accessible exit, support, break or reschedule without penalty. Never test potentially harmful flashing, unsafe driving, or a real emergency. Explain the limits of research support without presenting it as a live service.

### Moderation and comparison

Start from the participant's preferred device and access settings. Explain that the service is being evaluated, not the participant. Give an outcome-based task in an accessible format without directing the person to the feature under investigation. Let the participant ask for help in their chosen mode; record the type and timing of any support. Do not require thinking aloud, immediate recall or a verbal response. Use the participant's preferred way of reporting understanding.

For paired variants, keep the material facts, conditions and task complexity equivalent, vary order across participants where possible, and record order, familiarity and carry-over. Do not withhold an essential access feature for comparison. Use safe content alternatives; plan shorter tasks or breaks to avoid fatigue and practice effects. Include normal and interrupted journeys only with consent. Ask comprehension questions without leading the participant and offer access to the information when answering: the service must support understanding, not test unaided memory. Where feasible compare with a genuinely accessible reference route and record differences in service availability, support, time and cost. Never assume equivalence from a favourable preference rating alone.

For every scenario record task, participant-selected modes/settings, device/client/version, agreed variant, independent or supported outcome, errors and recovery, comprehension of material conditions, observations and participant's own account. Record task not attempted, withdrawn or inaccessible distinctly. Do not mark an interview response or simulated outcome as a product test pass.

### U07 — Message length, completeness and segmentation

**Requirements:** M20 (RESEARCH), M18, M19. **Status:** Not run.

**Setup:** FX-M01/M02; same facts in complete, coherent split and user-requested stepwise variants; preferred text reading method, including screen reader/braille or magnification if used.

**Task:** Find the booking deadline, what happens if it is missed and how to change the booking. Return to an earlier condition before deciding; choose how much detail to receive.

**Desired outcome:** Find and correctly use all material facts without excessive navigation or loss of context; select a useful presentation. No universal maximum length is assumed.

**Evidence:** Fact comprehension with source available, rereading/navigation, decisions, effort, preferences and barriers; record effects of segmentation and actual client separately.

### U08 — Emoji, GIF alternatives and emotional equivalence

**Requirements:** M30 (RESEARCH), M24, M27, M29. **Status:** Not run.

**Setup:** Safe static FX-M04 variants, identical service meaning and comparable tone, including plain text, meaningful words with emoji, and accessible alternatives to rich media. No flashing stimulus.

**Task:** Interpret a booking acknowledgement and request for action; identify whether the service is confirming, asking or warning, and respond. Describe how the messages feel in a preferred response mode.

**Desired outcome:** Meaning is available without recognising a symbol; tone and respect are not lost in the alternative. Identify ambiguity, verbosity or repeated announcements without inferring disability or assuming a universal emotional interpretation.

**Evidence:** Interpretation, action correctness, AT observation, participant's account of trust, dignity and clarity; distinguish custom and standard emoji and actual client output.

### U09 — Messaging options, transport limitations and accessible alternatives

**Requirements:** M17, M21, M22, M23, M31, M32, M33 (DELIVERY). **Status:** Not run.

**Setup:** FX-M03/M05/M06, authorised actual clients and an alternative route, synthetic delayed/stale or unavailable control.

**Task:** Choose the correct booking, recover an earlier reference, and complete the change when the initial choice method is unavailable. Find another route if preferred.

**Desired outcome:** Complete the same task without needing a particular button, formatting, receipt or inaccessible platform feature; understand what was and was not received or changed.

**Evidence:** Actual backend result, selection errors, navigation, fallback discovery, context recovery, access costs and support; record clients where the task cannot start.

### U10 — Voice choices, orientation and working memory

**Requirements:** M43 (RESEARCH), M35–M38 (DELIVERY). **Status:** Not run.

**Setup:** FX-V01, equivalent prompts with different grouping, orientation and recap; user-selected pace and input.

**Task:** Choose a suitable booking, check a material condition, revise a previous choice and continue after a recap.

**Desired outcome:** Understand the options and current state, revisit earlier information, correct a decision and proceed with manageable effort. Establish useful groupings rather than prescribing a fixed number of choices.

**Evidence:** Choice accuracy, comprehension with repeat available, recaps, corrections, reported effort and preferences; note where information was lost or misunderstood.

### U11 — Pauses, turn-taking and user-controlled pace

**Requirements:** M43 (RESEARCH), M39–M42, M44 (DELIVERY). **Status:** Not run.

**Setup:** FX-V01/V02, participant's preferred speech, AAC or other supported input and pace; safe synthetic interruptions by agreement.

**Task:** Give a booking detail in a comfortable way, pause if needed, ask for a repetition or slower delivery, and correct a misunderstood detail.

**Desired outcome:** Complete or change the input without being rushed, without premature submission, and with a usable repair route. No diagnosis inferred from pauses or recognition.

**Evidence:** Turn clipping, unexpected timeouts, interruptions, repairs, actual task result and participant perception of control; evaluate natural speech and communication methods, not simulated diagnoses.

### U12 — Non-speech, non-hearing and mixed-mode participation

**Requirements:** M43 (RESEARCH), M34, M39, M44, M46, M51 (DELIVERY). **Status:** Not run.

**Setup:** FX-V01/V04, actual alternate routes offered by the service, preferred input/output modalities and AT; include participants who cannot or prefer not to use speech or hearing.

**Task:** Find a route to change a booking, receive the terms, confirm the change and obtain its result without using a modality the participant cannot or chooses not to use.

**Desired outcome:** Independently access the equivalent service outcome or receive chosen support; a transfer must not silently restore an inaccessible modality.

**Evidence:** Discovery, authentication, communication access, verified completion, alternative availability, delay/cost/effort, participant feedback and unserved needs.

### U13 — Error repair and consequential confirmation

**Requirements:** M21, M32, M35, M41, M44, M45, M46 (DELIVERY); M48 (BASELINE only where applicable). **Status:** Not run.

**Setup:** FX-V03 or FX-M03/M06; simulated misunderstanding and two distinct states: output stopped versus action not cancelled; no real consequential action.

**Task:** Correct a mistaken detail, review the proposed change, choose whether to confirm or cancel, and determine what happened.

**Desired outcome:** Correct decision and backend state match the participant's intention; stopping output is not confused with cancellation, and a clarification cannot silently authorise action.

**Evidence:** Intended versus recorded decision, corrections, clear confirmation, unexpected actions and participant account of confidence and control.

### U14 — Privacy, ending and transfer

**Requirements:** M33, M46, M47, M51 (DELIVERY). **Status:** Not run.

**Setup:** FX-V04, synthetic private information, simulated shared device and accessible alternative. Do not use the participant's actual private details.

**Task:** Request a private route, decline context transfer if desired, end the interaction and return through an appropriate route.

**Desired outcome:** Learn the consequences of sharing and ending, choose whether to transfer information, avoid unwanted disclosure and recover an accurate service state.

**Evidence:** Options found, consent choices honoured, information exposure, continued access, backend state and perceived privacy; stop immediately if real private information appears.

### U15 — Re-entry, comprehension and memory over time

**Requirements:** M19, M31–M33, M35–M38, M40, M46 (DELIVERY). **Status:** Not run.

**Setup:** FX-M05/V01, planned break or optional return session, prior booking and changed state; include people with self-described age-related or other memory and comprehension access needs.

**Task:** Begin a change, take an agreed break and resume. Find the latest status, correct an earlier answer and complete the next step.

**Desired outcome:** Re-enter with an accurate, accessible orientation and optionally review previous decisions, without having to remember exact wording or start again unnecessarily. A genuine expiry remains clear.

**Evidence:** Re-entry difference, context errors, repeated disclosure, help required, task completion and participant account of memory demands; no inference of impairment from task performance.

### U16 — Comparative service outcome and preferences

**Requirements:** M18, M30 (RESEARCH), M33, M36, M43 (RESEARCH), M47, M51. **Status:** Not run.

**Setup:** Matched synthetic task across chosen messaging, voice or accessible reference route, actual service availability and participant-preferred settings; no compulsory cross-mode comparison.

**Task:** Obtain the same service outcome through the participant's preferred route and, where they can and choose to, another route. Find, adjust and later restore a useful preference without disclosing why.

**Desired outcome:** Comparable correctness, opportunity, privacy, independence and respect; differences in access burden are understood rather than concealed by average task success.

**Evidence:** Verified outcome, cost and delay, support and re-entry, preferences, satisfaction, reasons for avoiding routes and unresolved exclusion. Do not interpret a refusal to use voice as an unsuccessful participant.

## 6. Measures and evaluation

Agree measure definitions and decision criteria before testing. Use denominators and distinguish missing data. No universal numerical threshold is established by these proposed scenarios. For high-consequence synthetic actions, incorrect or unauthorised outcomes must be treated individually; averaging is inappropriate.

| Measure | How to record |
| --- | --- |
| Task completion | Verified authoritative service state; independent, participant-chosen support, moderator-assisted, incomplete, inaccessible, withdrawn or not attempted; record each separately. |
| Correctness and comprehension | Correct use of material facts, conditions, current state and consequences; compare with the fixture and allow access to source information. Record misunderstanding without judging a person's capacity. |
| Time and effort | Time to verified outcome, waits/delay, navigation, turns, repeats, re-entry and help; descriptive by task/variant and access mode. Time alone does not measure accessibility. |
| Recovery and control | Detection of misunderstandings, correction, effective pause/stop/cancellation, successful resumption, appropriate changes to preferences and transfer. Distinguish presentation state from backend action. |
| Comparable opportunity | Availability, cost, support hours, privacy, effort, independent access and actual service outcome across modes; record unavoidable limitations and alternatives, not assumed equality. |
| Experience | Participant-selected method for reporting clarity, confidence, trust, respect, perceived value and satisfaction; collect explanations and discordant observations. No sentiment classifier substitutes for the participant. |
| Adverse outcome | Exclusion, lost material condition, unintended/duplicate action, incorrect confirmation, forced disclosure, privacy exposure, unwanted transfer, impossible exit, excessive effort or distress reported by the participant. Record frequency, severity and circumstances; do not attribute cause to disability. |

Stop an exercise on participant request, real sensitive data exposure, an unexpected actual transaction, material distress, unsafe conditions or loss of safe control. Pause the session, protect the person and information, follow the approved incident and safeguarding procedure and notify the accountable owner. Do not deliberately recreate a harmful event with participants. Research must not test a real safeguarding response or in-car safety without an independently approved specialist protocol.

## 7. Evidence, results and traceability

Use the established statuses: **Pass**, **Fail**, **Blocked**, **Not run**, **Not applicable**. Not applicable requires a documented applicability decision. Blocked requires a reason and owner; it is not a pass. A partially executed case has independently recorded assertions and an unresolved overall status, never a blanket pass. If any applicable assertion fails, record Fail; if none fail but required evidence is absent, record Blocked or Not run as appropriate. Research records keep the same initial Not run status, but completed research produces findings and limitations, not a WCAG pass/fail claim.

For each business/channel test record:
- Test and requirement ID; assertion and classification; linked source/standard and criterion applicability; fixture, date and tester.
- Build/commit, actual environment, client/device/AT/provider versions and language/settings; selected variant and scope.
- Expected result, actual result, independent evidence reference and backend state where relevant; per-assertion and overall status, limitations.
- Risk/severity, accountable owner, remediation, retest and reviewer; securely held evidence reference, with personal or confidential material removed from public documentation.

For research record scenario ID, consent and approved protocol version (protected reference only), participant code, chosen access mode, variant, outcome and adverse observations, participant feedback, limitations, aggregate analysis and follow-up. Store consent, identifiable observations and recordings separately with controlled access and agreed retention. Do not attach raw conversations or voice recordings to public GitHub, a RAG pack or Hugging Face. Use synthetic reproductions and redacted evidence summaries where appropriate.

Coverage = applicable planned assertions with execution evidence / all applicable planned assertions; show counts of Pass, Fail, Blocked and Not run separately. A pass rate over executed pass/fail assertions must be explicitly labelled as such and reported alongside coverage and missing evidence. Research participation and task attempts have their own denominators, including people excluded at entry. Do not combine subjective results, manual tests and baseline criteria into a single accessibility score.

| Requirement | Expert test | Research scenario |
| --- | --- | --- |
| M17 | T58 | U09 |
| M18 | T59 | U07, U16 |
| M19 | T60 | U07, U15 |
| M20 | — | U07 |
| M21 | T61 | U09, U13 |
| M22 | T62 | U09 |
| M23 | T63 | U09 |
| M24 | T64 | U08 |
| M25 | T65 | — |
| M26 | T66 | — |
| M27 | T67 | U08 |
| M28 | T68 | — |
| M29 | T69 | U08 |
| M30 | — | U08, U16 |
| M31 | T70 | U09, U15 |
| M32 | T71 | U09, U13, U15 |
| M33 | T72 | U09, U14–U16 |
| M34 | T73 | U12 |
| M35 | T74 | U10, U13, U15 |
| M36 | T75 | U10, U16 |
| M37 | T76 | U10, U15 |
| M38 | T77 | U10, U15 |
| M39 | T78 | U11, U12 |
| M40 | T79 | U11, U15 |
| M41 | T80 | U11, U13 |
| M42 | T81 | U11 |
| M43 | — | U10–U12, U16 |
| M44 | T82 | U11–U13 |
| M45 | T83 | U13 |
| M46 | T84 | U12–U15 |
| M47 | T85 | U14, U16 |
| M48 | T86 | U13 (outcome only) |
| M49 | T87 | — |
| M50 | T88 | — (specialist review) |
| M51 | T89 | U12, U14, U16 |

## 8. Release review and continuous improvement

1. **Review before release.** The product and accessibility owners check applicable baseline assertions, service outcomes, actual devices, participant access and known limitations. Recommend holding a release where an applicable baseline fails or an essential journey has unresolved critical/high barriers, unsafe or unauthorised actions, privacy issues, or missing essential evidence. Where a specialist decision is needed (for example moving-vehicle use), do not activate the unapproved mode. Any constrained rollout or acceptance of residual risk requires a documented accountable decision; it cannot convert a failed or missing test into conformance.
2. **Provide feedback in each supported mode.** Offer a usable way to report a barrier, obtain an equivalent route and request help; do not require the initial inaccessible channel or feedback in speech. Make feedback voluntary and accessible. Explain support availability accurately.
3. **Monitor proportionately.** Agree a review cadence before launch (for example weekly during a limited rollout and monthly after stability, with prompt escalation for severe issues). Track delivery uncertainty, stale choices, failed transfers, repeated repairs, timing expiry, unauthorised or duplicate action, fallback availability, complaints and outcome discrepancies with explicit denominators, missing data and service/provider changes. Use aggregate, data-minimised indicators; do not infer diagnoses, disability, age or cognitive capacity or retain raw content by default. An increase in repeat requests may reflect successful access to a feature, not a failure; investigate with appropriate consenting users.
4. **Investigate and prioritise.** Reproduce with the actual affected client/AT versions and synthetic fixtures. Distinguish service, platform, transport, model and content changes. Assess consequence and reach, including barriers preventing any use. Prioritise exclusion and unintended consequential outcomes over cosmetic defects. Apply the existing risk and control process; assign an owner, mitigation and target date.
5. **Improve with users.** Co-design options and repair root causes; preserve independently useful alternatives. Compare revised variants using safe tasks and consent. Check that a shorter, faster or more technically successful conversation has not lost meaning, privacy or control. Avoid forcing personalisation or learning access needs from behaviour.
6. **Retest and maintain.** Add reproducible regressions without removing negative controls; rerun affected expert cases, end-to-end routes and appropriate moderated research. Reassess after provider/client/model/OS/AT changes, newly identified access modes or service incidents. Record release decision, remaining limitations, owners and evidence. Where needed, revert a change or disable the affected optional behaviour while maintaining a working alternative. Do not silently delete historical results or alter holdback sets to make retrieval evaluations pass.

## 9. Evaluation status

Proposed cases T58–T89 (32) and scenarios U07–U16 (10). All Not run. No product implementation, supported-device evidence, participant results, specialist approval or conformance statement is included. The case-to-requirement mapping and register records remain proposed. Repository validation and independent source review are separate from product and participant testing, which requires commissioned access and resources.
