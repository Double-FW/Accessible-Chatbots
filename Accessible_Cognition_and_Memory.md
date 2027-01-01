# Accessible cognition and memory in conversational experiences

Double FW Ltd · Version 0.1 · 1 January 2027 · Proposed guidance for maintainer review · W3

**Source revision:** [4327d35b163ba9fce80a3790ab942e3fec555957](https://github.com/Double-FW/Accessible-Chatbots/commit/4327d35b163ba9fce80a3790ab942e3fec555957). M52–M63 follow M01–M51 without changing their meaning. This is proposed design guidance, not adopted policy, tested behaviour or a conformance statement. Associated product checks are Not run. See the separate [cognition and communication testing and optimisation guide](Accessible_Cognition_and_Communication_Testing_and_Optimisation.md) for proposed procedures.

## 1. Purpose and scope

Design for differences in attention, processing, comprehension, reading, working memory, remembering intentions and returning to a task. Needs can vary with the person, task, environment, fatigue, interruptions and technology. Dyslexia, aphasia, attention differences and age-related changes may affect these experiences in different ways. Do not assign a mode, infer capacity, age, disability or diagnosis from behaviour, or require disclosure to obtain a different experience.

Apply this guide across web chat, native apps, messaging channels, voice-only services and multimodal exchanges. Use the [delivery methodologies](Accessible_Chatbot_Delivery_Methodologies.md) (M09–M10, M13–M16), [messaging guide](Accessible_Messaging_Channels.md) (M18–M21, M31–M33), [voice guide](Accessible_Voice_Conversational_Experiences.md) (M36–M43, M44–M46, M49–M51), and [RAG](chatbot_RAG.md) (C11–C13, C16, C19, C25–C32). For differences in expression and communication, use the [speech and language guide](Accessible_Speech_and_Language_Differences.md).

**Classification:** BASELINE means a potentially applicable WCAG 2.2 A/AA requirement; establish actual applicability. DELIVERY means additional proposed behaviour within the adopted scope. RESEARCH means an outcome or design hypothesis requiring validation. WCAG applies to its defined web content scope; WCAG2ICT is informative for non-web ICT. Nothing here establishes legal applicability, independent voice-only conformance or adoption. MUST is a proposed obligation within the adopted scope; SHOULD permits a documented, justified alternative. Examples are fictional and illustrative.

## 2. Design authority and boundaries

Double FW's own design guidance takes priority over external design recommendations. Use [Cognitive Design Principles](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Cognitive%20Design%20Principles.md), [Vision, memory and cognitive screen-reader UX](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Vision_Memory_and_Cognitive_Screen_Reader_UX.md), [Design Thinking: Meaning, structure and reading](https://github.com/Double-FW/Design_Thinking/blob/main/design-disciplines/content-and-information/meaning-structure-and-reading.md) and [Accessible Typography for UX and Brand Systems](https://github.com/Double-FW/Accessible-Typography-for-UX-and-Brand-Systems/blob/main/Accessible_Typography_for_UX_and_Brand_Systems.md). Apply their emotional, functional and technical accessibility considerations together. External evidence informs application and evaluation. Escalate a design conflict for maintainer review; separately assess applicable normative and legal obligations.

There is no single correct number of choices, word count, reading age, font, speech speed, pause duration or reminder frequency. Do not replace existing typography guidance with a dyslexia-specific prescription. Typography is not a treatment. Do not equate a familiar layout, confident answer, fast response, or completed task with comprehension.

## 3. Choices, sequencing and attention

### M52 — Make choices meaningful and manageable

- **User outcome:** The person can understand, compare and select relevant choices without having to memorise unnecessary information or perform needless turns.
- **Trigger:** A question, menu, shortlist, recommendation or complex decision.
- **Expected behaviour:** MUST make the choices distinguishable, explain material differences and provide a reviewable route to the full relevant set. SHOULD organise choices around the user's goal and offer smaller groups or comparison on request; preserve a route back and avoid hiding valid choices or favouring the service's interests. Include skip or other options where genuinely available. Set no universal choice-count rule. In speech, group and repeat choices with their meanings rather than codes alone (M36); in messaging, keep labels tied to the current question (M21). Extra turns can themselves increase cognitive effort.
- **Classification:** DELIVERY. Channels: all. Sources: CP03/CP07/CP10, Vision and memory, DT-15; Wolters et al. 2009; COGA.
- **Example:** “You can change the date, change the delivery address, or cancel. I can explain any of these.” For a long set of dates, offer comparison by week or the full list in a suitable format without removing valid dates.

### M53 — Sequence the task and maintain orientation

- **User outcome:** The person knows the goal, the current question, why it matters and what remains to do.
- **Trigger:** Starting or changing a task, asking for information, clarifying an intention, or introducing a new phase.
- **Expected behaviour:** MUST provide meaningful orientation and a clear next action; use familiar labels consistently. SHOULD ask one focused question or a tightly related set where they make sense together. Offer review and backtracking without losing valid information. Do not invent a fixed step count for a dynamic task or force unnecessary sequential turns on a user who supplies several answers together. Avoid unrelated interruptions and duplicate prompts; retain important warnings where they can be found again.
- **Classification:** DELIVERY. Channels: all. Sources: CP04/CP06/CP08/CP09; DT-11/DT-12; Cosmos chatbot clarification; COGA; M37.
- **Example:** “Your address is saved. Next, choose when to collect your order. You can change the address before confirming.” A user who already gave a valid collection time need not answer again.

### M54 — Provide a reliable recap and a reviewable reference

- **User outcome:** The person can retrieve and understand previously supplied information without remembering an entire conversation.
- **Trigger:** A request to repeat, a complex answer, a decision point or return to earlier information.
- **Expected behaviour:** MUST distinguish exact repetition, a summary and a different explanation; keep essential conditions, amounts, deadlines, unresolved questions and the current next action. Present the relevant item or state, not an invented reconstruction. Make important information findable by topic or reference in text, or by supported repeat/recap and targeted questions in voice (M31/M38). Avoid forcing the user to listen to or read the whole history. Maintain privacy and clear scope if earlier information is unavailable.
- **Classification:** DELIVERY. Channels: all. Sources: CP07; Vision and memory; Cognitive UX current context; COGA; M31/M38.
- **Example:** “You have selected Tuesday, 10 am. The appointment is not booked yet. The cancellation condition still applies. Would you like me to repeat the condition?”

## 4. Continuity, time and remembered intentions

### M55 — Resume from the actual saved task state

- **User outcome:** A person can pause and return without losing meaningful progress or having to recall the previous interaction.
- **Trigger:** A deliberate pause, interruption, channel change, dropped connection or returning after an absence.
- **Expected behaviour:** MUST distinguish what was saved, submitted, confirmed, not saved or expired, based on authoritative state. Where authorised, restore the selected task, valid inputs, current step and next action; explain what cannot be restored. Do not silently restart, duplicate an action or claim progress was saved when it was not. Preserve privacy, reauthentication and retention decisions (M13/M33/M47). Offer a suitable continuation route; a new channel may require authentication and user-approved transfer.
- **Classification:** DELIVERY. Channels: all where task state is relevant. Sources: Cognitive UX interruption recovery; Cosmos saving and resuming; DT-12; Trafton et al. 2003; M32/M38/M46.
- **Example:** “Your draft application is saved up to the address. Nothing has been submitted. You can continue with the contact details.” If the draft expired, state the loss and the remaining options truthfully.

### M56 — Distinguish old, current and changed information

- **User outcome:** The person can identify which task or version a conversational answer refers to and decide using current facts.
- **Trigger:** Similar earlier requests, delayed messages, restored drafts, a changed condition or a consequential decision.
- **Expected behaviour:** MUST bind the answer to the intended task or item, verify material time-sensitive information where possible, and identify changes before action. Distinguish user-confirmed data from suggestions and assumptions; mark unresolved or superseded information. Offer review and correction and obtain renewed confirmation where a material change invalidates prior approval. Do not present remembered context as current verified truth.
- **Classification:** DELIVERY. Channels: all. Sources: Cognitive UX interference and current context; Cosmos Showing What Changed Before Confirmation; DT-15; M32/M45.
- **Example:** “This is the Friday booking, not the Tuesday one. The revised price is £25 rather than £20. Nothing has been paid. Do you want to proceed or change your choice?”

### M57 — Avoid preventable time pressure

- **User outcome:** The person can think, read, communicate and continue at an appropriate pace.
- **Trigger:** A slow reply, interruption, long question, time-limited session or user request for more time.
- **Expected behaviour:** MUST distinguish task deadlines, security/session expiry, communication time and system delay. Offer available pause, repeat, more-time or resume routes with truthful effects. Avoid repeated impatient prompts, unsolicited topic changes and treating inactivity as consent or failure to understand. Do not remove a real deadline or imply indefinite availability. Use M40/M42/M49 for voice and applicable web timing; assess WCAG 2.2 SC 2.2.1 within its scope and exceptions, not as a universal voice timeout rule.
- **Classification:** DELIVERY. Channels: all. Sources: CP09/CP10; Cognitive UX interruption recovery; DT-12; COGA; M10/M40/M49.
- **Example:** “You have time to read this. Your secure session will expire in five minutes; you can extend it here [actual control].” If it cannot be extended, explain actual recovery options.

### M58 — Avoid redundant entry within an applicable web process

- **User outcome:** The person does not have to remember and re-enter information unnecessarily within the same process.
- **Trigger:** Information previously entered by or provided to the user is required again within the same web process.
- **Expected behaviour:** MUST make it available for selection or auto-populate it, in accordance with WCAG 2.2 SC 3.3.7, unless re-entry is essential, needed for security, or the earlier information is no longer valid. Preserve a way to correct the value. Do not expose sensitive data to an unauthorised person or treat this criterion as permission to retain transcripts indefinitely. For non-web routes, review the corresponding delivery need under M55 and M69; WCAG2ICT is informative.
- **Classification:** BASELINE. Channels: applicable web surfaces, including embedded web flows; non-web applicability separately determined. Sources: WCAG 2.2 SC 3.3.7 (A); M10/M13; CP07.
- **Example:** A previously entered delivery address can be selected rather than retyped in the same checkout process, unless the criterion's exception applies.

### M59 — Offer reliable, optional memory aids

- **User outcome:** The person can remember what they need to do later without having to retain the instruction unaided.
- **Trigger:** A future task, deadline, promised follow-up or request to record information.
- **Expected behaviour:** SHOULD provide a suitable user-chosen cue, saved reference or portable summary where available. State what it refers to, the action, deadline and how to find it again; distinguish the cue from the actual service action. MUST NOT promise an unsupported reminder, delayed send or storage; obtain explicit choices for persistence and communication, confirm the actual settings and offer available routes to change or remove them. Account for expiry, missed messages, shared devices and privacy. W8 will address proactive/delayed messaging separately.
- **Classification:** DELIVERY. Channels: all, subject to actual service capability. Sources: Cognitive UX prospective memory; CP07/CP10; Gilbert 2015; M13/M33.
- **Example:** “Your collection reference is AB12. Collect by Friday at 5 pm. I can give you a text copy [actual available route].” If no reminder can be scheduled, say so.

## 5. Presentation, comprehension and preferences

### M60 — Support comprehension without losing meaning

- **User outcome:** The person can understand important information and its consequences using a suitable explanation.
- **Trigger:** A complex explanation, unfamiliar word, important qualification or request for clarification or simpler wording.
- **Expected behaviour:** MUST preserve factual meaning and material conditions when changing wording or format. SHOULD use clear words, meaningful structure and concrete examples, explain unfamiliar terms, and offer a layered or alternative explanation without withholding important information. Do not equate plain language with a universal reading level, patronise the person or remove distinctions necessary to make an informed choice. Do not require an unnecessary comprehension quiz to access a service. W6 will extend answer content patterns.
- **Classification:** DELIVERY. Channels: all. Sources: CP04/CP05; DT-11/DT-15; Cognitive UX familiarity and confidence; COGA; M09/M18/M36.
- **Example:** “You can cancel for free until 6 pm on Thursday. After that, cancellation costs £10.” A simpler version must still include both the deadline and fee.

### M61 — Respect reading and presentation preferences

- **User outcome:** The person can read, review or listen in the way that suits their current needs.
- **Trigger:** Presentation of text or speech, an explicit request for a different format, or a change of mode.
- **Expected behaviour:** MUST preserve meaning and access to complete information when changing presentation. Follow Double FW typography guidance for typeface and layout decisions; do not introduce a diagnosis-specific font, mandatory typeface or universal reading width. Support available user and platform preferences without breaking applicable resize, reflow, spacing or semantic requirements (existing M08/C09–C10; WCAG SC 1.4.4, 1.4.10 and 1.4.12 where applicable). Offer appropriately structured text or spoken explanation as supported, without assuming one is preferable. Do not claim control over a third-party messaging client (M23).
- **Classification:** DELIVERY. Channels: all; typography only where text is presented. Sources: Double FW Accessible Typography §§1–8; DT-11; Vision and memory; M23/M42. Existing applicable WCAG requirements remain BASELINE under their owning rules.
- **Example:** The person requests a text version of a long spoken explanation. The text preserves heading structure where supported, the facts and the next action, and respects their chosen presentation settings.

### M62 — Make cognitive support discoverable and user-controlled

- **User outcome:** The person can choose a more convenient way of interacting without disclosure or loss of service quality.
- **Trigger:** Entry to a service, explicit preference, a change of task or mode, or a request for help.
- **Expected behaviour:** MUST make relevant available presentation and pace options discoverable, allow a person to change them, and explain their scope and persistence. Offer neutral choices suited to the task, not labels such as “for dementia”. Do not infer disability, age, intelligence or capacity from speed, errors, memory requests or communication style. An offer of support is not consent to store a preference, change the user's goal or reduce their choices.
- **Classification:** DELIVERY. Channels: all. Sources: CP10; DT-15; Cosmos Informed Choice and Preferences; Cognitive UX research and data plan; Wolters et al. 2015–2016; M09/M42.
- **Example:** “Would you prefer a short summary, step-by-step guidance, or the full details?” The user can change their choice while keeping the task.

### M63 — Evaluate comprehension, memory and cognitive effort

- **User outcome:** The person can achieve the intended outcome with acceptable effort and confidence, without avoidable exclusion.
- **Trigger:** Designing or revising choices, recap, pacing, continuity, presentation or memory support.
- **Expected behaviour:** Evaluate design alternatives with affected participants using familiar environments and voluntary, relevant functional descriptions; include intersecting access needs. Compare actual understanding, task success, recovery, errors, effort, time expectations, satisfaction and unwanted consequences; do not infer comprehension from speed or completion alone. Compare navigation, task completion, task-time expectations, content consumption and support for preferences. Record limits and unresolved barriers; synthetic scenarios are not participant evidence.
- **Classification:** RESEARCH. Channels: all. Sources: Cognitive Accessibility User Research and Data Plan; Vision and memory; Wolters et al. 2009 and 2015–2016; M16/M20/M43.
- **Example:** Compare a grouped choice list and a complete reviewable list with participants who use different methods of reading and remembering. Check whether conditions were understood and whether a task could be resumed; no outcome is assumed.

## 6. Transfer across channels

| Existing web behaviour | Transfer to other access modes |
| --- | --- |
| Stable history, reading order and preserved review position (C06) | In text clients, preserve identifiable messages and context as supported; in voice, preserve the logical topic and provide targeted repeat, recap and current state. A voice service has no scroll position. |
| Visible headings and semantic structure (C11/C14) | Use actual supported message structure; in speech, announce meaningful topic changes and provide a manageable sequence and review route. Do not announce HTML roles as a substitute. |
| Focus and visual progress (C04/C07) | Preserve task context and turn ownership; use understandable spoken or other available cues. Keyboard, focus and visual rules remain applicable on actual web surfaces. |
| Timing, authentication and consequential-action requirements (C13) | Apply actual criterion scope on web; use truthful expiry, more time where supported, secure recovery and meaningful confirmation across other modes as delivery guidance. |
| User-controlled presentation (C09–C11) | Follow Double FW typography on controlled visible surfaces. Do not claim to change a host client. In voice offer pacing, repetition or alternative output; no font equivalent is needed. |

## 7. Evidence and source limits

Internal design authority reviewed 1 January 2027. The references below are design guidance, not independently validated product behaviour; Cognitive UX extensions are drafts dated 5 November 2026, Design Thinking is draft material dated 19 December 2026, and Cosmos is a developing design system. Blob prefixes identify the reviewed version; repository links are navigational.

| Source | Reviewed status and boundary |
| --- | --- |
| [Cognitive Design Principles](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Cognitive%20Design%20Principles.md) (9a79558f); [Vision and memory](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Vision_Memory_and_Cognitive_Screen_Reader_UX.md) (a84883a5) | Design principles and draft extension; no fixed choice count or diagnosis-based rules. CP01–CP10 here are shorthand for the owning CP-01–CP-10 identifiers. |
| [Interruption recovery](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Interruption_Recovery_and_Task_Continuity.md) (fb14616a); [current context](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Interference_Source_Memory_and_Current_Context.md) (a41358a7); [prospective memory](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Prospective_Memory_and_Reliable_Memory_Aids.md) (b0a3edd5) | Draft design contracts; evidence of actual saved state and user outcomes required. |
| [Familiarity, comprehension and confidence](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Familiarity_Comprehension_and_Confidence.md) (457ff97a); [warnings and notifications](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Warnings_Habituation_and_Notification_Management.md) (21767707); [research and data plan](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Cognitive_Accessibility_User_Research_and_Data_Plan.md) (45228916) | Draft design and research guidance; no assumed participant findings or universal notification or confidence thresholds. |
| [Accessible Typography for UX and Brand Systems](https://github.com/Double-FW/Accessible-Typography-for-UX-and-Brand-Systems/blob/main/Accessible_Typography_for_UX_and_Brand_Systems.md) (1216e883), v1.0-semantic, 18 Sep 2026 | Primary Double FW design authority for typography; contextual evaluation, not a universal font or a clinical intervention. |
| [DT-11](https://github.com/Double-FW/Design_Thinking/blob/main/design-disciplines/content-and-information/meaning-structure-and-reading.md) (da422e77), [DT-12](https://github.com/Double-FW/Design_Thinking/blob/main/design-disciplines/interaction-and-usability/interaction-controls-and-recovery.md) (87486dc9), [DT-15](https://github.com/Double-FW/Design_Thinking/blob/main/design-disciplines/ethical-interaction/choice-integrity-and-agency.md) (1cebd11b) | Draft design guidance; no conformance or adoption claim. |
| Cosmos [chatbots](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/patterns/chatbots/guide.md) (9c15d1f6), [saving and resuming](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/journeys/saving-and-resuming-a-task/guide.md) (c049dcf1), [showing changes](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/journeys/showing-what-changed-before-confirmation/guide.md) (78d0ee64), [informed choice](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/practices/informed-choice-and-preferences.md) (8c50590b) | Design patterns; no claim all variants implemented or tested. |

| External source | Date, status, strength and limits |
| --- | --- |
| [WCAG 2.2](https://www.w3.org/TR/2024/REC-WCAG22-20241212/), V01/S01; [WCAG2ICT](https://www.w3.org/TR/2025/NOTE-wcag2ict-22-20251211/), V02/S02 | 12 Dec 2024 W3C Recommendation (normative web standard); 11 Dec 2025 informative Group Note respectively. SC 3.3.7 A applies within its defined process and exceptions; SC 2.2.1 A has defined options/exceptions. Reading level SC 3.1.5 is AAA, not AA. Neither source prescribes a universal font or choice count. Legal incorporation/applicability deferred to W10. |
| [Making Content Usable for People with Cognitive and Learning Disabilities](https://www.w3.org/TR/2021/NOTE-coga-usable-20210429/) (COGA, V03/S03) | 29 Apr 2021 W3C Working Group Note, §§4.3, 4.4, 4.6–4.9. Additional cognitive design guidance, not new WCAG AA criteria; no universal thresholds. |
| Wolters et al., [Reducing working memory load in spoken dialogue systems](https://kgeorgila.github.io/publications/wolters_iwc09.pdf) | Aug 2009, peer-reviewed, full paper reviewed; 48 participants in nine appointment dialogue designs. More options and fewer explicit confirmations improved efficiency without reduced success in that task. No universal menu size, rule to remove consequential confirmation or generalisation to all older people. |
| Trafton et al., [Preparing to resume an interrupted task](https://interruptions.net/literature/Trafton-IJHCS03.pdf) | 2003, peer-reviewed, full paper reviewed. Experimental support for preparing to resume a goal; not a chatbot test, prescribed warning duration or implementation contract. |
| Gilbert, [Strategic offloading of delayed intentions into the external environment](https://samgilbert.net/pubs/Gilbert2015QJEP.pdf#page=1) | Online Nov 2014, issue 2015, peer-reviewed, published paper reviewed. Four online experiments using a novel web-based task (1,196 participants) support study of external memory aids; not evidence for a particular reminder frequency, channel or retention policy. |
| Wolters, Kelly and Kilgour, [Designing a spoken dialogue interface to an intelligent cognitive assistant for people with dementia](https://journals.sagepub.com/doi/10.1177/1460458215593329) | Online 2015, issue Dec 2016, peer-reviewed, abstract reviewed. Three focus groups; context-specific preferences, not a basis to infer age, capacity or prescribe a default mode. |

No external design recommendation overrides Double FW's typography or cognitive design authority. Research must address trade-offs between choices and additional turns, confirmation and effort, recap and repetition, and support and unwanted disclosure. No product test or participant research has been executed in this workstream.
