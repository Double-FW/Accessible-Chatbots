# Accessible voice conversational experiences

Double FW Ltd · Version 0.1 · 1 January 2027 · Proposed guidance for maintainer review · W2

**Source revision:** [a23ddfe3d8dbdb417972c024e2bc310737690cda](https://github.com/Double-FW/Accessible-Chatbots/commit/a23ddfe3d8dbdb417972c024e2bc310737690cda). Proposed guidance; not adopted policy, a tested product, or a conformance statement. All associated checks are Not run. M34–M51 are proposed continuations following M17–M33 in [Accessible Messaging Channels](Accessible_Messaging_Channels.md) (W1); they preserve M01–M16. For the proposed tests and research, use the [channel testing and optimisation guide](Accessible_Conversational_Channels_Testing_and_Optimisation.md).

## 1. Scope and intended outcomes

Apply to telephone IVR (interactive voice response) and automated agents, smart speakers, screenless devices, and audio-first assistants, including voice interactions within a multimodal service. In-car and safety-critical uses require separate assurance (M50). Speech output is not equivalent to speech input: a person may hear but not speak, speak but not hear, or need another input/output combination. A person may use voice in one context and another mode in a different context. Do not assume voice is the preferred or only usable mode.

Use the [delivery methodologies](Accessible_Chatbot_Delivery_Methodologies.md), [interface reference](Inclusive_Chatbot_Interface_Reference.md), [compact RAG](chatbot_RAG.md) and [testing brief](Accessible_Chatbot_Testing_Brief.md) for shared rules, especially M01, M02, M09–M16 and C01, C02, C11–C13, C16–C23. The [LGIR+S discussion draft](LGIR_S_Design_Thinking_for_Accessible_Chat.md) explores turn boundaries, silence and repair but is not a source of adopted requirements or observed product outcomes. Use the whole-service user outcome as the unit of design: orientation, understanding, choice, confirmed action, repair and comparable service access.

**Classification:** BASELINE means a specifically applicable WCAG 2.2 A/AA criterion. Standalone voice services are not web pages; neither WCAG2ICT nor W3C NAUR defines independent voice-only WCAG conformance. Additional ICT, contractual or legal provisions must receive a separate applicability decision by the accountable owner. DELIVERY means an additional proposed behaviour or process (which may also be separately required). RESEARCH means a candidate outcome needing evaluation with affected people. MUST denotes proposed delivery expectations within the adopted scope; SHOULD permits a justified, evidenced alternative. Do not infer disability, age, diagnosis, capacity or vulnerability from voice, pauses, accent, recognition errors or behaviour. Offer support as an explicit choice; no disclosure required.

Examples are fictional and illustrative. No prescribed universal word count, number of choices, speech rate, number of retries or silence timeout is supported by the evidence reviewed.

## 2. Establish scope and state

### M34 — Define the voice service and ownership contract

- **User outcome:** The person can discover the service, understand its identity and use the intended complete journey with a suitable access mode.
- **Trigger:** Commissioning or changing a voice service, channel, model, recogniser, synthesiser, language, device or handoff provider.
- **Expected behaviour:** Record purpose, automated identity, scope and limits, actual capabilities, supported languages and channels, input/output combinations, ownership of recognition and playback, service state, retention and alternative routes. Distinguish vendor functionality from implemented and tested behaviour. Identify availability of keypad input, explicit end-of-turn, text, relay and human assistance where applicable; do not promise any unsupported route. Apply current applicable ICT/sector requirements separately and record owners. Assess whether a voice-only route can achieve the intended outcome; do not make speech or hearing mandatory for access to the underlying essential service.
- **Classification:** DELIVERY. Channels: telephone/IVR, smart speaker, conversational voice agent, hybrid; in-car subject to M50. Sources: M01/M03/M12, C01/C03/C16/C17/C18, V01–V04/V10–V11.
- **Example:** “This is the automated booking service. You can change your booking here or use text support [actual available route].” Support details are based on the real service, not an assumed human queue.

### M35 — Communicate state and turn ownership

- **User outcome:** The person knows whose turn it is, what is happening and which actions remain possible.
- **Trigger:** Starting, listening, waiting, processing, speaking, clarification, pausing, cancellation, re-entry or service action.
- **Expected behaviour:** Define and expose the relevant conversational state through concise, understandable cues appropriate to the mode. Do not rely solely on a tone, light or unseen display where an essential state needs an equivalent explanation. Distinguish recognition, service interpretation, speech playback and actual delegated execution. Do not claim continuous listening or privacy when it cannot be verified. Avoid repeating full prompts or announcing every internal transition; communicate only material changes and next steps. Coordinate voice output, screen reader speech and other audio when a hybrid interface is used.
- **Classification:** DELIVERY. Channels: all voice and hybrid. Sources: M02/M07/M12, C02/C07/C08/C16, V03–V05, LGIR+S discussion draft.
- **Example:** “I received your request. I’m checking the booking; it has not changed yet.” When ready: “You can answer now.”

### Conceptual service state model

This is an outcome model; not a specification of platform event names or a mandatory linear sequence. Some systems listen and speak concurrently; the service must document overlap and interruption behaviour. Pausing speech must not be mistaken for pausing a confirmed service action.

| Layer | Example states and distinctions |
| --- | --- |
| Interaction | Ready, listening, waiting, repairing, paused, ended. |
| Recognition | Capturing, provisional recognition, final recognition, no input, ambiguous/misrecognised. Recognition is not consent. |
| Output | Queued, speaking, paused, interrupted, completed. Playback completion does not establish comprehension. |
| Service execution | No action, proposed, awaiting approval, submitted, confirmed, unsuccessful, unresolved, cancelled where confirmed. |
| Session | Active, suspended, expiring, expired, resumed, closed; retention/deletion separately specified. |

Declare allowed transitions, what happens to partial utterances, how state is regained, what cancellation affects, and which authoritative source confirms execution. Use current service evidence, not generated wording, to describe actual outcomes.

## 3. Spoken content, orientation and cognitive support

### M36 — Present manageable, contextual information

- **User outcome:** The person can identify relevant choices and understand important information without excessive working-memory demands.
- **Trigger:** A question, menu, long answer, decision or consequential condition.
- **Expected behaviour:** Start with purpose and immediate next step. Use understandable words, coherent short spoken units, and meaningful pauses. When offering choices, say what an option does and then the digit or command, where appropriate to the channel; do not depend on remembering codes from earlier turns. Avoid long irrelevant prompts, promotional interruptions and deep menus. Offer repeat, stepwise or fuller explanations without withholding conditions. Do not fix a number of choices solely on an assumed impairment; make explicit choice and natural language available where feasible.
- **Classification:** DELIVERY. Channels: all, especially IVR. Sources: M09/C11, V03 §4.7.4, V04.
- **Example:** “To change a booking, press 1. To keep your booking, press 2. For help, press 0.” Only advertise actual choices; repeat them when requested.

### M37 — Give orientation, progress and a way back

- **User outcome:** The person understands where they are, why information is needed, what has already been completed and how to recover their place.
- **Trigger:** Entering a multistep task, changing phase, returning from an interruption or being unsure.
- **Expected behaviour:** Provide concise context, current step, next choice and meaningful progress when known. Offer back, change, repeat or appropriate recovery. Preserve verified earlier information and explicit preferences where authorised. Do not imply a fixed total where steps are dynamic. State material expiry and which information may be lost. Avoid relying on memory of previous turns.
- **Classification:** DELIVERY. Channels: all. Sources: M02/M06/M09/M10, C02/C06/C11/C13, V03/V04; LGIR+S draft.
- **Example:** “We have chosen your booking. Next, choose a new date. Nothing has been changed yet. You can go back to choose another booking.”

### M38 — Repeat, recap and resume

- **User outcome:** The person retrieves essential information or continues after an interruption without restarting unnecessarily.
- **Trigger:** Request for repetition, clarification, previous information, resumed task or interrupted playback.
- **Expected behaviour:** Provide a recognisable repeat/recap route suitable for the channel and make it discoverable. Distinguish repeat (same meaning), simpler explanation, summary or replay where available. Retain essential qualifications, confirmed decisions, unresolved items and next step; distinguish historical from current status. On re-entry check expiry and state; protect privacy, authentication and authorised retention. Don't force replay of the whole conversation or repeatedly recite sensitive information.
- **Classification:** DELIVERY. Channels: all. Sources: M06/M09/M10/M13, C06/C11/C12/C13/C19, V03/V04.
- **Example:** “So far: the Tuesday appointment is selected. You asked for Friday, but the time has not been chosen. Shall I repeat the available times?”

## 4. Turn-taking, silence and pacing

### M39 — Respect turn boundaries and support alternatives

- **User outcome:** A person can finish a contribution using their preferred available input method without the agent prematurely acting.
- **Trigger:** User pauses, repeats, stammers, changes wording, uses AAC or alternates between available modes.
- **Expected behaviour:** Design endpoint detection and turn boundaries to accommodate pauses and varied speech. Offer an explicit end-of-turn control or suitable alternate route where supported; explain how it works. Distinguish no input, partial recognition and unrecognised input. Do not treat tentative transcription as a command to commit an action. Support relevant keypad/text or assisted input as alternatives where available; do not require exact phrasing or fluent speech to correct an error. Define interaction with competing audio and accidental triggers.
- **Classification:** DELIVERY. Channels: all voice/hybrid; keypad where supported. Sources: M05/M12, C05/C16, V03–V05/V07–V08; LGIR+S draft.
- **Example:** A mid-sentence pause does not submit “move my booking to…”; the service waits or asks whether they have finished, rather than choosing a date.

### M40 — Handle silence and time pressure without forcing a response

- **User outcome:** A person has a fair chance to think, formulate, speak and recover even if they need extra time.
- **Trigger:** No detected speech, a long pause, slow response, timeout warning or session expiry.
- **Expected behaviour:** Separate waiting for input, a pause within input, system delay, lost connection and security/session expiry. Offer an appropriate way to request more time or repeat; use measured settings for the actual environment, not a universal seconds value. Avoid repeated impatient prompts. Do not treat silence as consent, refusal or diagnosis; if an action requires consent it remains unapproved. Explain necessary timeout or privacy constraints and preserve authorised progress where feasible; after expiry give a usable route to resume or start again. Avoid indefinite undisclosed recording. Where WCAG timing is applicable, assess M49 independently.
- **Classification:** DELIVERY. Channels: all. Sources: M10/C12/C13/C16, V03–V05/V07.
- **Example:** “Take your time. Say ‘repeat’ if you want to hear the choices again.” On expiry: “No change has been made. You can reconnect to continue.”

### M41 — Interrupt, pause and stop with precise effects

- **User outcome:** A person controls spoken output and can stop or redirect work without creating uncertainty about what occurred.
- **Trigger:** Explicit interruption, stop, pause, unwanted speech, correction or a competing audio event.
- **Expected behaviour:** Provide a discoverable mechanism to interrupt/stop playback, with an available alternative if speech interruption cannot work (e.g. supported keypad or direct control). Distinguish stopping audio, ending generation, suspending the session and cancelling a delegated action. Communicate which was achieved and whether anything remains pending or irreversible. Do not assume a platform's barge-in feature ensures control across all playback or phone integrations; verify actual operation and avoid interpreting background speech as an authorisation. Preserve the option to resume or recap.
- **Classification:** DELIVERY. Channels: all; mechanisms vary by deployment. Sources: M02/M07/M10/M12, C02/C08/C13/C16, V04/V05; LGIR+S draft.
- **Example:** “I’ve stopped speaking. Your booking request is still being checked. Say ‘check status’ or ‘cancel request’.” Only say a cancellation occurred when confirmed.

### M42 — Support user-controlled presentation and pacing

- **User outcome:** A person can understand spoken information at a comfortable pace and in manageable units.
- **Trigger:** Initial setup, explicit request for slower/faster speech, pauses, shorter answers or another mode.
- **Expected behaviour:** Where technically possible provide understandable speech, appropriate pronunciation and explicit presentation controls independent of input wait and endpoint settings. Apply confirmed preferences within their chosen duration; allow reset and fuller information. Offer meaningful alternatives when the current engine cannot support a requested pacing or pronunciation adjustment. Do not assume slowing speech helps everyone. SSML or engine settings are implementation mechanisms, not outcome evidence.
- **Classification:** DELIVERY. Channels: all voice/hybrid. Sources: M09/M12, C11/C16, V03–V06.
- **Example:** “I can speak slower, repeat the last part, or send the information through [actual text route].” A slower response still includes the deadline and cancellation fee.

### M43 — Evaluate speech interaction preferences and cognitive load

- **User outcome:** The person can comprehend, respond, keep their place and exercise control with manageable effort and no unnecessary time pressure.
- **Trigger:** Selecting defaults for choice count, speech rate, pauses, endpoint timing, reminders or repair strategy.
- **Expected behaviour:** Evaluate variants with people who have relevant cognitive, memory, vision, hearing and speech needs, including older people with self-described comprehension or processing needs. Compare the same task and information across formats, record comprehension, premature interruptions, corrections, abandonment, effort and preferences. Distinguish preference from actual outcome; no universal numeric threshold without evidence. Do not infer age or impairment from interaction data.
- **Classification:** RESEARCH. Channels: all, subject to safety restrictions. Sources: M16/C22, V03/V04/V07/V08. Older-adult studies require additional full-text review; no quantitative threshold is asserted.
- **Example:** Compare explicit turn completion against automatic detection for a booking task with pauses; examine whether a person can complete the decision and whether they prefer the control.

## 5. Recognition, repair and consequential actions

### M44 — Repair misrecognition and misunderstanding

- **User outcome:** A person can correct what the system heard or meant without repeatedly restating the whole request.
- **Trigger:** Low or absent recognition, ambiguity, conflicting details, explicit correction, repeated misunderstanding or a changed interpretation.
- **Expected behaviour:** Distinguish speech recognition from intention and verified service facts. Ask the smallest useful clarification; preserve unaffected confirmed details. Re-state key uncertain information without assigning blame and offer alternatives such as keypad, spell-out or accessible structured/text/human route where supported. Never rely on a confidence score as proof of correctness or identify a medical condition from recognition patterns. Escalate or change route after persistent failure rather than trapping the person in repeated recognition attempts. Check that corrections actually change the interpreted state and invalidate stale approvals. Do not read sensitive input aloud without considering M47.
- **Classification:** DELIVERY. Channels: all speech recognition/hybrid, and IVR error repair. Sources: M09/M10/M12, C11/C12/C13/C16/C17, V03–V05/V07–V08; LGIR+S draft.
- **Example:** “I understood Friday, but there are two possible bookings. Is it your morning or afternoon visit?” Don't require the person to repeat their address, date and entire request.

### M45 — Verify and confirm consequential actions through the voice route

- **User outcome:** A person understands and can correct or decline an important action before it is executed, with a truthful outcome afterwards.
- **Trigger:** The service proposes a consequential action, including payment, booking change, data modification or transfer of personal information.
- **Expected behaviour:** Present a clear spoken review of target, effect, cost/recipient/conditions where relevant and the actual choice. Provide time and a repeat/correct/decline route; accept only an unambiguous current approval tied to the reviewed action and version. Unrelated speech, silence, ambiguous recognition or another person's background speech must not authorise it. Superseded approvals are invalid. Confirm actual backend result; when uncertain explain how to check and avoid duplicate retries. Where spoken review is unsuitable or unsafe, give an actual accessible alternative with appropriate authentication and privacy. Enforce authority and idempotency in the service independently of generated text. Assess the separately applicable baseline M48.
- **Classification:** DELIVERY. Channels: all voice/hybrid with consequential actions. Sources: M10/M12/M13, C12/C13/C17/C19, V01–V04; LGIR+S draft.
- **Example:** “You are moving booking ABC from Tuesday at 10 am to Friday at 2 pm. There is no fee. Confirm, change the time, or keep the current booking.” A disconnected call after approval does not itself establish the booking changed.

### M46 — End, pause or transfer without ambiguous consequences

- **User outcome:** The person can finish, leave, return or reach another service with clarity over what was completed and retained.
- **Trigger:** User asks to stop, finish, hang up, exit, reset, delete history, pause or request a person/alternative.
- **Expected behaviour:** Explain relevant confirmed outcomes and unresolved actions; distinguish ending audio, ending session, stopping delegated work and clearing data. Do not force extra questions, reminders or promotional messages after a clear end request. Provide a usable re-entry route where available, with retention/delete consequences explained. Transfer only with appropriate agreement, minimum necessary data and opportunity to correct the summary. Describe actual support availability and fallback. Do not force someone to repeat avoidably retained context or claim someone will call back if not arranged.
- **Classification:** DELIVERY. Channels: all. Sources: M02/M10/M12/M13, C02/C13/C17/C19, V03/V04; LGIR+S draft.
- **Example:** “The call is ending. I have not changed your booking. You can reconnect or use text support.” Where a service action is pending, give the appropriate status-check route rather than falsely confirming cancellation.

## 6. Privacy, equivalence and safety

### M47 — Protect conversational privacy in both surroundings and systems

- **User outcome:** A person can access the service without avoidable disclosure to bystanders, other device users or unauthorised personnel.
- **Trigger:** Sensitive content, public/shared setting, audible playback, recording, authentication, stored history or transfer.
- **Expected behaviour:** Explain material listening/recording/retention behaviour and who can access voice data; distinguish device-controlled from service-controlled processing. Do not assume a person is alone, and avoid reading sensitive details aloud unnecessarily. Offer a discreet or non-speech route and suitable authentication where available. Use explicit preferences or consent where required, never inferred disability, age or diagnostic labels. Explain what stopping/deleting does and does not remove; do not promise control of provider-side retention without verification. Minimise logs and protect bystander data; seek accountable data-protection/security review.
- **Classification:** DELIVERY. Channels: all; particularly smart speakers/shared devices and public contexts. Sources: M12/M13, C17/C19, V04/V09/V10.
- **Example:** “This includes private account information. Would you prefer to continue through our secure text route?” Do not disclose the details before the choice.

### M48 — Assess applicable web consequential-action safeguards separately

- **User outcome:** User can avoid or correct an error in an applicable web process with legal, financial or user-data consequences.
- **Trigger:** A controlled web page associated with the voice or alternative journey creates legal commitments or financial transactions, modifies or deletes user-controllable data in data storage systems, or submits user test responses (SC 3.3.4).
- **Expected behaviour:** Provide at least one permitted safeguard: make the submission reversible; check input for errors and allow correction; or provide a mechanism to review, confirm and correct information before finalising the submission. Apply the actual criterion and scope. Do not assume a spoken confirmation alone meets web conformance; assess independently and apply M45 for voice-only delivery.
- **Classification:** BASELINE — WCAG 2.2 SC 3.3.4 (AA), applicable web process. Channels: web component of hybrid/service routes, not standalone speech. Sources: C13/T46, V01/V02.
- **Example:** A linked accessible booking form allows review and correction before submitting the change.

### M49 — Meet applicable web timing requirements

- **User outcome:** A person can complete an applicable time-limited web interaction without unnecessary exclusion.
- **Trigger:** A service-controlled web or hybrid component imposes a time limit covered by SC 2.2.1.
- **Expected behaviour:** Select and verify a permitted timing route or genuine exception; for the extension route, warn before expiry, give at least 20 seconds to extend by a simple action and allow at least ten extensions, resetting the actual timer. Document the applicable conditions and exceptions. Do not transplant this extension rule into every voice endpoint detector or telephony timeout without establishing applicability; M40 addresses voice-only delivery.
- **Classification:** BASELINE — WCAG 2.2 SC 2.2.1 (A), applicable web content. Channels: web and hybrid/alternative route. Sources: M10/C13/T43, V01/V02.
- **Example:** An applicable linked web review session offers an accessible extension action that resets the relevant server timer.

### M50 — Set specialist safety boundaries for in-car and other safety-critical contexts

- **User outcome:** Access to assistance does not introduce a materially unsafe interaction or unjustified claim of safety.
- **Trigger:** Proposing use while driving or in another safety-critical context.
- **Expected behaviour:** Require qualified automotive/safety, human factors, accessibility and regulatory owners to determine permissible tasks, distraction and workload assessment, movement/context restrictions, choice of driver/passenger interaction, interruption, safe deferral, privacy, and appropriate specialist test procedures. Determine applicable local rules and standards; do not presume voice-only, hands-free or short responses are safe. If suitability for a context is unresolved, do not recommend the risky interaction for use in that context; provide an appropriate deferral or alternative for when safe. Do not test a hazardous interaction with participants on public roads as ordinary accessibility research.
- **Classification:** DELIVERY — specialist review boundary, not an automotive safety specification or certification. Channels: in-car and analogous safety-critical voice environments. Sources: M01/M14/M15, C01/C20, V12. Other applicable automotive standards and legal analysis remain outstanding.
- **Example:** Defer a complex account review until the person can use the service safely; the exact allowed interaction and mechanism must be approved by specialist owners.

### M51 — Provide and assess equivalent non-speech/non-hearing routes

- **User outcome:** A person who cannot speak, cannot hear, or cannot use the deployed voice interaction in context can access the same underlying service outcome.
- **Trigger:** Designing a voice service, requesting another mode, inability to recognise a contribution, or an inaccessible route/handoff.
- **Expected behaviour:** Provide discoverable, actual and suitable alternatives, independent of the unusable interaction: e.g. accessible text, real-time text or relay where appropriate and supported, accessible web, or an appropriately staffed service. Keypad input may help a person who cannot speak but does not itself enable someone who cannot hear to understand spoken output. Consider both input and output and the complete journey, including authentication, corrections, approvals, support and privacy. Do not require calling a number through speech to discover the alternative; expose it through other available entry routes. Minimise repeated work with consented context transfer. Compare cost, delay, quality and independence; test actual user outcomes, not simply channel availability. Block an essential-task release recommendation for unresolved exclusion under C20/M15. Specific legal/ICT obligations (including real-time communication requirements) must be reviewed separately; do not equate asynchronous SMS with real-time text.
- **Classification:** DELIVERY. Channels: all voice and connected service, including non-speech/non-hearing modes. Sources: M12–M16, C16/C17/C19/C20/C22, V03/V04/V10/V11.
- **Example:** A non-speaking person can select text support directly from the service entry point. The text service can change the same booking and provide a confirmed result, rather than repeatedly referring the person to the phone menu.

## 7. Translating web-specific rules

| Existing web rule | Voice-only replacement or boundary |
| --- | --- |
| C03/C04 launcher, modal containment, keyboard focus | Discoverable entry, automated identity, scope, exit and human/alternative route. No imaginary DOM focus or ARIA. |
| C05 labelled composer, edit, send | Clear listening/response instruction, ways to finish, amend, repeat, correct and choose another input. |
| C06 scroll anchor and transcript navigation | Recover current conversational context, recap or repeat earlier facts and resume task; authorised transcript only if available. |
| C07 persistent visible status/live-region ownership | Concise meaningful spoken state and turn cues; independently verify hybrid output competition; maintain an accessible review route if available. |
| C08 stop generation and stream | Control playback, generation and delegated execution separately, with truthful state and recovery. |
| C09 visual adaptation | Apply web adaptations to hybrid screens; voice rate, pauses, clarity and access modes are distinct delivery behaviours. |
| C11 headings and structure | Spoken signposting, manageable information units, repeat and detail options. |
| C12 fields and associated errors | Localise misunderstanding in context, preserve unaffected details, distinguish actual outcome and recover. |
| C13 web time limits and review | Voice waiting and explicit current approval; assess applicable web timing and error prevention separately. |
| C16 optional microphone and editable transcript | Speech-only recognition correction without requiring a visible transcript; use a suitable accessible alternative when necessary. |
| C17 handoff and C19 host fallback | Provide a discoverable equivalent service beyond the failed voice interaction, with controlled context transfer and privacy. |

## 8. Source register (reviewed 1 January 2027)

V-numbers denote local source references, not governance records. Verify applicable standards and legal obligations independently. A Group Note, Group Draft Note, vendor guide or research study is not a new WCAG criterion. No source here establishes universal timings, recognition accuracy, driving safety or product conformance.

| Ref | Source, date and status | Scope, strength and limits |
| --- | --- | --- |
| V01 | [WCAG 2.2](https://www.w3.org/TR/2024/REC-WCAG22-20241212/), W3C Recommendation 12 Dec 2024 | Normative web criteria where applicable; does not certify a telephone-only or voice-only service. |
| V02 | [WCAG2ICT](https://www.w3.org/TR/2025/NOTE-wcag2ict-22-20251211/), W3C Group Note 11 Dec 2025 | Informative non-web interpretation; not a separate conformance standard. |
| V03 | [Making Content Usable for People with Cognitive and Learning Disabilities](https://www.w3.org/TR/2021/NOTE-coga-usable-20210429/), W3C Working Group Note 29 Apr 2021, notably §3.6.3, §4.7.4 | Strong cognitive design guidance, including memory, voice options, pauses, waiting, recovery and human help; not A/AA requirements or tested universal thresholds. |
| V04 | [Natural Language Interface Accessibility User Requirements](https://www.w3.org/TR/2022/DNOTE-naur-20220903/), W3C Group Draft Note 3 Sep 2022 | Natural language interface needs, multiple input/output and task continuity; draft, work in progress, non-normative. |
| V05 | [Google Dialogflow CX Advanced Speech Settings](https://docs.cloud.google.com/dialogflow/cx/docs/concept/advanced-speech), updated 10 Dec 2026, official live product documentation | Product-specific waiting, endpoint and interruption settings for supported telephony integrations; cannot establish actual deployment support or accessibility. |
| V06 | [Speech Synthesis Markup Language 1.1](https://www.w3.org/TR/speech-synthesis11/), W3C Recommendation 7 Sep 2010 | Technical pause, rate and pronunciation mechanisms; no universal pace or proof of comprehension; engines vary. |
| V07 | Bleakley et al., [Exploring Smart Speaker User Experience for People Who Stammer](https://eprints.gla.ac.uk/284307/), ACM ASSETS 22 Oct 2022, peer-reviewed published study (institutional abstract reviewed) | 11 people over three weeks, device affordances and command structure; limited sample/setting, not recognition accuracy for current systems. |
| V08 | Jaddoh, Loizides and Rana, [Interaction between people with dysarthria and speech recognition systems: A review](https://pubmed.ncbi.nlm.nih.gov/35435810/), online Apr 2022, journal Jul 2023, peer-reviewed review (abstract reviewed) | 36 studies 2011–2020; accessibility barriers and research gaps, not current model accuracy nor all speech needs. |
| V09 | Malkin et al., [Privacy Attitudes of Smart Speaker Users](https://doi.org/10.2478/popets-2019-0068), 2019, peer-reviewed [full paper](https://people.eecs.berkeley.edu/~daw/papers/spkr-popets19.pdf) | 116 owners, retention awareness and shared recordings; risk evidence, not current privacy behaviour of a product. |
| V10 | [UK Disability Unit Accessible Communication Formats](https://www.gov.uk/government/publications/inclusive-communication/accessible-communication-formats), updated 17 Jun 2026, official guidance | Telephone, text relay and alternative communication formats; not a universal service-specific legal conclusion. |
| V11 | [EN 301 549 V4.1.1](https://www.etsi.org/deliver/etsi_en/301500_301599/301549/04.01.01_60/en_301549v040101p.pdf), Sep 2026, published European standard; [AccessibleEU notice](https://accessible-eu-centre.ec.europa.eu/content-corner/news/european-accessibility-standard-en-301-549-has-been-updated-2026-09-07_en), 7 Sep 2026 | Conditional ICT communication requirements; publication verified, current OJ citation not verified. W10 to resolve applicable edition and separate legal regimes. |
| V12 | [Highway Code rules 148–150](https://www.gov.uk/guidance/the-highway-code/general-rules-techniques-and-advice-for-all-drivers-and-riders-103-to-158), updated 22 Oct 2025, UK official guidance with rules supported by legislation | Distraction and driver control; not a product design standard or evidence of a safe in-car agent. Specialist review required. |

## 9. Evidence and evaluation boundary

Use the [channel testing and optimisation guide](Accessible_Conversational_Channels_Testing_and_Optimisation.md) for controlled expert checks and moderated tasks for state cues, turn boundaries, interruptions, waiting, speech recognition and repair, timing, review and consequential actions, privacy, endings and equivalent routes. Compare meaningful independent completion and actual backend outcomes, effort, comprehension, orientation and satisfaction, with consented segmentation by self-described access needs. Recruit people with relevant vision, hearing, speech, cognitive, memory, language and age-related comprehension needs using familiar tools; do not infer diagnoses. Never expose participants to unsafe driving, distress or privacy risks to test a feature. Each new case starts Not run.

Specific 2026 studies in the LGIR+S discussion draft could not be independently reopened in Stage 2; do not rely on their findings as verified evidence here. Full-text evidence for selected older-adult studies remains outstanding. This document is a delivery and research proposal, not a test outcome, legal decision or adopted policy.
